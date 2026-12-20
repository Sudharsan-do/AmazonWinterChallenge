from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import time
from functools import lru_cache
from typing import Optional

import jwt
from fastapi import Header, HTTPException, Request
from jwt import PyJWKClient
from pydantic import BaseModel


OTP_TTL_SECONDS = 600
ORGANIZER_TOKEN_TTL_SECONDS = 86400


@lru_cache(maxsize=1)
def get_app_signing_secret() -> str:
    """
    Resolve HMAC signing key shared across QR passes and local organizer OTP JWTs:
    1) QR_SIGNING_SECRET env var
    2) AWS Secrets Manager (when QR_SECRET_ARN is set)
    3) Local dev fallback key
    """
    env_secret = os.environ.get("QR_SIGNING_SECRET", "").strip()
    if env_secret:
        return env_secret

    secret_arn = os.environ.get("QR_SECRET_ARN", "").strip()
    if secret_arn:
        import boto3

        region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION")
        client = boto3.client("secretsmanager", region_name=region)
        resp = client.get_secret_value(SecretId=secret_arn)
        val = resp.get("SecretString", "").strip()
        if val:
            return val

    return "shaadi-local-dev-qr-auth-secret-change-in-prod"


def is_local_static_otp_mode() -> bool:
    """Use static test OTP '000000' only in local dev when no SES/SMTP transport is active."""
    if is_cognito_enabled():
        return False
    has_ses = bool(os.environ.get("SES_SENDER_EMAIL", "").strip())
    has_smtp = bool(os.environ.get("SMTP_HOST", "").strip())
    return not (has_ses or has_smtp)


def normalize_email(email: str) -> str:
    return email.strip().lower()


def generate_otp_for_email() -> tuple[str, bool]:
    """Return (6-digit code, is_static_local_test)."""
    if is_local_static_otp_mode():
        static_code = os.environ.get("LOCAL_STATIC_OTP", "000000").strip() or "000000"
        return static_code, True
    return f"{secrets.randbelow(1_000_000):06d}", False


def hash_otp_code(code: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256",
        code.strip().encode("utf-8"),
        salt.encode("utf-8"),
        100_000,
    ).hex()


def verify_otp_hash(code: str, salt: str, expected_hash: str) -> bool:
    candidate = hash_otp_code(code, salt)
    return hmac.compare_digest(candidate, expected_hash)


def issue_organizer_otp_jwt(email: str) -> tuple[str, int]:
    """Sign an HS256 organizer session JWT after OTP verification."""
    norm_email = normalize_email(email)
    now = int(time.time())
    exp = now + ORGANIZER_TOKEN_TTL_SECONDS
    sub_hash = hashlib.sha256(norm_email.encode("utf-8")).hexdigest()[:16]
    payload = {
        "typ": "organizer_otp",
        "sub": f"otp:{sub_hash}",
        "email": norm_email,
        "iat": now,
        "exp": exp,
    }
    token = jwt.encode(payload, get_app_signing_secret(), algorithm="HS256")
    return token, ORGANIZER_TOKEN_TTL_SECONDS


def verify_organizer_otp_jwt(token: str) -> AuthUser:
    """Validate an organizer Email-OTP session JWT."""
    try:
        claims = jwt.decode(token, get_app_signing_secret(), algorithms=["HS256"])
        if claims.get("typ") != "organizer_otp":
            raise jwt.InvalidTokenError("Unsupported session token type")
        sub = str(claims.get("sub") or "").strip()
        email = str(claims.get("email") or "").strip()
        if not sub or not email:
            raise jwt.InvalidTokenError("Missing sub/email claim")
        return AuthUser(
            sub=sub,
            email=email,
            is_authenticated=True,
            auth_mode="email_otp",
        )
    except Exception as exc:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid or expired organizer session: {exc}",
        ) from exc


class AuthUser(BaseModel):
    """Authenticated organizer identity derived from Cognito JWT (or local dev fallback)."""

    sub: str
    email: Optional[str] = None
    is_authenticated: bool = True
    auth_mode: str = "local"


def is_cognito_enabled() -> bool:
    return bool(os.environ.get("COGNITO_USER_POOL_ID", "").strip())


