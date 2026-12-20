from __future__ import annotations

from pathlib import Path
import aws_cdk as cdk
from aws_cdk import (
    CfnOutput,
    Duration,
    RemovalPolicy,
    aws_apigatewayv2 as apigwv2,
    aws_apigatewayv2_authorizers as apigwv2_auth,
    aws_apigatewayv2_integrations as apigwv2_int,
    aws_cognito as cognito,
    aws_dynamodb as dynamodb,
    aws_iam as iam,
    aws_lambda as _lambda,
    aws_lambda_event_sources as lambda_events,
    aws_secretsmanager as secretsmanager,
    aws_sqs as sqs,
)
from constructs import Construct


class ShaadiSolverStack(cdk.Stack):
    """
    Single-Region serverless stack for Shaadi Seating Solver:
    - Cognito User Pool + Public PKCE App Client
    - DynamoDB single-table (STATE#CURRENT + delta-only EVENT#<v> + PASS#<id>)
    - Secrets Manager QR signing secret
    - SQS InviteQueue + DLQ -> SES Mailer Lambda
    - Core FastAPI + OR-Tools + Strands Agent Container Lambda behind API Gateway HTTP API
    """

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        frontend_url = (
            self.node.try_get_context("frontend_url") or "http://localhost:5173"
        )
        extra_frontend_urls_raw = self.node.try_get_context("extra_frontend_urls") or ""
        extra_frontend_urls = [
            u.strip().rstrip("/")
            for u in (
                extra_frontend_urls_raw.split(",")
                if isinstance(extra_frontend_urls_raw, str)
                else extra_frontend_urls_raw
            )
            if u and u.strip()
        ]
        ses_sender_email = (
            self.node.try_get_context("ses_sender_email") or "sudharraj2205@gmail.com"
        )
        bedrock_model_id = (
            self.node.try_get_context("bedrock_model_id")
            or "in.anthropic.claude-haiku-4-5-20251001-v1:0"
        )
        llm_provider = (self.node.try_get_context("llm_provider") or "gemini").lower()
        gemini_model_id = (
            self.node.try_get_context("gemini_model_id") or "gemini-3.5-flash-lite"
        )
        gemini_secret_arn = self.node.try_get_context("gemini_secret_arn")
        gemini_secret_name = (
            self.node.try_get_context("gemini_secret_name")
            or "shaadi-solver/gemini-api-key"
        )
        domain_prefix = (
            self.node.try_get_context("cognito_domain_prefix")
            or f"shaadi-solver-{self.account or 'dev'}"
        ).lower()

        # 1. Amazon Cognito User Pool (Onboarding & Organizer Auth)
        user_pool = cognito.UserPool(
            self,
            "OrganizerUserPool",
            user_pool_name="shaadi-organizers",
            self_sign_up_enabled=True,
            sign_in_aliases=cognito.SignInAliases(email=True),
            auto_verify=cognito.AutoVerifiedAttrs(email=True),
            mfa=cognito.Mfa.OPTIONAL,
            mfa_second_factor=cognito.MfaSecondFactor(sms=False, otp=True),
            password_policy=cognito.PasswordPolicy(
                min_length=10,
                require_lowercase=True,
                require_uppercase=True,
                require_digits=True,
                require_symbols=False,
            ),
            removal_policy=RemovalPolicy.RETAIN,
        )

        pool_domain = user_pool.add_domain(
            "OrganizerPoolDomain",
            cognito_domain=cognito.CognitoDomainOptions(domain_prefix=domain_prefix),
        )

        frontend_origin = frontend_url.rstrip("/")
        cors_origins = list(
            dict.fromkeys([frontend_origin, *extra_frontend_urls, "http://localhost:5173"])
        )
        app_callback_urls = [f"{origin}/" for origin in cors_origins]

        app_client = user_pool.add_client(
            "SpaPublicClient",
            user_pool_client_name="shaadi-spa-pkce",
            generate_secret=False,
            o_auth=cognito.OAuthSettings(
                flows=cognito.OAuthFlows(authorization_code_grant=True),
                scopes=[
                    cognito.OAuthScope.OPENID,
                    cognito.OAuthScope.EMAIL,
                    cognito.OAuthScope.PROFILE,
                ],
                callback_urls=app_callback_urls,
                logout_urls=app_callback_urls,
            ),
            prevent_user_existence_errors=True,
            enable_token_revocation=True,
            access_token_validity=Duration.minutes(60),
            id_token_validity=Duration.minutes(60),
            refresh_token_validity=Duration.days(7),
        )

        # 2. Amazon DynamoDB Single-Table (Materialized State + Delta Events + Passes)
        state_table = dynamodb.Table(
            self,
            "ShaadiStateTable",
            partition_key=dynamodb.Attribute(
                name="PK", type=dynamodb.AttributeType.STRING
            ),
            sort_key=dynamodb.Attribute(name="SK", type=dynamodb.AttributeType.STRING),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST,
            point_in_time_recovery_specification=dynamodb.PointInTimeRecoverySpecification(
                point_in_time_recovery_enabled=True
            ),
            removal_policy=RemovalPolicy.RETAIN,
        )

        # 3. QR Signing Secret (Secrets Manager)
        qr_secret = secretsmanager.Secret(
            self,
            "QrSigningSecret",
            description="HMAC-SHA256 key for authorization-only Shaadi QR passes",
            generate_secret_string=secretsmanager.SecretStringGenerator(
                exclude_punctuation=True,
                password_length=48,
            ),
        )

        # 4. SQS Queue + DLQ for Async Amazon SES Invitation Delivery
        invite_dlq = sqs.Queue(
            self,
            "InviteDeadLetterQueue",
            retention_period=Duration.days(14),
            encryption=sqs.QueueEncryption.SQS_MANAGED,
        )
        invite_queue = sqs.Queue(
            self,
            "InviteQueue",
            visibility_timeout=Duration.seconds(60),
            dead_letter_queue=sqs.DeadLetterQueue(max_receive_count=3, queue=invite_dlq),
            encryption=sqs.QueueEncryption.SQS_MANAGED,
        )

        backend_dir = str(Path(__file__).resolve().parents[1] / "backend")
        common_env = {
            "SHAADI_DDB_TABLE": state_table.table_name,
            "COGNITO_USER_POOL_ID": user_pool.user_pool_id,
            "COGNITO_APP_CLIENT_ID": app_client.user_pool_client_id,
            "COGNITO_REGION": self.region,
            "COGNITO_DOMAIN": f"{pool_domain.domain_name}.auth.{self.region}.amazoncognito.com",
            "QR_SECRET_ARN": qr_secret.secret_arn,
            "INVITE_SQS_QUEUE_URL": invite_queue.queue_url,
            "SES_SENDER_EMAIL": ses_sender_email,
            "PUBLIC_APP_URL": frontend_origin,
            # Simple testing toggle: change EMAIL_TEST_MODE to "false" for production guests
            "EMAIL_TEST_MODE": "true",
            "TEST_RECIPIENT_EMAIL": "sudharraj2205@gmail.com",
            "USE_BEDROCK_AGENT": "true" if llm_provider == "bedrock" else "false",
            "BEDROCK_REGION": self.region,
            "BEDROCK_MODEL_ID": bedrock_model_id,
            "BEDROCK_MAX_TOKENS": "2048",
        }

        gemini_secret: secretsmanager.ISecret | None = None
        if gemini_secret_arn:
            gemini_secret = secretsmanager.Secret.from_secret_complete_arn(
                self, "GeminiApiKeySecret", gemini_secret_arn
            )
        elif llm_provider == "gemini":
            gemini_secret = secretsmanager.Secret.from_secret_name_v2(
                self, "GeminiApiKeySecret", gemini_secret_name
            )

        api_env = {
            **common_env,
            "LLM_PROVIDER": llm_provider,
            "GEMINI_MODEL_ID": gemini_model_id,
            "GEMINI_MAX_TOKENS": "2048",
        }
        if gemini_secret is not None:
            api_env["GEMINI_SECRET_ARN"] = gemini_secret.secret_arn

        # 5. Core FastAPI + OR-Tools + Strands Agent Lambda (Container Image, ARM64)
        api_lambda = _lambda.DockerImageFunction(
            self,
            "ShaadiApiLambda",
            code=_lambda.DockerImageCode.from_image_asset(
                directory=backend_dir,
                file="Dockerfile.lambda",
            ),
            architecture=_lambda.Architecture.ARM_64,
            memory_size=2048,
            timeout=Duration.seconds(29),
            environment=api_env,
        )
        state_table.grant_read_write_data(api_lambda)
        qr_secret.grant_read(api_lambda)
        if gemini_secret is not None:
            gemini_secret.grant_read(api_lambda)
        invite_queue.grant_send_messages(api_lambda)
        api_lambda.add_to_role_policy(
            iam.PolicyStatement(
                actions=[
                    "bedrock:InvokeModel",
                    "bedrock:InvokeModelWithResponseStream",
                ],
                resources=[
                    f"arn:aws:bedrock:{self.region}::foundation-model/*",
                    "arn:aws:bedrock:ap-south-2::foundation-model/*",
                    f"arn:aws:bedrock:{self.region}:{self.account}:inference-profile/*",
                ],
            )
        )

        # 6. SQS -> Amazon SES Mailer Lambda (capped concurrency, ARM64)
        mailer_lambda = _lambda.DockerImageFunction(
            self,
            "ShaadiMailerLambda",
            code=_lambda.DockerImageCode.from_image_asset(
                directory=backend_dir,
                file="Dockerfile.lambda",
                cmd=["app.lambda_handlers.sqs_mailer_handler"],
            ),
            architecture=_lambda.Architecture.ARM_64,
            memory_size=512,
            timeout=Duration.seconds(30),
            environment=common_env,
        )
        state_table.grant_read_write_data(mailer_lambda)
        qr_secret.grant_read(mailer_lambda)
        mailer_lambda.add_event_source(
            lambda_events.SqsEventSource(
                invite_queue,
                batch_size=5,
                max_concurrency=5,
            )
        )
        mailer_lambda.add_to_role_policy(
            iam.PolicyStatement(
                actions=["ses:SendEmail", "ses:SendRawEmail"],
                resources=["*"],
            )
        )

        # 7. API Gateway HTTP API + Cognito JWT Authorizer
        jwt_authorizer = apigwv2_auth.HttpUserPoolAuthorizer(
            "CognitoJwtAuthorizer",
            pool=user_pool,
            user_pool_clients=[app_client],
        )
        api_integration = apigwv2_int.HttpLambdaIntegration(
            "ShaadiApiIntegration", handler=api_lambda
        )
        http_api = apigwv2.HttpApi(
            self,
            "ShaadiHttpApi",
            cors_preflight=apigwv2.CorsPreflightOptions(
                allow_headers=[
                    "Authorization",
                    "Content-Type",
                    "X-Local-User",
                    "X-Guest-Auth-Token",
                ],
                allow_methods=[apigwv2.CorsHttpMethod.ANY],
                allow_origins=cors_origins,
            ),
        )
        # Public discovery & guest self-RSVP endpoints (guest routes verify signed DB token)
        http_api.add_routes(
            path="/api/health",
            methods=[apigwv2.HttpMethod.GET],
            integration=api_integration,
        )
        http_api.add_routes(
            path="/api/auth/config",
            methods=[apigwv2.HttpMethod.GET],
            integration=api_integration,
        )
        http_api.add_routes(
            path="/api/rsvp/public",
            methods=[apigwv2.HttpMethod.GET],
            integration=api_integration,
        )
        http_api.add_routes(
            path="/api/rsvp/public/respond",
            methods=[apigwv2.HttpMethod.POST],
            integration=api_integration,
        )
        # All operational endpoints protected by Cognito JWT Authorizer (exclude OPTIONS so cors_preflight responds 204)
        http_api.add_routes(
            path="/{proxy+}",
            methods=[
                apigwv2.HttpMethod.GET,
                apigwv2.HttpMethod.POST,
                apigwv2.HttpMethod.PUT,
                apigwv2.HttpMethod.PATCH,
                apigwv2.HttpMethod.DELETE,
            ],
            integration=api_integration,
            authorizer=jwt_authorizer,
        )

        CfnOutput(self, "HttpApiUrl", value=http_api.api_endpoint)
        CfnOutput(self, "CognitoUserPoolId", value=user_pool.user_pool_id)
        CfnOutput(self, "CognitoAppClientId", value=app_client.user_pool_client_id)
        CfnOutput(
            self,
            "CognitoDomain",
            value=f"{pool_domain.domain_name}.auth.{self.region}.amazoncognito.com",
        )
        CfnOutput(self, "DynamoTableName", value=state_table.table_name)