def get_auth_public_config() -> dict[str, object]:
    """Public Cognito config safe to expose to the React SPA (no secrets)."""
    pool_id = os.environ.get("COGNITO_USER_POOL_ID", "").strip()
    client_id = os.environ.get("COGNITO_APP_CLIENT_ID", "").strip()
    region = (
        os.environ.get("COGNITO_REGION", "").strip()
        or os.environ.get("AWS_REGION", "").strip()
        or os.environ.get("AWS_DEFAULT_REGION", "").strip()
        or "ap-south-1"
    )
    domain = os.environ.get("COGNITO_DOMAIN", "").strip()
    return {
        "cognito_enabled": bool(pool_id and client_id),
        "region": region,
        "user_pool_id": pool_id or None,
        "app_client_id": client_id or None,
        "cognito_domain": domain or None,
    }


@lru_cache(maxsize=4)
def _get_jwk_client(jwks_url: str) -> PyJWKClient:
    return PyJWKClient(jwks_url, cache_keys=True)


def verify_cognito_token(token: str) -> AuthUser:
    """Validate a Cognito ID or Access JWT against the User Pool JWKS."""
    pool_id = os.environ.get("COGNITO_USER_POOL_ID", "").strip()
    client_id = os.environ.get("COGNITO_APP_CLIENT_ID", "").strip()
    region = (
        os.environ.get("COGNITO_REGION", "").strip()
        or os.environ.get("AWS_REGION", "").strip()
        or os.environ.get("AWS_DEFAULT_REGION", "").strip()
        or "ap-south-1"
    )
    issuer = f"https://cognito-idp.{region}.amazonaws.com/{pool_id}"
    jwks_url = f"{issuer}/.well-known/jwks.json"

    try:
        jwk_client = _get_jwk_client(jwks_url)
        signing_key = jwk_client.get_signing_key_from_jwt(token)
        # Inspect unverified claims first only to distinguish id vs access token audience check
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            issuer=issuer,
            options={"verify_aud": False},
        )
        token_use = claims.get("token_use")
        if token_use == "id":
            if client_id and claims.get("aud") != client_id:
                raise jwt.InvalidAudienceError("Invalid ID token audience")
        elif token_use == "access":
            if client_id and claims.get("client_id") != client_id:
                raise jwt.InvalidAudienceError("Invalid access token client_id")
        else:
            raise jwt.InvalidTokenError("Unsupported Cognito token_use")

        sub = str(claims.get("sub") or "").strip()
        if not sub:
            raise jwt.InvalidTokenError("Missing sub claim")
        return AuthUser(
            sub=sub,
            email=claims.get("email"),
            is_authenticated=True,
            auth_mode="cognito",
        )
    except Exception as exc:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid or expired authentication token: {exc}",
        ) from exc


def get_current_user(
    request: Request,
    authorization: Optional[str] = Header(default=None),
    x_local_user: Optional[str] = Header(default=None),
) -> AuthUser:
    """
    FastAPI dependency resolving the current organizer identity.
    - When Cognito is configured: strictly enforces JWT verification (API Gateway authorizer claims or JWKS).
    - When running locally without Cognito: uses local dev user (overridable via X-Local-User for tests).
    """
    # 1. Check API Gateway HTTP API JWT authorizer context (passed by Mangum in `aws.event`)
    aws_event = request.scope.get("aws.event")
    if isinstance(aws_event, dict):
        claims = (
            aws_event.get("requestContext", {})
            .get("authorizer", {})
            .get("jwt", {})
            .get("claims", {})
        )
        if isinstance(claims, dict) and claims.get("sub"):
            return AuthUser(
                sub=str(claims["sub"]),
                email=claims.get("email"),
                is_authenticated=True,
                auth_mode="cognito_apigw",
            )

    # 2. If Cognito is enabled, require valid Bearer JWT
    if is_cognito_enabled():
        if not authorization or not authorization.lower().startswith("bearer "):
            raise HTTPException(
                status_code=401,
                detail="Authentication required. Sign in via Cognito first.",
            )
        token = authorization.split(" ", 1)[1].strip()
        return verify_cognito_token(token)

    # 3. Local dev / Email-OTP JWT or test fallback
    if authorization and authorization.lower().startswith("bearer "):
        raw_tok = authorization.split(" ", 1)[1].strip()
        if raw_tok.startswith("local:"):
            return AuthUser(
                sub=raw_tok.split(":", 1)[1] or "local-user",
                is_authenticated=True,
                auth_mode="local",
            )
        return verify_organizer_otp_jwt(raw_tok)

    sub = (x_local_user or "").strip() or "local-user"
    return AuthUser(
        sub=sub,
        email=os.environ.get("TEST_RECIPIENT_EMAIL", "sudharraj2205@gmail.com"),
        is_authenticated=True,
        auth_mode="local",
    )
