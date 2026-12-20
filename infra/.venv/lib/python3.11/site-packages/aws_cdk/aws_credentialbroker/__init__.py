r'''
# AWS::CredentialBroker Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_credentialbroker as credentialbroker
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for CredentialBroker construct libraries](https://constructs.dev/search?q=credentialbroker)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::CredentialBroker resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_CredentialBroker.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::CredentialBroker](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_CredentialBroker.html).

(Read the [CDK Contributing Guide](https://github.com/aws/aws-cdk/blob/main/CONTRIBUTING.md) and submit an RFC if you are interested in contributing to this construct library.)

<!--END CFNONLY DISCLAIMER-->
'''
from __future__ import annotations

from pkgutil import extend_path
__path__ = extend_path(__path__, __name__)

import abc
import builtins
import datetime
import enum
import typing

import jsii
import publication
import typing_extensions

from jsii._type_checking import cached_type_hints, check_type


from .._jsii import *

class _LazyImport:
    def __init__(self, module_name: str) -> None:
        self._module_name = module_name
        self._module: typing.Any = None
    def __getattr__(self, name: str) -> typing.Any:
        if self._module is None:
            import importlib
            self._module = importlib.import_module(self._module_name)
        return getattr(self._module, name)

if typing.TYPE_CHECKING:

    import aws_cdk as _aws_cdk_0cae9daa
    import aws_cdk.interfaces.aws_credentialbroker as _aws_credentialbroker_fe42a3dd
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_credentialbroker_fe42a3dd = _LazyImport("aws_cdk.interfaces.aws_credentialbroker")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_credentialbroker_fe42a3dd.ICredentialProviderRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCredentialProvider(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider",
):
    '''Resource Type definition for AWS::CredentialBroker::CredentialProvider.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html
    :cloudformationResource: AWS::CredentialBroker::CredentialProvider
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_credentialbroker as credentialbroker
        
        # credential_provider_self: Any
        # iam_identity_center: Any
        # inherit_from_pool: Any
        # no_client: Any
        
        cfn_credential_provider = credentialbroker.CfnCredentialProvider(self, "MyCfnCredentialProvider",
            credential_provider_pool_identifier="credentialProviderPoolIdentifier",
            name="name",
            provider_configuration_input=credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationInputProperty(
                api_key_configuration=credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty(
                    api_key_secret_input=credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty(
                        api_key="apiKey",
                        api_key_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                            json_key="jsonKey",
                            secret_id="secretId"
                        )
                    )
                ),
                oauth_configuration=credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty(
                    allowed_grant_types=["allowedGrantTypes"],
                    allowed_session_binding_urls=["allowedSessionBindingUrls"],
                    provider_encryption_configuration=credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty(
                        customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                            kms_key_identifier="kmsKeyIdentifier"
                        ),
                        inherit_from_pool=inherit_from_pool
                    ),
                    vendor_configuration_input=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty(
                        atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                            user_pool_id="userPoolId",
        
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            cognito_region="cognitoRegion",
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
        
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
        
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
        
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
        
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
        
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
        
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
        
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
        
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
        
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
        
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
        
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            ),
                            tenant_id="tenantId"
                        ),
                        okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                            okta_domain="oktaDomain",
        
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
        
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
        
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
        
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                            instance_url="instanceUrl",
        
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
        
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
        
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
        
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
        
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            ),
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        credential_provider_pool_identifier: builtins.str,
        name: builtins.str,
        provider_configuration_input: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CredentialProviderConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::CredentialBroker::CredentialProvider``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param credential_provider_pool_identifier: Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
        :param name: The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse.
        :param provider_configuration_input: 
        :param tags: An array of key-value pairs to apply to this resource. You can specify up to 50 tags.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b2eb0ec881630bfa72bf3c0f1cb17a11f3853fa4492b05db9c1120adea7970aa)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCredentialProviderProps(
            credential_provider_pool_identifier=credential_provider_pool_identifier,
            name=name,
            provider_configuration_input=provider_configuration_input,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCredentialProvider")
    @builtins.classmethod
    def arn_for_credential_provider(
        cls,
        resource: "_aws_credentialbroker_fe42a3dd.ICredentialProviderRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__dc7f623ca4c18e84cd73f37916bf26665d5e7ee57e58fd711a6e31730259be2f)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCredentialProvider", [resource]))

    @jsii.member(jsii_name="isCfnCredentialProvider")
    @builtins.classmethod
    def is_cfn_credential_provider(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCredentialProvider.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6d1fbb8e0359e3bcf40fb9898d08ccdee3a7a3de5c583ca7fea0a684e445f21e)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCredentialProvider", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f7fa4b43442af6e419ebbad9b2af4ea2b5431306a5c87b70f9a44df9e29598d3)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bbbfdc17035c4c268b4f5840d7060c3ce68c9983a3f2a133489d049f90f8f986)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''
        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrCredentialProviderArn")
    def attr_credential_provider_arn(self) -> builtins.str:
        '''Amazon Resource Name of a credential provider.

        Service-generated and stable for the life of
        the provider. The ARN embeds the parent pool, so it identifies the provider on its own without
        a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a
        credential provider identifier.

        :cloudformationAttribute: CredentialProviderArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCredentialProviderArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCredentialProviderIdentifier")
    def attr_credential_provider_identifier(self) -> builtins.str:
        '''Service-generated identifier of a credential provider.

        Opaque and stable for the life of the
        provider, and unique within its parent pool. Accepted anywhere an operation takes a provider
        identifier, in place of the provider's ARN.

        :cloudformationAttribute: CredentialProviderIdentifier
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCredentialProviderIdentifier"))

    @builtins.property
    @jsii.member(jsii_name="attrProviderConfiguration")
    def attr_provider_configuration(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''
        :cloudformationAttribute: ProviderConfiguration
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrProviderConfiguration"))

    @builtins.property
    @jsii.member(jsii_name="attrProviderType")
    def attr_provider_type(self) -> builtins.str:
        '''The kind of credential a provider obtains and the configuration it requires.

        Fixed when the
        provider is created and cannot be changed by a later update. New values may be added over
        time.

        :cloudformationAttribute: ProviderType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProviderType"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''Lifecycle status of a credential provider.

        Create, update, and delete are asynchronous: the
        operation returns immediately with a transitional status, and the provider reaches ``READY`` or
        ``FAILED`` on its own. Poll ``GetCredentialProvider`` to observe the transition. New values may be
        added over time, so treat an unrecognized value as "still settling" rather than an error.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''
        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="credentialProviderRef")
    def credential_provider_ref(
        self,
    ) -> "_aws_credentialbroker_fe42a3dd.CredentialProviderReference":
        '''A reference to a CredentialProvider resource.'''
        return typing.cast("_aws_credentialbroker_fe42a3dd.CredentialProviderReference", jsii.get(self, "credentialProviderRef"))

    @builtins.property
    @jsii.member(jsii_name="credentialProviderPoolIdentifier")
    def credential_provider_pool_identifier(self) -> builtins.str:
        '''Service-generated identifier of a credential provider pool.'''
        return typing.cast(builtins.str, jsii.get(self, "credentialProviderPoolIdentifier"))

    @credential_provider_pool_identifier.setter
    def credential_provider_pool_identifier(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__55324c4505a1fb519f1bb148363743f1d89edacf932fb7a6af2208f2dc447697)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "credentialProviderPoolIdentifier", value)

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> builtins.str:
        '''The name of a credential provider.'''
        return typing.cast(builtins.str, jsii.get(self, "name"))

    @name.setter
    def name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7d43eaac0ac20b22abd16b903fd4789b0021aafebbc7ca6cea2b251dfb433d13)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="providerConfigurationInput")
    def provider_configuration_input(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CredentialProviderConfigurationInputProperty"]:
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CredentialProviderConfigurationInputProperty"], jsii.get(self, "providerConfigurationInput"))

    @provider_configuration_input.setter
    def provider_configuration_input(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CredentialProviderConfigurationInputProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9d864a28d506dd828acbd9d3b5a107555ff6372163de006029d6fef0320961df)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "providerConfigurationInput", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__361ed82a5e6ddcb7277fa7d32df0857ed738db52b292d610bc47ba1f471e153d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={"api_key_secret_input": "apiKeySecretInput"},
    )
    class ApiKeyCredentialProviderConfigurationInputProperty:
        def __init__(
            self,
            *,
            api_key_secret_input: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ApiKeySecretInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param api_key_secret_input: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                api_key_credential_provider_configuration_input_property = credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty(
                    api_key_secret_input=credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty(
                        api_key="apiKey",
                        api_key_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                            json_key="jsonKey",
                            secret_id="secretId"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__dc96ea42fac0213fa3b8410f0e4447171ebb218ff0cf4f1bc058d6576c228157)
                check_type(argname="argument api_key_secret_input", value=api_key_secret_input, expected_type=type_hints["api_key_secret_input"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_key_secret_input is not None:
                self._values["api_key_secret_input"] = api_key_secret_input

        @builtins.property
        def api_key_secret_input(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeySecretInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationinput-apikeysecretinput
            '''
            result = self._values.get("api_key_secret_input")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeySecretInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiKeyCredentialProviderConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={"api_key_secret_output": "apiKeySecretOutput"},
    )
    class ApiKeyCredentialProviderConfigurationOutputProperty:
        def __init__(
            self,
            *,
            api_key_secret_output: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ApiKeySecretOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param api_key_secret_output: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                api_key_credential_provider_configuration_output_property = credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty(
                    api_key_secret_output=credentialbroker.CfnCredentialProvider.ApiKeySecretOutputProperty(
                        api_key_secret_arn="apiKeySecretArn",
                        api_key_secret_source="apiKeySecretSource",
                
                        # the properties below are optional
                        api_key_secret_json_key="apiKeySecretJsonKey"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__dbcea910bc8032962b422f2c20cadac8617d00984afa551fc5e2ecf80624875f)
                check_type(argname="argument api_key_secret_output", value=api_key_secret_output, expected_type=type_hints["api_key_secret_output"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_key_secret_output is not None:
                self._values["api_key_secret_output"] = api_key_secret_output

        @builtins.property
        def api_key_secret_output(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeySecretOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-apikeycredentialproviderconfigurationoutput-apikeysecretoutput
            '''
            result = self._values.get("api_key_secret_output")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeySecretOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiKeyCredentialProviderConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_key": "apiKey",
            "api_key_secret_reference": "apiKeySecretReference",
        },
    )
    class ApiKeySecretInputProperty:
        def __init__(
            self,
            *,
            api_key: typing.Optional[builtins.str] = None,
            api_key_secret_reference: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SecretReferenceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param api_key: An API key a credential provider presents to a third party. Write-only on the control plane: supply it when creating or updating a provider and the service stores it in AWS Secrets Manager, where reads return only the ARN of the secret holding it.
            :param api_key_secret_reference: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                api_key_secret_input_property = credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty(
                    api_key="apiKey",
                    api_key_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                        json_key="jsonKey",
                        secret_id="secretId"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fa72961d58335c4c59577aa7b789e7e0ad3f2093a8b6d61d12201c40e0de07d5)
                check_type(argname="argument api_key", value=api_key, expected_type=type_hints["api_key"])
                check_type(argname="argument api_key_secret_reference", value=api_key_secret_reference, expected_type=type_hints["api_key_secret_reference"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_key is not None:
                self._values["api_key"] = api_key
            if api_key_secret_reference is not None:
                self._values["api_key_secret_reference"] = api_key_secret_reference

        @builtins.property
        def api_key(self) -> typing.Optional[builtins.str]:
            '''An API key a credential provider presents to a third party.

            Write-only on the control plane:
            supply it when creating or updating a provider and the service stores it in AWS Secrets
            Manager, where reads return only the ARN of the secret holding it.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretinput.html#cfn-credentialbroker-credentialprovider-apikeysecretinput-apikey
            '''
            result = self._values.get("api_key")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def api_key_secret_reference(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SecretReferenceProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretinput.html#cfn-credentialbroker-credentialprovider-apikeysecretinput-apikeysecretreference
            '''
            result = self._values.get("api_key_secret_reference")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SecretReferenceProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiKeySecretInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ApiKeySecretOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_key_secret_arn": "apiKeySecretArn",
            "api_key_secret_source": "apiKeySecretSource",
            "api_key_secret_json_key": "apiKeySecretJsonKey",
        },
    )
    class ApiKeySecretOutputProperty:
        def __init__(
            self,
            *,
            api_key_secret_arn: builtins.str,
            api_key_secret_source: builtins.str,
            api_key_secret_json_key: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param api_key_secret_arn: 
            :param api_key_secret_source: 
            :param api_key_secret_json_key: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                api_key_secret_output_property = credentialbroker.CfnCredentialProvider.ApiKeySecretOutputProperty(
                    api_key_secret_arn="apiKeySecretArn",
                    api_key_secret_source="apiKeySecretSource",
                
                    # the properties below are optional
                    api_key_secret_json_key="apiKeySecretJsonKey"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__330db8859d06b1b455b3320913b0d8ff4e3de8c1f72b96f590274c4d3ed2d0a8)
                check_type(argname="argument api_key_secret_arn", value=api_key_secret_arn, expected_type=type_hints["api_key_secret_arn"])
                check_type(argname="argument api_key_secret_source", value=api_key_secret_source, expected_type=type_hints["api_key_secret_source"])
                check_type(argname="argument api_key_secret_json_key", value=api_key_secret_json_key, expected_type=type_hints["api_key_secret_json_key"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "api_key_secret_arn": api_key_secret_arn,
                "api_key_secret_source": api_key_secret_source,
            }
            if api_key_secret_json_key is not None:
                self._values["api_key_secret_json_key"] = api_key_secret_json_key

        @builtins.property
        def api_key_secret_arn(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretoutput.html#cfn-credentialbroker-credentialprovider-apikeysecretoutput-apikeysecretarn
            '''
            result = self._values.get("api_key_secret_arn")
            assert result is not None, "Required property 'api_key_secret_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def api_key_secret_source(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretoutput.html#cfn-credentialbroker-credentialprovider-apikeysecretoutput-apikeysecretsource
            '''
            result = self._values.get("api_key_secret_source")
            assert result is not None, "Required property 'api_key_secret_source' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def api_key_secret_json_key(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-apikeysecretoutput.html#cfn-credentialbroker-credentialprovider-apikeysecretoutput-apikeysecretjsonkey
            '''
            result = self._values.get("api_key_secret_json_key")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiKeySecretOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
        },
    )
    class AtlassianOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                atlassian_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0c8e0810dc2ba8b1754f5444346d6349ba3a63a544de3314965844028623912c)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AtlassianOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
        },
    )
    class AtlassianOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                atlassian_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__faed249d723bd731d99343a951cb62b079a44b153992f72d9b31cfce3ee0576d)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AtlassianOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty",
        jsii_struct_bases=[],
        name_mapping={
            "issuer": "issuer",
            "token_endpoint": "tokenEndpoint",
            "authorization_endpoint": "authorizationEndpoint",
        },
    )
    class AuthorizationServerMetadataProperty:
        def __init__(
            self,
            *,
            issuer: builtins.str,
            token_endpoint: builtins.str,
            authorization_endpoint: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param issuer: 
            :param token_endpoint: 
            :param authorization_endpoint: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-authorizationservermetadata.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                authorization_server_metadata_property = credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                    issuer="issuer",
                    token_endpoint="tokenEndpoint",
                
                    # the properties below are optional
                    authorization_endpoint="authorizationEndpoint"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3ee2e8949d3648ae8663ccc21005ec8b73e3c00d3a1dbf430aaf31b8fbe874f4)
                check_type(argname="argument issuer", value=issuer, expected_type=type_hints["issuer"])
                check_type(argname="argument token_endpoint", value=token_endpoint, expected_type=type_hints["token_endpoint"])
                check_type(argname="argument authorization_endpoint", value=authorization_endpoint, expected_type=type_hints["authorization_endpoint"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "issuer": issuer,
                "token_endpoint": token_endpoint,
            }
            if authorization_endpoint is not None:
                self._values["authorization_endpoint"] = authorization_endpoint

        @builtins.property
        def issuer(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-authorizationservermetadata.html#cfn-credentialbroker-credentialprovider-authorizationservermetadata-issuer
            '''
            result = self._values.get("issuer")
            assert result is not None, "Required property 'issuer' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def token_endpoint(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-authorizationservermetadata.html#cfn-credentialbroker-credentialprovider-authorizationservermetadata-tokenendpoint
            '''
            result = self._values.get("token_endpoint")
            assert result is not None, "Required property 'token_endpoint' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def authorization_endpoint(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-authorizationservermetadata.html#cfn-credentialbroker-credentialprovider-authorizationservermetadata-authorizationendpoint
            '''
            result = self._values.get("authorization_endpoint")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AuthorizationServerMetadataProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_id": "clientId",
            "client_authentication_method": "clientAuthenticationMethod",
            "client_secret": "clientSecret",
        },
    )
    class ClientAuthenticationConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_id: builtins.str,
            client_authentication_method: typing.Optional[builtins.str] = None,
            client_secret: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientSecretInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_id: 
            :param client_authentication_method: 
            :param client_secret: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                client_authentication_configuration_input_property = credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                    client_id="clientId",
                
                    # the properties below are optional
                    client_authentication_method="clientAuthenticationMethod",
                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                        client_secret="clientSecret",
                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                            json_key="jsonKey",
                            secret_id="secretId"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c896c17b51c333099975f419c8c4892990a0c5c7ab43e4c62c29e7b172126bfa)
                check_type(argname="argument client_id", value=client_id, expected_type=type_hints["client_id"])
                check_type(argname="argument client_authentication_method", value=client_authentication_method, expected_type=type_hints["client_authentication_method"])
                check_type(argname="argument client_secret", value=client_secret, expected_type=type_hints["client_secret"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "client_id": client_id,
            }
            if client_authentication_method is not None:
                self._values["client_authentication_method"] = client_authentication_method
            if client_secret is not None:
                self._values["client_secret"] = client_secret

        @builtins.property
        def client_id(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientid
            '''
            result = self._values.get("client_id")
            assert result is not None, "Required property 'client_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def client_authentication_method(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientauthenticationmethod
            '''
            result = self._values.get("client_authentication_method")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_secret(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientSecretInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientsecret
            '''
            result = self._values.get("client_secret")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientSecretInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ClientAuthenticationConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_method": "clientAuthenticationMethod",
            "client_id": "clientId",
            "client_secret_arn": "clientSecretArn",
            "client_secret_json_key": "clientSecretJsonKey",
            "client_secret_source": "clientSecretSource",
        },
    )
    class ClientAuthenticationConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_method: typing.Optional[builtins.str] = None,
            client_id: typing.Optional[builtins.str] = None,
            client_secret_arn: typing.Optional[builtins.str] = None,
            client_secret_json_key: typing.Optional[builtins.str] = None,
            client_secret_source: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param client_authentication_method: 
            :param client_id: 
            :param client_secret_arn: 
            :param client_secret_json_key: 
            :param client_secret_source: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                client_authentication_configuration_output_property = credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                    client_authentication_method="clientAuthenticationMethod",
                    client_id="clientId",
                    client_secret_arn="clientSecretArn",
                    client_secret_json_key="clientSecretJsonKey",
                    client_secret_source="clientSecretSource"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__20b42b4a282701f02c09eb9a910d8c4d18400a8c2e6124cf50fec741a0e475d7)
                check_type(argname="argument client_authentication_method", value=client_authentication_method, expected_type=type_hints["client_authentication_method"])
                check_type(argname="argument client_id", value=client_id, expected_type=type_hints["client_id"])
                check_type(argname="argument client_secret_arn", value=client_secret_arn, expected_type=type_hints["client_secret_arn"])
                check_type(argname="argument client_secret_json_key", value=client_secret_json_key, expected_type=type_hints["client_secret_json_key"])
                check_type(argname="argument client_secret_source", value=client_secret_source, expected_type=type_hints["client_secret_source"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_method is not None:
                self._values["client_authentication_method"] = client_authentication_method
            if client_id is not None:
                self._values["client_id"] = client_id
            if client_secret_arn is not None:
                self._values["client_secret_arn"] = client_secret_arn
            if client_secret_json_key is not None:
                self._values["client_secret_json_key"] = client_secret_json_key
            if client_secret_source is not None:
                self._values["client_secret_source"] = client_secret_source

        @builtins.property
        def client_authentication_method(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientauthenticationmethod
            '''
            result = self._values.get("client_authentication_method")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_id(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientid
            '''
            result = self._values.get("client_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_secret_arn(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretarn
            '''
            result = self._values.get("client_secret_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_secret_json_key(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretjsonkey
            '''
            result = self._values.get("client_secret_json_key")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_secret_source(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretsource
            '''
            result = self._values.get("client_secret_source")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ClientAuthenticationConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ClientSecretInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_secret": "clientSecret",
            "client_secret_reference": "clientSecretReference",
        },
    )
    class ClientSecretInputProperty:
        def __init__(
            self,
            *,
            client_secret: typing.Optional[builtins.str] = None,
            client_secret_reference: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SecretReferenceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_secret: 
            :param client_secret_reference: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientsecretinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                client_secret_input_property = credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                    client_secret="clientSecret",
                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                        json_key="jsonKey",
                        secret_id="secretId"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__200c481933fa532f4594a2264bed465f405a334cbf8ac13c144a38456416855d)
                check_type(argname="argument client_secret", value=client_secret, expected_type=type_hints["client_secret"])
                check_type(argname="argument client_secret_reference", value=client_secret_reference, expected_type=type_hints["client_secret_reference"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_secret is not None:
                self._values["client_secret"] = client_secret
            if client_secret_reference is not None:
                self._values["client_secret_reference"] = client_secret_reference

        @builtins.property
        def client_secret(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientsecretinput.html#cfn-credentialbroker-credentialprovider-clientsecretinput-clientsecret
            '''
            result = self._values.get("client_secret")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def client_secret_reference(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SecretReferenceProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-clientsecretinput.html#cfn-credentialbroker-credentialprovider-clientsecretinput-clientsecretreference
            '''
            result = self._values.get("client_secret_reference")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SecretReferenceProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ClientSecretInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "user_pool_id": "userPoolId",
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "cognito_region": "cognitoRegion",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class CognitoOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            user_pool_id: builtins.str,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            cognito_region: typing.Optional[builtins.str] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param user_pool_id: 
            :param client_authentication_configuration: 
            :param cognito_region: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                cognito_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                    user_pool_id="userPoolId",
                
                    # the properties below are optional
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    cognito_region="cognitoRegion",
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6d416a7e0785b3394966d89b77586ca3a8806244b701fa7e65f5fce0542f275e)
                check_type(argname="argument user_pool_id", value=user_pool_id, expected_type=type_hints["user_pool_id"])
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument cognito_region", value=cognito_region, expected_type=type_hints["cognito_region"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "user_pool_id": user_pool_id,
            }
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if cognito_region is not None:
                self._values["cognito_region"] = cognito_region
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def user_pool_id(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-userpoolid
            '''
            result = self._values.get("user_pool_id")
            assert result is not None, "Required property 'user_pool_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        @builtins.property
        def cognito_region(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-cognitoregion
            '''
            result = self._values.get("cognito_region")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationinput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CognitoOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class CognitoOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                cognito_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3ece57ce2c0a2f4e67670993a086c2e378f23a508b5e69fc91d9ecb3a1345140)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-cognitooauthconfigurationoutput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CognitoOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_key_configuration": "apiKeyConfiguration",
            "oauth_configuration": "oauthConfiguration",
        },
    )
    class CredentialProviderConfigurationInputProperty:
        def __init__(
            self,
            *,
            api_key_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param api_key_configuration: 
            :param oauth_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # inherit_from_pool: Any
                # no_client: Any
                
                credential_provider_configuration_input_property = credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationInputProperty(
                    api_key_configuration=credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty(
                        api_key_secret_input=credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty(
                            api_key="apiKey",
                            api_key_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    oauth_configuration=credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty(
                        allowed_grant_types=["allowedGrantTypes"],
                        allowed_session_binding_urls=["allowedSessionBindingUrls"],
                        provider_encryption_configuration=credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty(
                            customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                                kms_key_identifier="kmsKeyIdentifier"
                            ),
                            inherit_from_pool=inherit_from_pool
                        ),
                        vendor_configuration_input=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty(
                            atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                                user_pool_id="userPoolId",
                
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                cognito_region="cognitoRegion",
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
                
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
                
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
                
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                ),
                                tenant_id="tenantId"
                            ),
                            okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                                okta_domain="oktaDomain",
                
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
                
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                                instance_url="instanceUrl",
                
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
                
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__5bb38095d7b0126132ee81bb05dbac921ec2b480fcf9f824e8536fb859dba8e1)
                check_type(argname="argument api_key_configuration", value=api_key_configuration, expected_type=type_hints["api_key_configuration"])
                check_type(argname="argument oauth_configuration", value=oauth_configuration, expected_type=type_hints["oauth_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_key_configuration is not None:
                self._values["api_key_configuration"] = api_key_configuration
            if oauth_configuration is not None:
                self._values["oauth_configuration"] = oauth_configuration

        @builtins.property
        def api_key_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-apikeyconfiguration
            '''
            result = self._values.get("api_key_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty"]], result)

        @builtins.property
        def oauth_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationinput-oauthconfiguration
            '''
            result = self._values.get("oauth_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CredentialProviderConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_key_configuration": "apiKeyConfiguration",
            "oauth_configuration": "oauthConfiguration",
        },
    )
    class CredentialProviderConfigurationOutputProperty:
        def __init__(
            self,
            *,
            api_key_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param api_key_configuration: 
            :param oauth_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                # service_managed: Any
                
                credential_provider_configuration_output_property = credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationOutputProperty(
                    api_key_configuration=credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty(
                        api_key_secret_output=credentialbroker.CfnCredentialProvider.ApiKeySecretOutputProperty(
                            api_key_secret_arn="apiKeySecretArn",
                            api_key_secret_source="apiKeySecretSource",
                
                            # the properties below are optional
                            api_key_secret_json_key="apiKeySecretJsonKey"
                        )
                    ),
                    oauth_configuration=credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty(
                        allowed_grant_types=["allowedGrantTypes"],
                
                        # the properties below are optional
                        allowed_session_binding_urls=["allowedSessionBindingUrls"],
                        callback_urls=["callbackUrls"],
                        encryption_configuration=credentialbroker.CfnCredentialProvider.EncryptionConfigurationProperty(
                            customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                                kms_key_identifier="kmsKeyIdentifier"
                            ),
                            service_managed=service_managed
                        ),
                        encryption_source="encryptionSource",
                        idc_instance_arn="idcInstanceArn",
                        identity_center_application_arn="identityCenterApplicationArn",
                        vendor_configuration_output=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationOutputProperty(
                            atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                )
                            ),
                            cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_id="clientId",
                                            client_secret_arn="clientSecretArn",
                                            client_secret_json_key="clientSecretJsonKey",
                                            client_secret_source="clientSecretSource"
                                        )
                                    )
                                )
                            ),
                            custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_id="clientId",
                                            client_secret_arn="clientSecretArn",
                                            client_secret_json_key="clientSecretJsonKey",
                                            client_secret_source="clientSecretSource"
                                        )
                                    )
                                )
                            ),
                            github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                )
                            ),
                            google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                )
                            ),
                            linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                )
                            ),
                            microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_id="clientId",
                                            client_secret_arn="clientSecretArn",
                                            client_secret_json_key="clientSecretJsonKey",
                                            client_secret_source="clientSecretSource"
                                        )
                                    )
                                )
                            ),
                            okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_id="clientId",
                                            client_secret_arn="clientSecretArn",
                                            client_secret_json_key="clientSecretJsonKey",
                                            client_secret_source="clientSecretSource"
                                        )
                                    )
                                )
                            ),
                            salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
                
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                        actor_token_content="actorTokenContent",
                
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_id="clientId",
                                            client_secret_arn="clientSecretArn",
                                            client_secret_json_key="clientSecretJsonKey",
                                            client_secret_source="clientSecretSource"
                                        )
                                    )
                                )
                            ),
                            slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationOutputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                ),
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
                
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fb2bc70741b3a47cc1162c715c9bbeb1ceea3ac927515b75f9230daf0e635738)
                check_type(argname="argument api_key_configuration", value=api_key_configuration, expected_type=type_hints["api_key_configuration"])
                check_type(argname="argument oauth_configuration", value=oauth_configuration, expected_type=type_hints["oauth_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_key_configuration is not None:
                self._values["api_key_configuration"] = api_key_configuration
            if oauth_configuration is not None:
                self._values["oauth_configuration"] = oauth_configuration

        @builtins.property
        def api_key_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-apikeyconfiguration
            '''
            result = self._values.get("api_key_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-credentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-credentialproviderconfigurationoutput-oauthconfiguration
            '''
            result = self._values.get("oauth_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CredentialProviderConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "oauth_discovery": "oauthDiscovery",
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class CustomOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            oauth_discovery: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]],
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param oauth_discovery: 
            :param client_authentication_configuration: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                custom_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                
                    # the properties below are optional
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9d66c4e14cec9a1cd20ab918a40916d9862b75860f4896617d6f1030791ba252)
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "oauth_discovery": oauth_discovery,
            }
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationinput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            assert result is not None, "Required property 'oauth_discovery' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"], result)

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationinput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class CustomOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                custom_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c863be844d31202c72ef2d55cb0f6bb35cacf6c608265a64652ac8dec241e088)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-customoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty",
        jsii_struct_bases=[],
        name_mapping={"kms_key_identifier": "kmsKeyIdentifier"},
    )
    class CustomerManagedEncryptionProperty:
        def __init__(self, *, kms_key_identifier: builtins.str) -> None:
            '''
            :param kms_key_identifier: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customermanagedencryption.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                customer_managed_encryption_property = credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                    kms_key_identifier="kmsKeyIdentifier"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__298d49c9a6ae2dd3a4d6621627e1729d2b364fc05beb143a28e541b7324f0430)
                check_type(argname="argument kms_key_identifier", value=kms_key_identifier, expected_type=type_hints["kms_key_identifier"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "kms_key_identifier": kms_key_identifier,
            }

        @builtins.property
        def kms_key_identifier(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-customermanagedencryption.html#cfn-credentialbroker-credentialprovider-customermanagedencryption-kmskeyidentifier
            '''
            result = self._values.get("kms_key_identifier")
            assert result is not None, "Required property 'kms_key_identifier' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomerManagedEncryptionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.EncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "customer_managed": "customerManaged",
            "service_managed": "serviceManaged",
        },
    )
    class EncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            customer_managed: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CustomerManagedEncryptionProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            service_managed: typing.Any = None,
        ) -> None:
            '''
            :param customer_managed: 
            :param service_managed: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-encryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # service_managed: Any
                
                encryption_configuration_property = credentialbroker.CfnCredentialProvider.EncryptionConfigurationProperty(
                    customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                        kms_key_identifier="kmsKeyIdentifier"
                    ),
                    service_managed=service_managed
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fd8b11153844a0d92d650f600b75f707cad26f27e182618b235690693d807c87)
                check_type(argname="argument customer_managed", value=customer_managed, expected_type=type_hints["customer_managed"])
                check_type(argname="argument service_managed", value=service_managed, expected_type=type_hints["service_managed"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if customer_managed is not None:
                self._values["customer_managed"] = customer_managed
            if service_managed is not None:
                self._values["service_managed"] = service_managed

        @builtins.property
        def customer_managed(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomerManagedEncryptionProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-encryptionconfiguration.html#cfn-credentialbroker-credentialprovider-encryptionconfiguration-customermanaged
            '''
            result = self._values.get("customer_managed")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomerManagedEncryptionProperty"]], result)

        @builtins.property
        def service_managed(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-encryptionconfiguration.html#cfn-credentialbroker-credentialprovider-encryptionconfiguration-servicemanaged
            '''
            result = self._values.get("service_managed")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
        },
    )
    class GithubOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                github_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bdcee728a084d50c5a5cbfbb1f13fa5ec4cc16c552048572fa69b5df616fe759)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-githuboauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GithubOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
        },
    )
    class GithubOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                github_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__77276de601609124eb153a3a958385e8f69c50d83cfa50291ea2f44f4faafd9c)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-githuboauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-githuboauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GithubOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
        },
    )
    class GoogleOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                google_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__57129f36da657742a58bd8cb8123034cc8c6904e446b46e4fac51237fba11282)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-googleoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GoogleOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
        },
    )
    class GoogleOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                google_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__38397e4dfb5ff779fef0ba445d9ef24bec27bdf09e2db989ca2d41b8fdb065a1)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-googleoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-googleoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GoogleOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
        },
    )
    class LinkedinOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                linkedin_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e1ffb7ac2fc454bb0f50303c2f184483da03091f10ed4ed193a500da023ed30a)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-linkedinoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "LinkedinOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
        },
    )
    class LinkedinOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                linkedin_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__74c6891f9d4f63c4562dc810f2218090ae6b0f78330a9ab961da8fdf2f1748a1)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "LinkedinOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
            "tenant_id": "tenantId",
        },
    )
    class MicrosoftOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            tenant_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param on_behalf_of_token_exchange_configuration: 
            :param tenant_id: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                microsoft_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    ),
                    tenant_id="tenantId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ea83e9582d08dc034c0733bb8cab36a2cf2586c92fbfff1634b16cdeb096b10d)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
                check_type(argname="argument tenant_id", value=tenant_id, expected_type=type_hints["tenant_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration
            if tenant_id is not None:
                self._values["tenant_id"] = tenant_id

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationinput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]], result)

        @builtins.property
        def tenant_id(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationinput-tenantid
            '''
            result = self._values.get("tenant_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MicrosoftOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class MicrosoftOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                microsoft_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__5f7c8f431f3b813919ca6a329af5f9f1fb053efbf593d3db19f91913d3a0e1a1)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MicrosoftOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "allowed_grant_types": "allowedGrantTypes",
            "allowed_session_binding_urls": "allowedSessionBindingUrls",
            "provider_encryption_configuration": "providerEncryptionConfiguration",
            "vendor_configuration_input": "vendorConfigurationInput",
        },
    )
    class OAuthCredentialProviderConfigurationInputProperty:
        def __init__(
            self,
            *,
            allowed_grant_types: typing.Optional[typing.Sequence[builtins.str]] = None,
            allowed_session_binding_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
            provider_encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ProviderEncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            vendor_configuration_input: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthVendorConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param allowed_grant_types: 
            :param allowed_session_binding_urls: 
            :param provider_encryption_configuration: 
            :param vendor_configuration_input: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # inherit_from_pool: Any
                # no_client: Any
                
                o_auth_credential_provider_configuration_input_property = credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty(
                    allowed_grant_types=["allowedGrantTypes"],
                    allowed_session_binding_urls=["allowedSessionBindingUrls"],
                    provider_encryption_configuration=credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty(
                        customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                            kms_key_identifier="kmsKeyIdentifier"
                        ),
                        inherit_from_pool=inherit_from_pool
                    ),
                    vendor_configuration_input=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty(
                        atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                            user_pool_id="userPoolId",
                
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            cognito_region="cognitoRegion",
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
                
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
                
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        ),
                        microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
                
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            ),
                            tenant_id="tenantId"
                        ),
                        okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                            okta_domain="oktaDomain",
                
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
                
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                            instance_url="instanceUrl",
                
                            # the properties below are optional
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                        client_id="clientId",
                
                                        # the properties below are optional
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                            client_secret="clientSecret",
                                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                json_key="jsonKey",
                                                secret_id="secretId"
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b95517cb0190fa6c5fb78629dd300e32016b1fba4c49d8b300f806d1e37d2468)
                check_type(argname="argument allowed_grant_types", value=allowed_grant_types, expected_type=type_hints["allowed_grant_types"])
                check_type(argname="argument allowed_session_binding_urls", value=allowed_session_binding_urls, expected_type=type_hints["allowed_session_binding_urls"])
                check_type(argname="argument provider_encryption_configuration", value=provider_encryption_configuration, expected_type=type_hints["provider_encryption_configuration"])
                check_type(argname="argument vendor_configuration_input", value=vendor_configuration_input, expected_type=type_hints["vendor_configuration_input"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if allowed_grant_types is not None:
                self._values["allowed_grant_types"] = allowed_grant_types
            if allowed_session_binding_urls is not None:
                self._values["allowed_session_binding_urls"] = allowed_session_binding_urls
            if provider_encryption_configuration is not None:
                self._values["provider_encryption_configuration"] = provider_encryption_configuration
            if vendor_configuration_input is not None:
                self._values["vendor_configuration_input"] = vendor_configuration_input

        @builtins.property
        def allowed_grant_types(self) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedgranttypes
            '''
            result = self._values.get("allowed_grant_types")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def allowed_session_binding_urls(
            self,
        ) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedsessionbindingurls
            '''
            result = self._values.get("allowed_session_binding_urls")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def provider_encryption_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ProviderEncryptionConfigurationProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-providerencryptionconfiguration
            '''
            result = self._values.get("provider_encryption_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ProviderEncryptionConfigurationProperty"]], result)

        @builtins.property
        def vendor_configuration_input(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthVendorConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-vendorconfigurationinput
            '''
            result = self._values.get("vendor_configuration_input")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthVendorConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OAuthCredentialProviderConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "allowed_grant_types": "allowedGrantTypes",
            "allowed_session_binding_urls": "allowedSessionBindingUrls",
            "callback_urls": "callbackUrls",
            "encryption_configuration": "encryptionConfiguration",
            "encryption_source": "encryptionSource",
            "idc_instance_arn": "idcInstanceArn",
            "identity_center_application_arn": "identityCenterApplicationArn",
            "vendor_configuration_output": "vendorConfigurationOutput",
        },
    )
    class OAuthCredentialProviderConfigurationOutputProperty:
        def __init__(
            self,
            *,
            allowed_grant_types: typing.Sequence[builtins.str],
            allowed_session_binding_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
            callback_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
            encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            encryption_source: typing.Optional[builtins.str] = None,
            idc_instance_arn: typing.Optional[builtins.str] = None,
            identity_center_application_arn: typing.Optional[builtins.str] = None,
            vendor_configuration_output: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthVendorConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param allowed_grant_types: 
            :param allowed_session_binding_urls: 
            :param callback_urls: 
            :param encryption_configuration: 
            :param encryption_source: 
            :param idc_instance_arn: 
            :param identity_center_application_arn: 
            :param vendor_configuration_output: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                # service_managed: Any
                
                o_auth_credential_provider_configuration_output_property = credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty(
                    allowed_grant_types=["allowedGrantTypes"],
                
                    # the properties below are optional
                    allowed_session_binding_urls=["allowedSessionBindingUrls"],
                    callback_urls=["callbackUrls"],
                    encryption_configuration=credentialbroker.CfnCredentialProvider.EncryptionConfigurationProperty(
                        customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                            kms_key_identifier="kmsKeyIdentifier"
                        ),
                        service_managed=service_managed
                    ),
                    encryption_source="encryptionSource",
                    idc_instance_arn="idcInstanceArn",
                    identity_center_application_arn="identityCenterApplicationArn",
                    vendor_configuration_output=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationOutputProperty(
                        atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            )
                        ),
                        cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_id="clientId",
                                        client_secret_arn="clientSecretArn",
                                        client_secret_json_key="clientSecretJsonKey",
                                        client_secret_source="clientSecretSource"
                                    )
                                )
                            )
                        ),
                        custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_id="clientId",
                                        client_secret_arn="clientSecretArn",
                                        client_secret_json_key="clientSecretJsonKey",
                                        client_secret_source="clientSecretSource"
                                    )
                                )
                            )
                        ),
                        github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            )
                        ),
                        google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            )
                        ),
                        linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            )
                        ),
                        microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_id="clientId",
                                        client_secret_arn="clientSecretArn",
                                        client_secret_json_key="clientSecretJsonKey",
                                        client_secret_source="clientSecretSource"
                                    )
                                )
                            )
                        ),
                        okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_id="clientId",
                                        client_secret_arn="clientSecretArn",
                                        client_secret_json_key="clientSecretJsonKey",
                                        client_secret_source="clientSecretSource"
                                    )
                                )
                            )
                        ),
                        salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            ),
                            on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                                subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                    credential_provider="credentialProvider",
                                    credential_provider_self=credential_provider_self,
                                    iam_identity_center=iam_identity_center
                                ),
                
                                # the properties below are optional
                                token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                    actor_token_content="actorTokenContent",
                
                                    # the properties below are optional
                                    actor_token_scopes=["actorTokenScopes"]
                                ),
                                token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                    no_client=no_client,
                                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                        client_authentication_method="clientAuthenticationMethod",
                                        client_id="clientId",
                                        client_secret_arn="clientSecretArn",
                                        client_secret_json_key="clientSecretJsonKey",
                                        client_secret_source="clientSecretSource"
                                    )
                                )
                            )
                        ),
                        slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationOutputProperty(
                            client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            ),
                            oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                    issuer="issuer",
                                    token_endpoint="tokenEndpoint",
                
                                    # the properties below are optional
                                    authorization_endpoint="authorizationEndpoint"
                                ),
                                discovery_url="discoveryUrl"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0c1273cccdb47ae77557c5d0432125751f22bb26b055bddd2da32d4405f9d2c0)
                check_type(argname="argument allowed_grant_types", value=allowed_grant_types, expected_type=type_hints["allowed_grant_types"])
                check_type(argname="argument allowed_session_binding_urls", value=allowed_session_binding_urls, expected_type=type_hints["allowed_session_binding_urls"])
                check_type(argname="argument callback_urls", value=callback_urls, expected_type=type_hints["callback_urls"])
                check_type(argname="argument encryption_configuration", value=encryption_configuration, expected_type=type_hints["encryption_configuration"])
                check_type(argname="argument encryption_source", value=encryption_source, expected_type=type_hints["encryption_source"])
                check_type(argname="argument idc_instance_arn", value=idc_instance_arn, expected_type=type_hints["idc_instance_arn"])
                check_type(argname="argument identity_center_application_arn", value=identity_center_application_arn, expected_type=type_hints["identity_center_application_arn"])
                check_type(argname="argument vendor_configuration_output", value=vendor_configuration_output, expected_type=type_hints["vendor_configuration_output"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "allowed_grant_types": allowed_grant_types,
            }
            if allowed_session_binding_urls is not None:
                self._values["allowed_session_binding_urls"] = allowed_session_binding_urls
            if callback_urls is not None:
                self._values["callback_urls"] = callback_urls
            if encryption_configuration is not None:
                self._values["encryption_configuration"] = encryption_configuration
            if encryption_source is not None:
                self._values["encryption_source"] = encryption_source
            if idc_instance_arn is not None:
                self._values["idc_instance_arn"] = idc_instance_arn
            if identity_center_application_arn is not None:
                self._values["identity_center_application_arn"] = identity_center_application_arn
            if vendor_configuration_output is not None:
                self._values["vendor_configuration_output"] = vendor_configuration_output

        @builtins.property
        def allowed_grant_types(self) -> typing.List[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedgranttypes
            '''
            result = self._values.get("allowed_grant_types")
            assert result is not None, "Required property 'allowed_grant_types' is missing"
            return typing.cast(typing.List[builtins.str], result)

        @builtins.property
        def allowed_session_binding_urls(
            self,
        ) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedsessionbindingurls
            '''
            result = self._values.get("allowed_session_binding_urls")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def callback_urls(self) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-callbackurls
            '''
            result = self._values.get("callback_urls")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def encryption_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.EncryptionConfigurationProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionconfiguration
            '''
            result = self._values.get("encryption_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.EncryptionConfigurationProperty"]], result)

        @builtins.property
        def encryption_source(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionsource
            '''
            result = self._values.get("encryption_source")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def idc_instance_arn(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-idcinstancearn
            '''
            result = self._values.get("idc_instance_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def identity_center_application_arn(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-identitycenterapplicationarn
            '''
            result = self._values.get("identity_center_application_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def vendor_configuration_output(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthVendorConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-vendorconfigurationoutput
            '''
            result = self._values.get("vendor_configuration_output")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthVendorConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OAuthCredentialProviderConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty",
        jsii_struct_bases=[],
        name_mapping={
            "authorization_server_metadata": "authorizationServerMetadata",
            "discovery_url": "discoveryUrl",
        },
    )
    class OAuthDiscoveryProperty:
        def __init__(
            self,
            *,
            authorization_server_metadata: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.AuthorizationServerMetadataProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            discovery_url: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param authorization_server_metadata: 
            :param discovery_url: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthdiscovery.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                o_auth_discovery_property = credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                        issuer="issuer",
                        token_endpoint="tokenEndpoint",
                
                        # the properties below are optional
                        authorization_endpoint="authorizationEndpoint"
                    ),
                    discovery_url="discoveryUrl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2c6b3dfe20669832cefe41663684bbc554db6968d9df782e6018527b39d2d540)
                check_type(argname="argument authorization_server_metadata", value=authorization_server_metadata, expected_type=type_hints["authorization_server_metadata"])
                check_type(argname="argument discovery_url", value=discovery_url, expected_type=type_hints["discovery_url"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if authorization_server_metadata is not None:
                self._values["authorization_server_metadata"] = authorization_server_metadata
            if discovery_url is not None:
                self._values["discovery_url"] = discovery_url

        @builtins.property
        def authorization_server_metadata(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AuthorizationServerMetadataProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthdiscovery.html#cfn-credentialbroker-credentialprovider-oauthdiscovery-authorizationservermetadata
            '''
            result = self._values.get("authorization_server_metadata")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AuthorizationServerMetadataProperty"]], result)

        @builtins.property
        def discovery_url(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthdiscovery.html#cfn-credentialbroker-credentialprovider-oauthdiscovery-discoveryurl
            '''
            result = self._values.get("discovery_url")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OAuthDiscoveryProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "atlassian_configuration": "atlassianConfiguration",
            "cognito_configuration": "cognitoConfiguration",
            "custom_configuration": "customConfiguration",
            "github_configuration": "githubConfiguration",
            "google_configuration": "googleConfiguration",
            "linkedin_configuration": "linkedinConfiguration",
            "microsoft_configuration": "microsoftConfiguration",
            "okta_configuration": "oktaConfiguration",
            "salesforce_configuration": "salesforceConfiguration",
            "slack_configuration": "slackConfiguration",
        },
    )
    class OAuthVendorConfigurationInputProperty:
        def __init__(
            self,
            *,
            atlassian_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            cognito_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CognitoOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            custom_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CustomOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            github_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.GithubOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            google_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.GoogleOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            linkedin_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            microsoft_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            okta_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OktaOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            salesforce_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            slack_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SlackOAuthConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param atlassian_configuration: 
            :param cognito_configuration: 
            :param custom_configuration: 
            :param github_configuration: 
            :param google_configuration: 
            :param linkedin_configuration: 
            :param microsoft_configuration: 
            :param okta_configuration: 
            :param salesforce_configuration: 
            :param slack_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                o_auth_vendor_configuration_input_property = credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty(
                    atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    ),
                    cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                        user_pool_id="userPoolId",
                
                        # the properties below are optional
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        ),
                        cognito_region="cognitoRegion",
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                
                        # the properties below are optional
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    ),
                    google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    ),
                    linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    ),
                    microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        ),
                        tenant_id="tenantId"
                    ),
                    okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                        okta_domain="oktaDomain",
                
                        # the properties below are optional
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                        instance_url="instanceUrl",
                
                        # the properties below are optional
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
                
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7a5b139a8ad6927f5ef071a624ed34afa534799e1be40111f57e01c19f4effe4)
                check_type(argname="argument atlassian_configuration", value=atlassian_configuration, expected_type=type_hints["atlassian_configuration"])
                check_type(argname="argument cognito_configuration", value=cognito_configuration, expected_type=type_hints["cognito_configuration"])
                check_type(argname="argument custom_configuration", value=custom_configuration, expected_type=type_hints["custom_configuration"])
                check_type(argname="argument github_configuration", value=github_configuration, expected_type=type_hints["github_configuration"])
                check_type(argname="argument google_configuration", value=google_configuration, expected_type=type_hints["google_configuration"])
                check_type(argname="argument linkedin_configuration", value=linkedin_configuration, expected_type=type_hints["linkedin_configuration"])
                check_type(argname="argument microsoft_configuration", value=microsoft_configuration, expected_type=type_hints["microsoft_configuration"])
                check_type(argname="argument okta_configuration", value=okta_configuration, expected_type=type_hints["okta_configuration"])
                check_type(argname="argument salesforce_configuration", value=salesforce_configuration, expected_type=type_hints["salesforce_configuration"])
                check_type(argname="argument slack_configuration", value=slack_configuration, expected_type=type_hints["slack_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if atlassian_configuration is not None:
                self._values["atlassian_configuration"] = atlassian_configuration
            if cognito_configuration is not None:
                self._values["cognito_configuration"] = cognito_configuration
            if custom_configuration is not None:
                self._values["custom_configuration"] = custom_configuration
            if github_configuration is not None:
                self._values["github_configuration"] = github_configuration
            if google_configuration is not None:
                self._values["google_configuration"] = google_configuration
            if linkedin_configuration is not None:
                self._values["linkedin_configuration"] = linkedin_configuration
            if microsoft_configuration is not None:
                self._values["microsoft_configuration"] = microsoft_configuration
            if okta_configuration is not None:
                self._values["okta_configuration"] = okta_configuration
            if salesforce_configuration is not None:
                self._values["salesforce_configuration"] = salesforce_configuration
            if slack_configuration is not None:
                self._values["slack_configuration"] = slack_configuration

        @builtins.property
        def atlassian_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-atlassianconfiguration
            '''
            result = self._values.get("atlassian_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def cognito_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CognitoOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-cognitoconfiguration
            '''
            result = self._values.get("cognito_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CognitoOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def custom_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-customconfiguration
            '''
            result = self._values.get("custom_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def github_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GithubOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-githubconfiguration
            '''
            result = self._values.get("github_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GithubOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def google_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GoogleOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-googleconfiguration
            '''
            result = self._values.get("google_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GoogleOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def linkedin_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-linkedinconfiguration
            '''
            result = self._values.get("linkedin_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def microsoft_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-microsoftconfiguration
            '''
            result = self._values.get("microsoft_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def okta_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OktaOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-oktaconfiguration
            '''
            result = self._values.get("okta_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OktaOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def salesforce_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-salesforceconfiguration
            '''
            result = self._values.get("salesforce_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty"]], result)

        @builtins.property
        def slack_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SlackOAuthConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-slackconfiguration
            '''
            result = self._values.get("slack_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SlackOAuthConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OAuthVendorConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "atlassian_configuration": "atlassianConfiguration",
            "cognito_configuration": "cognitoConfiguration",
            "custom_configuration": "customConfiguration",
            "github_configuration": "githubConfiguration",
            "google_configuration": "googleConfiguration",
            "linkedin_configuration": "linkedinConfiguration",
            "microsoft_configuration": "microsoftConfiguration",
            "okta_configuration": "oktaConfiguration",
            "salesforce_configuration": "salesforceConfiguration",
            "slack_configuration": "slackConfiguration",
        },
    )
    class OAuthVendorConfigurationOutputProperty:
        def __init__(
            self,
            *,
            atlassian_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            cognito_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            custom_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CustomOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            github_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.GithubOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            google_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            linkedin_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            microsoft_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            okta_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OktaOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            salesforce_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            slack_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SlackOAuthConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param atlassian_configuration: 
            :param cognito_configuration: 
            :param custom_configuration: 
            :param github_configuration: 
            :param google_configuration: 
            :param linkedin_configuration: 
            :param microsoft_configuration: 
            :param okta_configuration: 
            :param salesforce_configuration: 
            :param slack_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                o_auth_vendor_configuration_output_property = credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationOutputProperty(
                    atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        )
                    ),
                    cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                )
                            )
                        )
                    ),
                    custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                )
                            )
                        )
                    ),
                    github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        )
                    ),
                    google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        )
                    ),
                    linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        )
                    ),
                    microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                )
                            )
                        )
                    ),
                    okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                )
                            )
                        )
                    ),
                    salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        ),
                        on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                            subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                credential_provider="credentialProvider",
                                credential_provider_self=credential_provider_self,
                                iam_identity_center=iam_identity_center
                            ),
                
                            # the properties below are optional
                            token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                                actor_token_content="actorTokenContent",
                
                                # the properties below are optional
                                actor_token_scopes=["actorTokenScopes"]
                            ),
                            token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                                no_client=no_client,
                                requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_id="clientId",
                                    client_secret_arn="clientSecretArn",
                                    client_secret_json_key="clientSecretJsonKey",
                                    client_secret_source="clientSecretSource"
                                )
                            )
                        )
                    ),
                    slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationOutputProperty(
                        client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        ),
                        oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                            authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                issuer="issuer",
                                token_endpoint="tokenEndpoint",
                
                                # the properties below are optional
                                authorization_endpoint="authorizationEndpoint"
                            ),
                            discovery_url="discoveryUrl"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a586d2434ba614fe14b02d0f54c02a75eb37a8f20b2083fa5cce4aabdf796125)
                check_type(argname="argument atlassian_configuration", value=atlassian_configuration, expected_type=type_hints["atlassian_configuration"])
                check_type(argname="argument cognito_configuration", value=cognito_configuration, expected_type=type_hints["cognito_configuration"])
                check_type(argname="argument custom_configuration", value=custom_configuration, expected_type=type_hints["custom_configuration"])
                check_type(argname="argument github_configuration", value=github_configuration, expected_type=type_hints["github_configuration"])
                check_type(argname="argument google_configuration", value=google_configuration, expected_type=type_hints["google_configuration"])
                check_type(argname="argument linkedin_configuration", value=linkedin_configuration, expected_type=type_hints["linkedin_configuration"])
                check_type(argname="argument microsoft_configuration", value=microsoft_configuration, expected_type=type_hints["microsoft_configuration"])
                check_type(argname="argument okta_configuration", value=okta_configuration, expected_type=type_hints["okta_configuration"])
                check_type(argname="argument salesforce_configuration", value=salesforce_configuration, expected_type=type_hints["salesforce_configuration"])
                check_type(argname="argument slack_configuration", value=slack_configuration, expected_type=type_hints["slack_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if atlassian_configuration is not None:
                self._values["atlassian_configuration"] = atlassian_configuration
            if cognito_configuration is not None:
                self._values["cognito_configuration"] = cognito_configuration
            if custom_configuration is not None:
                self._values["custom_configuration"] = custom_configuration
            if github_configuration is not None:
                self._values["github_configuration"] = github_configuration
            if google_configuration is not None:
                self._values["google_configuration"] = google_configuration
            if linkedin_configuration is not None:
                self._values["linkedin_configuration"] = linkedin_configuration
            if microsoft_configuration is not None:
                self._values["microsoft_configuration"] = microsoft_configuration
            if okta_configuration is not None:
                self._values["okta_configuration"] = okta_configuration
            if salesforce_configuration is not None:
                self._values["salesforce_configuration"] = salesforce_configuration
            if slack_configuration is not None:
                self._values["slack_configuration"] = slack_configuration

        @builtins.property
        def atlassian_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-atlassianconfiguration
            '''
            result = self._values.get("atlassian_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def cognito_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-cognitoconfiguration
            '''
            result = self._values.get("cognito_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def custom_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-customconfiguration
            '''
            result = self._values.get("custom_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def github_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GithubOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-githubconfiguration
            '''
            result = self._values.get("github_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GithubOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def google_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-googleconfiguration
            '''
            result = self._values.get("google_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def linkedin_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-linkedinconfiguration
            '''
            result = self._values.get("linkedin_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def microsoft_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-microsoftconfiguration
            '''
            result = self._values.get("microsoft_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def okta_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OktaOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-oktaconfiguration
            '''
            result = self._values.get("okta_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OktaOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def salesforce_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-salesforceconfiguration
            '''
            result = self._values.get("salesforce_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty"]], result)

        @builtins.property
        def slack_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SlackOAuthConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-slackconfiguration
            '''
            result = self._values.get("slack_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SlackOAuthConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OAuthVendorConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "okta_domain": "oktaDomain",
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class OktaOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            okta_domain: builtins.str,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param okta_domain: 
            :param client_authentication_configuration: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                okta_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                    okta_domain="oktaDomain",
                
                    # the properties below are optional
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1dc59aca5e68836ffb86be924ae2057fe74a780141aebdca7c370f07c82652ae)
                check_type(argname="argument okta_domain", value=okta_domain, expected_type=type_hints["okta_domain"])
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "okta_domain": okta_domain,
            }
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def okta_domain(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-oktadomain
            '''
            result = self._values.get("okta_domain")
            assert result is not None, "Required property 'okta_domain' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationinput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OktaOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class OktaOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                okta_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6840f7dc02de5b6459d0a32c4fecdd4f86c5d444a4d3ef2668a71434787ce6a0)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-oktaoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OktaOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "subject_token_source": "subjectTokenSource",
            "token_exchange_actor_configuration": "tokenExchangeActorConfiguration",
            "token_exchange_requester_configuration": "tokenExchangeRequesterConfiguration",
        },
    )
    class OnBehalfOfTokenExchangeConfigurationInputProperty:
        def __init__(
            self,
            *,
            subject_token_source: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SubjectTokenSourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
            token_exchange_actor_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            token_exchange_requester_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param subject_token_source: 
            :param token_exchange_actor_configuration: 
            :param token_exchange_requester_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                on_behalf_of_token_exchange_configuration_input_property = credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                        credential_provider="credentialProvider",
                        credential_provider_self=credential_provider_self,
                        iam_identity_center=iam_identity_center
                    ),
                
                    # the properties below are optional
                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                        actor_token_content="actorTokenContent",
                
                        # the properties below are optional
                        actor_token_scopes=["actorTokenScopes"]
                    ),
                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                        no_client=no_client,
                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                            client_id="clientId",
                
                            # the properties below are optional
                            client_authentication_method="clientAuthenticationMethod",
                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                client_secret="clientSecret",
                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                    json_key="jsonKey",
                                    secret_id="secretId"
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__d03a0d25add235b14dc1e3b99657a002b477f9058a27adeff0cd87c2a0ab5f93)
                check_type(argname="argument subject_token_source", value=subject_token_source, expected_type=type_hints["subject_token_source"])
                check_type(argname="argument token_exchange_actor_configuration", value=token_exchange_actor_configuration, expected_type=type_hints["token_exchange_actor_configuration"])
                check_type(argname="argument token_exchange_requester_configuration", value=token_exchange_requester_configuration, expected_type=type_hints["token_exchange_requester_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "subject_token_source": subject_token_source,
            }
            if token_exchange_actor_configuration is not None:
                self._values["token_exchange_actor_configuration"] = token_exchange_actor_configuration
            if token_exchange_requester_configuration is not None:
                self._values["token_exchange_requester_configuration"] = token_exchange_requester_configuration

        @builtins.property
        def subject_token_source(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SubjectTokenSourceConfigurationProperty"]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput-subjecttokensource
            '''
            result = self._values.get("subject_token_source")
            assert result is not None, "Required property 'subject_token_source' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SubjectTokenSourceConfigurationProperty"], result)

        @builtins.property
        def token_exchange_actor_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput-tokenexchangeactorconfiguration
            '''
            result = self._values.get("token_exchange_actor_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty"]], result)

        @builtins.property
        def token_exchange_requester_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationinput-tokenexchangerequesterconfiguration
            '''
            result = self._values.get("token_exchange_requester_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OnBehalfOfTokenExchangeConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "subject_token_source": "subjectTokenSource",
            "token_exchange_actor_configuration": "tokenExchangeActorConfiguration",
            "token_exchange_requester_configuration": "tokenExchangeRequesterConfiguration",
        },
    )
    class OnBehalfOfTokenExchangeConfigurationOutputProperty:
        def __init__(
            self,
            *,
            subject_token_source: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.SubjectTokenSourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
            token_exchange_actor_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            token_exchange_requester_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param subject_token_source: 
            :param token_exchange_actor_configuration: 
            :param token_exchange_requester_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                on_behalf_of_token_exchange_configuration_output_property = credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                        credential_provider="credentialProvider",
                        credential_provider_self=credential_provider_self,
                        iam_identity_center=iam_identity_center
                    ),
                
                    # the properties below are optional
                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                        actor_token_content="actorTokenContent",
                
                        # the properties below are optional
                        actor_token_scopes=["actorTokenScopes"]
                    ),
                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                        no_client=no_client,
                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                            client_authentication_method="clientAuthenticationMethod",
                            client_id="clientId",
                            client_secret_arn="clientSecretArn",
                            client_secret_json_key="clientSecretJsonKey",
                            client_secret_source="clientSecretSource"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a62077ce84a384475f7b7d4198184a7f24bd76bcfd17b8bcda3cffadc243e6a6)
                check_type(argname="argument subject_token_source", value=subject_token_source, expected_type=type_hints["subject_token_source"])
                check_type(argname="argument token_exchange_actor_configuration", value=token_exchange_actor_configuration, expected_type=type_hints["token_exchange_actor_configuration"])
                check_type(argname="argument token_exchange_requester_configuration", value=token_exchange_requester_configuration, expected_type=type_hints["token_exchange_requester_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "subject_token_source": subject_token_source,
            }
            if token_exchange_actor_configuration is not None:
                self._values["token_exchange_actor_configuration"] = token_exchange_actor_configuration
            if token_exchange_requester_configuration is not None:
                self._values["token_exchange_requester_configuration"] = token_exchange_requester_configuration

        @builtins.property
        def subject_token_source(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SubjectTokenSourceConfigurationProperty"]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-subjecttokensource
            '''
            result = self._values.get("subject_token_source")
            assert result is not None, "Required property 'subject_token_source' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.SubjectTokenSourceConfigurationProperty"], result)

        @builtins.property
        def token_exchange_actor_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangeactorconfiguration
            '''
            result = self._values.get("token_exchange_actor_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty"]], result)

        @builtins.property
        def token_exchange_requester_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput.html#cfn-credentialbroker-credentialprovider-onbehalfoftokenexchangeconfigurationoutput-tokenexchangerequesterconfiguration
            '''
            result = self._values.get("token_exchange_requester_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "OnBehalfOfTokenExchangeConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "customer_managed": "customerManaged",
            "inherit_from_pool": "inheritFromPool",
        },
    )
    class ProviderEncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            customer_managed: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CustomerManagedEncryptionProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            inherit_from_pool: typing.Any = None,
        ) -> None:
            '''
            :param customer_managed: 
            :param inherit_from_pool: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-providerencryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # inherit_from_pool: Any
                
                provider_encryption_configuration_property = credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty(
                    customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                        kms_key_identifier="kmsKeyIdentifier"
                    ),
                    inherit_from_pool=inherit_from_pool
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2bc4af39bf82b6ecfda505e84ea43029c5d0b973d3f234465601270d04794d83)
                check_type(argname="argument customer_managed", value=customer_managed, expected_type=type_hints["customer_managed"])
                check_type(argname="argument inherit_from_pool", value=inherit_from_pool, expected_type=type_hints["inherit_from_pool"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if customer_managed is not None:
                self._values["customer_managed"] = customer_managed
            if inherit_from_pool is not None:
                self._values["inherit_from_pool"] = inherit_from_pool

        @builtins.property
        def customer_managed(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomerManagedEncryptionProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-providerencryptionconfiguration.html#cfn-credentialbroker-credentialprovider-providerencryptionconfiguration-customermanaged
            '''
            result = self._values.get("customer_managed")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CustomerManagedEncryptionProperty"]], result)

        @builtins.property
        def inherit_from_pool(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-providerencryptionconfiguration.html#cfn-credentialbroker-credentialprovider-providerencryptionconfiguration-inheritfrompool
            '''
            result = self._values.get("inherit_from_pool")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ProviderEncryptionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "instance_url": "instanceUrl",
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class SalesforceOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            instance_url: builtins.str,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param instance_url: 
            :param client_authentication_configuration: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                salesforce_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                    instance_url="instanceUrl",
                
                    # the properties below are optional
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                client_id="clientId",
                
                                # the properties below are optional
                                client_authentication_method="clientAuthenticationMethod",
                                client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                    client_secret="clientSecret",
                                    client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                        json_key="jsonKey",
                                        secret_id="secretId"
                                    )
                                )
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__606d2ea205498da739fc174c42d73e176a2157d338e4cc549bab9fac3c8efcf2)
                check_type(argname="argument instance_url", value=instance_url, expected_type=type_hints["instance_url"])
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "instance_url": instance_url,
            }
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def instance_url(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationinput-instanceurl
            '''
            result = self._values.get("instance_url")
            assert result is not None, "Required property 'instance_url' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationinput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SalesforceOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
            "on_behalf_of_token_exchange_configuration": "onBehalfOfTokenExchangeConfiguration",
        },
    )
    class SalesforceOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 
            :param on_behalf_of_token_exchange_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                # no_client: Any
                
                salesforce_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    ),
                    on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty(
                        subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                            credential_provider="credentialProvider",
                            credential_provider_self=credential_provider_self,
                            iam_identity_center=iam_identity_center
                        ),
                
                        # the properties below are optional
                        token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                            actor_token_content="actorTokenContent",
                
                            # the properties below are optional
                            actor_token_scopes=["actorTokenScopes"]
                        ),
                        token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                            no_client=no_client,
                            requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                                client_authentication_method="clientAuthenticationMethod",
                                client_id="clientId",
                                client_secret_arn="clientSecretArn",
                                client_secret_json_key="clientSecretJsonKey",
                                client_secret_source="clientSecretSource"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9cb51774f81d186d99312381ca999cf6c687c817429d19a908fb32474524026f)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
                check_type(argname="argument on_behalf_of_token_exchange_configuration", value=on_behalf_of_token_exchange_configuration, expected_type=type_hints["on_behalf_of_token_exchange_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery
            if on_behalf_of_token_exchange_configuration is not None:
                self._values["on_behalf_of_token_exchange_configuration"] = on_behalf_of_token_exchange_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        @builtins.property
        def on_behalf_of_token_exchange_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput-onbehalfoftokenexchangeconfiguration
            '''
            result = self._values.get("on_behalf_of_token_exchange_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SalesforceOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SecretReferenceProperty",
        jsii_struct_bases=[],
        name_mapping={"json_key": "jsonKey", "secret_id": "secretId"},
    )
    class SecretReferenceProperty:
        def __init__(self, *, json_key: builtins.str, secret_id: builtins.str) -> None:
            '''
            :param json_key: 
            :param secret_id: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-secretreference.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                secret_reference_property = credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                    json_key="jsonKey",
                    secret_id="secretId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__09a3c3f3bcce09b82bf5e2a73ea8623fc5ef850fb68d6f1aaf4ad15f3e069c3d)
                check_type(argname="argument json_key", value=json_key, expected_type=type_hints["json_key"])
                check_type(argname="argument secret_id", value=secret_id, expected_type=type_hints["secret_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "json_key": json_key,
                "secret_id": secret_id,
            }

        @builtins.property
        def json_key(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-secretreference.html#cfn-credentialbroker-credentialprovider-secretreference-jsonkey
            '''
            result = self._values.get("json_key")
            assert result is not None, "Required property 'json_key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def secret_id(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-secretreference.html#cfn-credentialbroker-credentialprovider-secretreference-secretid
            '''
            result = self._values.get("secret_id")
            assert result is not None, "Required property 'secret_id' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SecretReferenceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
        },
    )
    class SlackOAuthConfigurationInputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                slack_o_auth_configuration_input_property = credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__61a137cc4b57822a19e234d2748df026226b1cd65e2ca74c2c3cfaa7ad3feddb)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationinput.html#cfn-credentialbroker-credentialprovider-slackoauthconfigurationinput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SlackOAuthConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "client_authentication_configuration": "clientAuthenticationConfiguration",
            "oauth_discovery": "oauthDiscovery",
        },
    )
    class SlackOAuthConfigurationOutputProperty:
        def __init__(
            self,
            *,
            client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            oauth_discovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.OAuthDiscoveryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param client_authentication_configuration: 
            :param oauth_discovery: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                slack_o_auth_configuration_output_property = credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationOutputProperty(
                    client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    ),
                    oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                        authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                            issuer="issuer",
                            token_endpoint="tokenEndpoint",
                
                            # the properties below are optional
                            authorization_endpoint="authorizationEndpoint"
                        ),
                        discovery_url="discoveryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6a6b2933bfbf409bb318f09d0b27b5d81902b3ce7590472c830c84da28e9b7c5)
                check_type(argname="argument client_authentication_configuration", value=client_authentication_configuration, expected_type=type_hints["client_authentication_configuration"])
                check_type(argname="argument oauth_discovery", value=oauth_discovery, expected_type=type_hints["oauth_discovery"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if client_authentication_configuration is not None:
                self._values["client_authentication_configuration"] = client_authentication_configuration
            if oauth_discovery is not None:
                self._values["oauth_discovery"] = oauth_discovery

        @builtins.property
        def client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-slackoauthconfigurationoutput-clientauthenticationconfiguration
            '''
            result = self._values.get("client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        @builtins.property
        def oauth_discovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationoutput.html#cfn-credentialbroker-credentialprovider-slackoauthconfigurationoutput-oauthdiscovery
            '''
            result = self._values.get("oauth_discovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.OAuthDiscoveryProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SlackOAuthConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "credential_provider": "credentialProvider",
            "credential_provider_self": "credentialProviderSelf",
            "iam_identity_center": "iamIdentityCenter",
        },
    )
    class SubjectTokenSourceConfigurationProperty:
        def __init__(
            self,
            *,
            credential_provider: typing.Optional[builtins.str] = None,
            credential_provider_self: typing.Any = None,
            iam_identity_center: typing.Any = None,
        ) -> None:
            '''
            :param credential_provider: Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier.
            :param credential_provider_self: 
            :param iam_identity_center: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-subjecttokensourceconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # credential_provider_self: Any
                # iam_identity_center: Any
                
                subject_token_source_configuration_property = credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                    credential_provider="credentialProvider",
                    credential_provider_self=credential_provider_self,
                    iam_identity_center=iam_identity_center
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6e0f5da6ce3063263f3d87ded56bc1b63a3a2060e7db34ec18f79fe17443a53c)
                check_type(argname="argument credential_provider", value=credential_provider, expected_type=type_hints["credential_provider"])
                check_type(argname="argument credential_provider_self", value=credential_provider_self, expected_type=type_hints["credential_provider_self"])
                check_type(argname="argument iam_identity_center", value=iam_identity_center, expected_type=type_hints["iam_identity_center"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if credential_provider is not None:
                self._values["credential_provider"] = credential_provider
            if credential_provider_self is not None:
                self._values["credential_provider_self"] = credential_provider_self
            if iam_identity_center is not None:
                self._values["iam_identity_center"] = iam_identity_center

        @builtins.property
        def credential_provider(self) -> typing.Optional[builtins.str]:
            '''Amazon Resource Name of a credential provider.

            Service-generated and stable for the life of
            the provider. The ARN embeds the parent pool, so it identifies the provider on its own without
            a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a
            credential provider identifier.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-subjecttokensourceconfiguration.html#cfn-credentialbroker-credentialprovider-subjecttokensourceconfiguration-credentialprovider
            '''
            result = self._values.get("credential_provider")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def credential_provider_self(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-subjecttokensourceconfiguration.html#cfn-credentialbroker-credentialprovider-subjecttokensourceconfiguration-credentialproviderself
            '''
            result = self._values.get("credential_provider_self")
            return typing.cast(typing.Any, result)

        @builtins.property
        def iam_identity_center(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-subjecttokensourceconfiguration.html#cfn-credentialbroker-credentialprovider-subjecttokensourceconfiguration-iamidentitycenter
            '''
            result = self._values.get("iam_identity_center")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SubjectTokenSourceConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "actor_token_content": "actorTokenContent",
            "actor_token_scopes": "actorTokenScopes",
        },
    )
    class TokenExchangeActorConfigurationInputProperty:
        def __init__(
            self,
            *,
            actor_token_content: builtins.str,
            actor_token_scopes: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''
            :param actor_token_content: 
            :param actor_token_scopes: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                token_exchange_actor_configuration_input_property = credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                    actor_token_content="actorTokenContent",
                
                    # the properties below are optional
                    actor_token_scopes=["actorTokenScopes"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f4a394c4875a61e91af68b4d0f29466d483200906b95a6b9a2cd7868a18980c3)
                check_type(argname="argument actor_token_content", value=actor_token_content, expected_type=type_hints["actor_token_content"])
                check_type(argname="argument actor_token_scopes", value=actor_token_scopes, expected_type=type_hints["actor_token_scopes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "actor_token_content": actor_token_content,
            }
            if actor_token_scopes is not None:
                self._values["actor_token_scopes"] = actor_token_scopes

        @builtins.property
        def actor_token_content(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationinput.html#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationinput-actortokencontent
            '''
            result = self._values.get("actor_token_content")
            assert result is not None, "Required property 'actor_token_content' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def actor_token_scopes(self) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationinput.html#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationinput-actortokenscopes
            '''
            result = self._values.get("actor_token_scopes")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TokenExchangeActorConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "actor_token_content": "actorTokenContent",
            "actor_token_scopes": "actorTokenScopes",
        },
    )
    class TokenExchangeActorConfigurationOutputProperty:
        def __init__(
            self,
            *,
            actor_token_content: builtins.str,
            actor_token_scopes: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''
            :param actor_token_content: 
            :param actor_token_scopes: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                token_exchange_actor_configuration_output_property = credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty(
                    actor_token_content="actorTokenContent",
                
                    # the properties below are optional
                    actor_token_scopes=["actorTokenScopes"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7fe4f684b3fcf2d897dd748f80736f3cee8cc98ef342f68bfc96c45c6e9b1ea8)
                check_type(argname="argument actor_token_content", value=actor_token_content, expected_type=type_hints["actor_token_content"])
                check_type(argname="argument actor_token_scopes", value=actor_token_scopes, expected_type=type_hints["actor_token_scopes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "actor_token_content": actor_token_content,
            }
            if actor_token_scopes is not None:
                self._values["actor_token_scopes"] = actor_token_scopes

        @builtins.property
        def actor_token_content(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokencontent
            '''
            result = self._values.get("actor_token_content")
            assert result is not None, "Required property 'actor_token_content' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def actor_token_scopes(self) -> typing.Optional[typing.List[builtins.str]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput.html#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokenscopes
            '''
            result = self._values.get("actor_token_scopes")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TokenExchangeActorConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "no_client": "noClient",
            "requester_client_authentication_configuration": "requesterClientAuthenticationConfiguration",
        },
    )
    class TokenExchangeRequesterConfigurationInputProperty:
        def __init__(
            self,
            *,
            no_client: typing.Any = None,
            requester_client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param no_client: 
            :param requester_client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # no_client: Any
                
                token_exchange_requester_configuration_input_property = credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                    no_client=no_client,
                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                        client_id="clientId",
                
                        # the properties below are optional
                        client_authentication_method="clientAuthenticationMethod",
                        client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                            client_secret="clientSecret",
                            client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6bd6d8d5325c8349a53abf1b1552cfa8dd9fb0b2c1bc953fa484fe1c59ca5ffc)
                check_type(argname="argument no_client", value=no_client, expected_type=type_hints["no_client"])
                check_type(argname="argument requester_client_authentication_configuration", value=requester_client_authentication_configuration, expected_type=type_hints["requester_client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if no_client is not None:
                self._values["no_client"] = no_client
            if requester_client_authentication_configuration is not None:
                self._values["requester_client_authentication_configuration"] = requester_client_authentication_configuration

        @builtins.property
        def no_client(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput.html#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-noclient
            '''
            result = self._values.get("no_client")
            return typing.cast(typing.Any, result)

        @builtins.property
        def requester_client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput.html#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationinput-requesterclientauthenticationconfiguration
            '''
            result = self._values.get("requester_client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TokenExchangeRequesterConfigurationInputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty",
        jsii_struct_bases=[],
        name_mapping={
            "no_client": "noClient",
            "requester_client_authentication_configuration": "requesterClientAuthenticationConfiguration",
        },
    )
    class TokenExchangeRequesterConfigurationOutputProperty:
        def __init__(
            self,
            *,
            no_client: typing.Any = None,
            requester_client_authentication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''
            :param no_client: 
            :param requester_client_authentication_configuration: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # no_client: Any
                
                token_exchange_requester_configuration_output_property = credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty(
                    no_client=no_client,
                    requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty(
                        client_authentication_method="clientAuthenticationMethod",
                        client_id="clientId",
                        client_secret_arn="clientSecretArn",
                        client_secret_json_key="clientSecretJsonKey",
                        client_secret_source="clientSecretSource"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9ad02571030c86fe857caa8b4f172c2f3351082389c29443f99b31928a82a987)
                check_type(argname="argument no_client", value=no_client, expected_type=type_hints["no_client"])
                check_type(argname="argument requester_client_authentication_configuration", value=requester_client_authentication_configuration, expected_type=type_hints["requester_client_authentication_configuration"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if no_client is not None:
                self._values["no_client"] = no_client
            if requester_client_authentication_configuration is not None:
                self._values["requester_client_authentication_configuration"] = requester_client_authentication_configuration

        @builtins.property
        def no_client(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput.html#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-noclient
            '''
            result = self._values.get("no_client")
            return typing.cast(typing.Any, result)

        @builtins.property
        def requester_client_authentication_configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput.html#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-requesterclientauthenticationconfiguration
            '''
            result = self._values.get("requester_client_authentication_configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TokenExchangeRequesterConfigurationOutputProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_credentialbroker_fe42a3dd.ICredentialProviderPoolRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCredentialProviderPool(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderPool",
):
    '''Resource Type definition for AWS::CredentialBroker::CredentialProviderPool.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html
    :cloudformationResource: AWS::CredentialBroker::CredentialProviderPool
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_credentialbroker as credentialbroker
        
        # service_managed: Any
        
        cfn_credential_provider_pool = credentialbroker.CfnCredentialProviderPool(self, "MyCfnCredentialProviderPool",
            name="name",
        
            # the properties below are optional
            encryption_configuration=credentialbroker.CfnCredentialProviderPool.EncryptionConfigurationProperty(
                customer_managed=credentialbroker.CfnCredentialProviderPool.CustomerManagedEncryptionProperty(
                    kms_key_identifier="kmsKeyIdentifier"
                ),
                service_managed=service_managed
            ),
            identity_center_configuration=credentialbroker.CfnCredentialProviderPool.IdentityCenterConfigurationProperty(
                idc_instance_arn="idcInstanceArn"
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProviderPool.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        identity_center_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProviderPool.IdentityCenterConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::CredentialBroker::CredentialProviderPool``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param name: The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse.
        :param encryption_configuration: 
        :param identity_center_configuration: 
        :param tags: An array of key-value pairs to apply to this resource. You can specify up to 50 tags.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fb8755abc90192d8f2189baf37de7b6a0f252992f58b1e6d8ac6d1b81ff8352b)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCredentialProviderPoolProps(
            name=name,
            encryption_configuration=encryption_configuration,
            identity_center_configuration=identity_center_configuration,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCredentialProviderPool")
    @builtins.classmethod
    def arn_for_credential_provider_pool(
        cls,
        resource: "_aws_credentialbroker_fe42a3dd.ICredentialProviderPoolRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8161243b2fc333e023f327beb812c24c19baa5a4869be27a7bf7f71dbc00e859)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCredentialProviderPool", [resource]))

    @jsii.member(jsii_name="isCfnCredentialProviderPool")
    @builtins.classmethod
    def is_cfn_credential_provider_pool(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCredentialProviderPool.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0badd5059e09997856de90007aab7eff0ec531c729443fba3b1683f0f5a11086)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCredentialProviderPool", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__45ad04b498dd94ad4b631c0e83922aa6205b167e8988a5b96beb1e45703e5a34)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d41a6d142572a98ad52c1661f4e0bf5fce59464a0487a99f0b0d78bf6ff96cd2)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''
        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrCredentialProviderPoolArn")
    def attr_credential_provider_pool_arn(self) -> builtins.str:
        '''Amazon Resource Name of a credential provider pool.

        Service-generated and stable for the life
        of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.

        :cloudformationAttribute: CredentialProviderPoolArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCredentialProviderPoolArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCredentialProviderPoolIdentifier")
    def attr_credential_provider_pool_identifier(self) -> builtins.str:
        '''Service-generated identifier of a credential provider pool.

        Opaque and stable for the life of
        the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.

        :cloudformationAttribute: CredentialProviderPoolIdentifier
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCredentialProviderPoolIdentifier"))

    @builtins.property
    @jsii.member(jsii_name="attrIdentityCenterApplicationArn")
    def attr_identity_center_application_arn(self) -> builtins.str:
        '''
        :cloudformationAttribute: IdentityCenterApplicationArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIdentityCenterApplicationArn"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''Lifecycle status of a resource.

        Create, update, and delete are asynchronous: the operation
        returns immediately with a transitional status, and the resource reaches ``READY`` or ``FAILED``
        on its own. Poll with the matching ``Get`` operation to observe the transition. New values may
        be added over time, so treat an unrecognized value as "still settling" rather than an error.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''
        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="credentialProviderPoolRef")
    def credential_provider_pool_ref(
        self,
    ) -> "_aws_credentialbroker_fe42a3dd.CredentialProviderPoolReference":
        '''A reference to a CredentialProviderPool resource.'''
        return typing.cast("_aws_credentialbroker_fe42a3dd.CredentialProviderPoolReference", jsii.get(self, "credentialProviderPoolRef"))

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> builtins.str:
        '''The name of a credential provider pool.'''
        return typing.cast(builtins.str, jsii.get(self, "name"))

    @name.setter
    def name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__db06648c0187d0b14124b33a854160f3bf95cde030f31afdd0c57ea542cbbb3e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="encryptionConfiguration")
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.EncryptionConfigurationProperty"]]:
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.EncryptionConfigurationProperty"]], jsii.get(self, "encryptionConfiguration"))

    @encryption_configuration.setter
    def encryption_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.EncryptionConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4d041a4c05ce7559da28b1bf5c37c28066e5d15da3c3baf7494c16023bd2a932)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "encryptionConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="identityCenterConfiguration")
    def identity_center_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.IdentityCenterConfigurationProperty"]]:
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.IdentityCenterConfigurationProperty"]], jsii.get(self, "identityCenterConfiguration"))

    @identity_center_configuration.setter
    def identity_center_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.IdentityCenterConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__835e027a3b51169d10d0e62653f842f6b28a730862b6bc16b097b2e6add3184d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "identityCenterConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aa9913885fd750e854b506a3d3ea3144ed758531b7997be916d0e6ecfe036895)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderPool.CustomerManagedEncryptionProperty",
        jsii_struct_bases=[],
        name_mapping={"kms_key_identifier": "kmsKeyIdentifier"},
    )
    class CustomerManagedEncryptionProperty:
        def __init__(self, *, kms_key_identifier: builtins.str) -> None:
            '''
            :param kms_key_identifier: The ARN of the customer managed AWS KMS key. A key ID, alias name or alias ARN is not accepted.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-customermanagedencryption.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                customer_managed_encryption_property = credentialbroker.CfnCredentialProviderPool.CustomerManagedEncryptionProperty(
                    kms_key_identifier="kmsKeyIdentifier"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__68aef492f4d11352cae0119a54ef890c3ebfcc0b7aeaff6125d8ff8c6a53a92c)
                check_type(argname="argument kms_key_identifier", value=kms_key_identifier, expected_type=type_hints["kms_key_identifier"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "kms_key_identifier": kms_key_identifier,
            }

        @builtins.property
        def kms_key_identifier(self) -> builtins.str:
            '''The ARN of the customer managed AWS KMS key.

            A key ID, alias name or alias ARN is not accepted.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-customermanagedencryption.html#cfn-credentialbroker-credentialproviderpool-customermanagedencryption-kmskeyidentifier
            '''
            result = self._values.get("kms_key_identifier")
            assert result is not None, "Required property 'kms_key_identifier' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomerManagedEncryptionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderPool.EncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "customer_managed": "customerManaged",
            "service_managed": "serviceManaged",
        },
    )
    class EncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            customer_managed: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProviderPool.CustomerManagedEncryptionProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            service_managed: typing.Any = None,
        ) -> None:
            '''
            :param customer_managed: 
            :param service_managed: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                # service_managed: Any
                
                encryption_configuration_property = credentialbroker.CfnCredentialProviderPool.EncryptionConfigurationProperty(
                    customer_managed=credentialbroker.CfnCredentialProviderPool.CustomerManagedEncryptionProperty(
                        kms_key_identifier="kmsKeyIdentifier"
                    ),
                    service_managed=service_managed
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3a1bf37b30baaa1aa74cca02c80c46898d88a7892e4fec7d76208fbc262760f6)
                check_type(argname="argument customer_managed", value=customer_managed, expected_type=type_hints["customer_managed"])
                check_type(argname="argument service_managed", value=service_managed, expected_type=type_hints["service_managed"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if customer_managed is not None:
                self._values["customer_managed"] = customer_managed
            if service_managed is not None:
                self._values["service_managed"] = service_managed

        @builtins.property
        def customer_managed(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.CustomerManagedEncryptionProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration.html#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-customermanaged
            '''
            result = self._values.get("customer_managed")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.CustomerManagedEncryptionProperty"]], result)

        @builtins.property
        def service_managed(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-encryptionconfiguration.html#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration-servicemanaged
            '''
            result = self._values.get("service_managed")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderPool.IdentityCenterConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"idc_instance_arn": "idcInstanceArn"},
    )
    class IdentityCenterConfigurationProperty:
        def __init__(self, *, idc_instance_arn: builtins.str) -> None:
            '''
            :param idc_instance_arn: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_credentialbroker as credentialbroker
                
                identity_center_configuration_property = credentialbroker.CfnCredentialProviderPool.IdentityCenterConfigurationProperty(
                    idc_instance_arn="idcInstanceArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__945c249e9e713d1f07e24b364dc23deaeb604a77b9a817684030d296dd5cd98d)
                check_type(argname="argument idc_instance_arn", value=idc_instance_arn, expected_type=type_hints["idc_instance_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "idc_instance_arn": idc_instance_arn,
            }

        @builtins.property
        def idc_instance_arn(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-credentialbroker-credentialproviderpool-identitycenterconfiguration.html#cfn-credentialbroker-credentialproviderpool-identitycenterconfiguration-idcinstancearn
            '''
            result = self._values.get("idc_instance_arn")
            assert result is not None, "Required property 'idc_instance_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IdentityCenterConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderPoolProps",
    jsii_struct_bases=[],
    name_mapping={
        "name": "name",
        "encryption_configuration": "encryptionConfiguration",
        "identity_center_configuration": "identityCenterConfiguration",
        "tags": "tags",
    },
)
class CfnCredentialProviderPoolProps:
    def __init__(
        self,
        *,
        name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProviderPool.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        identity_center_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProviderPool.IdentityCenterConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnCredentialProviderPool``.

        :param name: The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse.
        :param encryption_configuration: 
        :param identity_center_configuration: 
        :param tags: An array of key-value pairs to apply to this resource. You can specify up to 50 tags.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_credentialbroker as credentialbroker
            
            # service_managed: Any
            
            cfn_credential_provider_pool_props = credentialbroker.CfnCredentialProviderPoolProps(
                name="name",
            
                # the properties below are optional
                encryption_configuration=credentialbroker.CfnCredentialProviderPool.EncryptionConfigurationProperty(
                    customer_managed=credentialbroker.CfnCredentialProviderPool.CustomerManagedEncryptionProperty(
                        kms_key_identifier="kmsKeyIdentifier"
                    ),
                    service_managed=service_managed
                ),
                identity_center_configuration=credentialbroker.CfnCredentialProviderPool.IdentityCenterConfigurationProperty(
                    idc_instance_arn="idcInstanceArn"
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__13fa7035a00a0bed8ea1ef3d16f9f10d9eb61882684948d195660d6123944aad)
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument encryption_configuration", value=encryption_configuration, expected_type=type_hints["encryption_configuration"])
            check_type(argname="argument identity_center_configuration", value=identity_center_configuration, expected_type=type_hints["identity_center_configuration"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "name": name,
        }
        if encryption_configuration is not None:
            self._values["encryption_configuration"] = encryption_configuration
        if identity_center_configuration is not None:
            self._values["identity_center_configuration"] = identity_center_configuration
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def name(self) -> builtins.str:
        '''The name of a credential provider pool.

        Must be unique among the pools that currently exist in
        your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted
        pool's name becomes available for reuse.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html#cfn-credentialbroker-credentialproviderpool-name
        '''
        result = self._values.get("name")
        assert result is not None, "Required property 'name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.EncryptionConfigurationProperty"]]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html#cfn-credentialbroker-credentialproviderpool-encryptionconfiguration
        '''
        result = self._values.get("encryption_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.EncryptionConfigurationProperty"]], result)

    @builtins.property
    def identity_center_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.IdentityCenterConfigurationProperty"]]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html#cfn-credentialbroker-credentialproviderpool-identitycenterconfiguration
        '''
        result = self._values.get("identity_center_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProviderPool.IdentityCenterConfigurationProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.

        You can specify up to 50 tags.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialproviderpool.html#cfn-credentialbroker-credentialproviderpool-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCredentialProviderPoolProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_credentialbroker.CfnCredentialProviderProps",
    jsii_struct_bases=[],
    name_mapping={
        "credential_provider_pool_identifier": "credentialProviderPoolIdentifier",
        "name": "name",
        "provider_configuration_input": "providerConfigurationInput",
        "tags": "tags",
    },
)
class CfnCredentialProviderProps:
    def __init__(
        self,
        *,
        credential_provider_pool_identifier: builtins.str,
        name: builtins.str,
        provider_configuration_input: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCredentialProvider.CredentialProviderConfigurationInputProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnCredentialProvider``.

        :param credential_provider_pool_identifier: Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
        :param name: The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse.
        :param provider_configuration_input: 
        :param tags: An array of key-value pairs to apply to this resource. You can specify up to 50 tags.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_credentialbroker as credentialbroker
            
            # credential_provider_self: Any
            # iam_identity_center: Any
            # inherit_from_pool: Any
            # no_client: Any
            
            cfn_credential_provider_props = credentialbroker.CfnCredentialProviderProps(
                credential_provider_pool_identifier="credentialProviderPoolIdentifier",
                name="name",
                provider_configuration_input=credentialbroker.CfnCredentialProvider.CredentialProviderConfigurationInputProperty(
                    api_key_configuration=credentialbroker.CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty(
                        api_key_secret_input=credentialbroker.CfnCredentialProvider.ApiKeySecretInputProperty(
                            api_key="apiKey",
                            api_key_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                json_key="jsonKey",
                                secret_id="secretId"
                            )
                        )
                    ),
                    oauth_configuration=credentialbroker.CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty(
                        allowed_grant_types=["allowedGrantTypes"],
                        allowed_session_binding_urls=["allowedSessionBindingUrls"],
                        provider_encryption_configuration=credentialbroker.CfnCredentialProvider.ProviderEncryptionConfigurationProperty(
                            customer_managed=credentialbroker.CfnCredentialProvider.CustomerManagedEncryptionProperty(
                                kms_key_identifier="kmsKeyIdentifier"
                            ),
                            inherit_from_pool=inherit_from_pool
                        ),
                        vendor_configuration_input=credentialbroker.CfnCredentialProvider.OAuthVendorConfigurationInputProperty(
                            atlassian_configuration=credentialbroker.CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            cognito_configuration=credentialbroker.CfnCredentialProvider.CognitoOAuthConfigurationInputProperty(
                                user_pool_id="userPoolId",
            
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                cognito_region="cognitoRegion",
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
            
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
            
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
            
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            custom_configuration=credentialbroker.CfnCredentialProvider.CustomOAuthConfigurationInputProperty(
                                oauth_discovery=credentialbroker.CfnCredentialProvider.OAuthDiscoveryProperty(
                                    authorization_server_metadata=credentialbroker.CfnCredentialProvider.AuthorizationServerMetadataProperty(
                                        issuer="issuer",
                                        token_endpoint="tokenEndpoint",
            
                                        # the properties below are optional
                                        authorization_endpoint="authorizationEndpoint"
                                    ),
                                    discovery_url="discoveryUrl"
                                ),
            
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
            
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
            
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
            
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            github_configuration=credentialbroker.CfnCredentialProvider.GithubOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            google_configuration=credentialbroker.CfnCredentialProvider.GoogleOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            linkedin_configuration=credentialbroker.CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            ),
                            microsoft_configuration=credentialbroker.CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
            
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
            
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
            
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                ),
                                tenant_id="tenantId"
                            ),
                            okta_configuration=credentialbroker.CfnCredentialProvider.OktaOAuthConfigurationInputProperty(
                                okta_domain="oktaDomain",
            
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
            
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
            
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
            
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            salesforce_configuration=credentialbroker.CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty(
                                instance_url="instanceUrl",
            
                                # the properties below are optional
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                ),
                                on_behalf_of_token_exchange_configuration=credentialbroker.CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty(
                                    subject_token_source=credentialbroker.CfnCredentialProvider.SubjectTokenSourceConfigurationProperty(
                                        credential_provider="credentialProvider",
                                        credential_provider_self=credential_provider_self,
                                        iam_identity_center=iam_identity_center
                                    ),
            
                                    # the properties below are optional
                                    token_exchange_actor_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty(
                                        actor_token_content="actorTokenContent",
            
                                        # the properties below are optional
                                        actor_token_scopes=["actorTokenScopes"]
                                    ),
                                    token_exchange_requester_configuration=credentialbroker.CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty(
                                        no_client=no_client,
                                        requester_client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                            client_id="clientId",
            
                                            # the properties below are optional
                                            client_authentication_method="clientAuthenticationMethod",
                                            client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                                client_secret="clientSecret",
                                                client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                                    json_key="jsonKey",
                                                    secret_id="secretId"
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            slack_configuration=credentialbroker.CfnCredentialProvider.SlackOAuthConfigurationInputProperty(
                                client_authentication_configuration=credentialbroker.CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty(
                                    client_id="clientId",
            
                                    # the properties below are optional
                                    client_authentication_method="clientAuthenticationMethod",
                                    client_secret=credentialbroker.CfnCredentialProvider.ClientSecretInputProperty(
                                        client_secret="clientSecret",
                                        client_secret_reference=credentialbroker.CfnCredentialProvider.SecretReferenceProperty(
                                            json_key="jsonKey",
                                            secret_id="secretId"
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6ca8b7eb1863c41bf1ef6fec671a0a65867cc4c7bf7dbb627ebe0d38ea9268a1)
            check_type(argname="argument credential_provider_pool_identifier", value=credential_provider_pool_identifier, expected_type=type_hints["credential_provider_pool_identifier"])
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument provider_configuration_input", value=provider_configuration_input, expected_type=type_hints["provider_configuration_input"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier,
            "name": name,
            "provider_configuration_input": provider_configuration_input,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def credential_provider_pool_identifier(self) -> builtins.str:
        '''Service-generated identifier of a credential provider pool.

        Opaque and stable for the life of
        the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html#cfn-credentialbroker-credentialprovider-credentialproviderpoolidentifier
        '''
        result = self._values.get("credential_provider_pool_identifier")
        assert result is not None, "Required property 'credential_provider_pool_identifier' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def name(self) -> builtins.str:
        '''The name of a credential provider.

        Must be unique among the providers that currently exist in
        the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted
        provider's name becomes available for reuse.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html#cfn-credentialbroker-credentialprovider-name
        '''
        result = self._values.get("name")
        assert result is not None, "Required property 'name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def provider_configuration_input(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CredentialProviderConfigurationInputProperty"]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html#cfn-credentialbroker-credentialprovider-providerconfigurationinput
        '''
        result = self._values.get("provider_configuration_input")
        assert result is not None, "Required property 'provider_configuration_input' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCredentialProvider.CredentialProviderConfigurationInputProperty"], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.

        You can specify up to 50 tags.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-credentialbroker-credentialprovider.html#cfn-credentialbroker-credentialprovider-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCredentialProviderProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnCredentialProvider",
    "CfnCredentialProviderPool",
    "CfnCredentialProviderPoolProps",
    "CfnCredentialProviderProps",
]

publication.publish()

def _typecheckingstub__b2eb0ec881630bfa72bf3c0f1cb17a11f3853fa4492b05db9c1120adea7970aa(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    credential_provider_pool_identifier: builtins.str,
    name: builtins.str,
    provider_configuration_input: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CredentialProviderConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dc7f623ca4c18e84cd73f37916bf26665d5e7ee57e58fd711a6e31730259be2f(
    resource: _aws_credentialbroker_fe42a3dd.ICredentialProviderRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6d1fbb8e0359e3bcf40fb9898d08ccdee3a7a3de5c583ca7fea0a684e445f21e(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f7fa4b43442af6e419ebbad9b2af4ea2b5431306a5c87b70f9a44df9e29598d3(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bbbfdc17035c4c268b4f5840d7060c3ce68c9983a3f2a133489d049f90f8f986(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__55324c4505a1fb519f1bb148363743f1d89edacf932fb7a6af2208f2dc447697(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d43eaac0ac20b22abd16b903fd4789b0021aafebbc7ca6cea2b251dfb433d13(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9d864a28d506dd828acbd9d3b5a107555ff6372163de006029d6fef0320961df(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCredentialProvider.CredentialProviderConfigurationInputProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__361ed82a5e6ddcb7277fa7d32df0857ed738db52b292d610bc47ba1f471e153d(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dc96ea42fac0213fa3b8410f0e4447171ebb218ff0cf4f1bc058d6576c228157(
    *,
    api_key_secret_input: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ApiKeySecretInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dbcea910bc8032962b422f2c20cadac8617d00984afa551fc5e2ecf80624875f(
    *,
    api_key_secret_output: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ApiKeySecretOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fa72961d58335c4c59577aa7b789e7e0ad3f2093a8b6d61d12201c40e0de07d5(
    *,
    api_key: typing.Optional[builtins.str] = None,
    api_key_secret_reference: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SecretReferenceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__330db8859d06b1b455b3320913b0d8ff4e3de8c1f72b96f590274c4d3ed2d0a8(
    *,
    api_key_secret_arn: builtins.str,
    api_key_secret_source: builtins.str,
    api_key_secret_json_key: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0c8e0810dc2ba8b1754f5444346d6349ba3a63a544de3314965844028623912c(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__faed249d723bd731d99343a951cb62b079a44b153992f72d9b31cfce3ee0576d(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3ee2e8949d3648ae8663ccc21005ec8b73e3c00d3a1dbf430aaf31b8fbe874f4(
    *,
    issuer: builtins.str,
    token_endpoint: builtins.str,
    authorization_endpoint: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c896c17b51c333099975f419c8c4892990a0c5c7ab43e4c62c29e7b172126bfa(
    *,
    client_id: builtins.str,
    client_authentication_method: typing.Optional[builtins.str] = None,
    client_secret: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientSecretInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__20b42b4a282701f02c09eb9a910d8c4d18400a8c2e6124cf50fec741a0e475d7(
    *,
    client_authentication_method: typing.Optional[builtins.str] = None,
    client_id: typing.Optional[builtins.str] = None,
    client_secret_arn: typing.Optional[builtins.str] = None,
    client_secret_json_key: typing.Optional[builtins.str] = None,
    client_secret_source: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__200c481933fa532f4594a2264bed465f405a334cbf8ac13c144a38456416855d(
    *,
    client_secret: typing.Optional[builtins.str] = None,
    client_secret_reference: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SecretReferenceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6d416a7e0785b3394966d89b77586ca3a8806244b701fa7e65f5fce0542f275e(
    *,
    user_pool_id: builtins.str,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    cognito_region: typing.Optional[builtins.str] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3ece57ce2c0a2f4e67670993a086c2e378f23a508b5e69fc91d9ecb3a1345140(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5bb38095d7b0126132ee81bb05dbac921ec2b480fcf9f824e8536fb859dba8e1(
    *,
    api_key_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ApiKeyCredentialProviderConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthCredentialProviderConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fb2bc70741b3a47cc1162c715c9bbeb1ceea3ac927515b75f9230daf0e635738(
    *,
    api_key_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ApiKeyCredentialProviderConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthCredentialProviderConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9d66c4e14cec9a1cd20ab918a40916d9862b75860f4896617d6f1030791ba252(
    *,
    oauth_discovery: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]],
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c863be844d31202c72ef2d55cb0f6bb35cacf6c608265a64652ac8dec241e088(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__298d49c9a6ae2dd3a4d6621627e1729d2b364fc05beb143a28e541b7324f0430(
    *,
    kms_key_identifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fd8b11153844a0d92d650f600b75f707cad26f27e182618b235690693d807c87(
    *,
    customer_managed: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CustomerManagedEncryptionProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    service_managed: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bdcee728a084d50c5a5cbfbb1f13fa5ec4cc16c552048572fa69b5df616fe759(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__77276de601609124eb153a3a958385e8f69c50d83cfa50291ea2f44f4faafd9c(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__57129f36da657742a58bd8cb8123034cc8c6904e446b46e4fac51237fba11282(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__38397e4dfb5ff779fef0ba445d9ef24bec27bdf09e2db989ca2d41b8fdb065a1(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e1ffb7ac2fc454bb0f50303c2f184483da03091f10ed4ed193a500da023ed30a(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__74c6891f9d4f63c4562dc810f2218090ae6b0f78330a9ab961da8fdf2f1748a1(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ea83e9582d08dc034c0733bb8cab36a2cf2586c92fbfff1634b16cdeb096b10d(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tenant_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5f7c8f431f3b813919ca6a329af5f9f1fb053efbf593d3db19f91913d3a0e1a1(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b95517cb0190fa6c5fb78629dd300e32016b1fba4c49d8b300f806d1e37d2468(
    *,
    allowed_grant_types: typing.Optional[typing.Sequence[builtins.str]] = None,
    allowed_session_binding_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
    provider_encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ProviderEncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    vendor_configuration_input: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthVendorConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0c1273cccdb47ae77557c5d0432125751f22bb26b055bddd2da32d4405f9d2c0(
    *,
    allowed_grant_types: typing.Sequence[builtins.str],
    allowed_session_binding_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
    callback_urls: typing.Optional[typing.Sequence[builtins.str]] = None,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    encryption_source: typing.Optional[builtins.str] = None,
    idc_instance_arn: typing.Optional[builtins.str] = None,
    identity_center_application_arn: typing.Optional[builtins.str] = None,
    vendor_configuration_output: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthVendorConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c6b3dfe20669832cefe41663684bbc554db6968d9df782e6018527b39d2d540(
    *,
    authorization_server_metadata: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.AuthorizationServerMetadataProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    discovery_url: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7a5b139a8ad6927f5ef071a624ed34afa534799e1be40111f57e01c19f4effe4(
    *,
    atlassian_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.AtlassianOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    cognito_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CognitoOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    custom_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CustomOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    github_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.GithubOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    google_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.GoogleOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    linkedin_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.LinkedinOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    microsoft_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.MicrosoftOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    okta_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OktaOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    salesforce_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SalesforceOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    slack_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SlackOAuthConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a586d2434ba614fe14b02d0f54c02a75eb37a8f20b2083fa5cce4aabdf796125(
    *,
    atlassian_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.AtlassianOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    cognito_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CognitoOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    custom_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CustomOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    github_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.GithubOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    google_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.GoogleOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    linkedin_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.LinkedinOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    microsoft_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.MicrosoftOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    okta_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OktaOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    salesforce_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SalesforceOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    slack_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SlackOAuthConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1dc59aca5e68836ffb86be924ae2057fe74a780141aebdca7c370f07c82652ae(
    *,
    okta_domain: builtins.str,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6840f7dc02de5b6459d0a32c4fecdd4f86c5d444a4d3ef2668a71434787ce6a0(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d03a0d25add235b14dc1e3b99657a002b477f9058a27adeff0cd87c2a0ab5f93(
    *,
    subject_token_source: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SubjectTokenSourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    token_exchange_actor_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.TokenExchangeActorConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    token_exchange_requester_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.TokenExchangeRequesterConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a62077ce84a384475f7b7d4198184a7f24bd76bcfd17b8bcda3cffadc243e6a6(
    *,
    subject_token_source: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.SubjectTokenSourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    token_exchange_actor_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.TokenExchangeActorConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    token_exchange_requester_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.TokenExchangeRequesterConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2bc4af39bf82b6ecfda505e84ea43029c5d0b973d3f234465601270d04794d83(
    *,
    customer_managed: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CustomerManagedEncryptionProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    inherit_from_pool: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__606d2ea205498da739fc174c42d73e176a2157d338e4cc549bab9fac3c8efcf2(
    *,
    instance_url: builtins.str,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9cb51774f81d186d99312381ca999cf6c687c817429d19a908fb32474524026f(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    on_behalf_of_token_exchange_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OnBehalfOfTokenExchangeConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__09a3c3f3bcce09b82bf5e2a73ea8623fc5ef850fb68d6f1aaf4ad15f3e069c3d(
    *,
    json_key: builtins.str,
    secret_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__61a137cc4b57822a19e234d2748df026226b1cd65e2ca74c2c3cfaa7ad3feddb(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a6b2933bfbf409bb318f09d0b27b5d81902b3ce7590472c830c84da28e9b7c5(
    *,
    client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    oauth_discovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.OAuthDiscoveryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6e0f5da6ce3063263f3d87ded56bc1b63a3a2060e7db34ec18f79fe17443a53c(
    *,
    credential_provider: typing.Optional[builtins.str] = None,
    credential_provider_self: typing.Any = None,
    iam_identity_center: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f4a394c4875a61e91af68b4d0f29466d483200906b95a6b9a2cd7868a18980c3(
    *,
    actor_token_content: builtins.str,
    actor_token_scopes: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7fe4f684b3fcf2d897dd748f80736f3cee8cc98ef342f68bfc96c45c6e9b1ea8(
    *,
    actor_token_content: builtins.str,
    actor_token_scopes: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6bd6d8d5325c8349a53abf1b1552cfa8dd9fb0b2c1bc953fa484fe1c59ca5ffc(
    *,
    no_client: typing.Any = None,
    requester_client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9ad02571030c86fe857caa8b4f172c2f3351082389c29443f99b31928a82a987(
    *,
    no_client: typing.Any = None,
    requester_client_authentication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.ClientAuthenticationConfigurationOutputProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fb8755abc90192d8f2189baf37de7b6a0f252992f58b1e6d8ac6d1b81ff8352b(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProviderPool.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    identity_center_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProviderPool.IdentityCenterConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8161243b2fc333e023f327beb812c24c19baa5a4869be27a7bf7f71dbc00e859(
    resource: _aws_credentialbroker_fe42a3dd.ICredentialProviderPoolRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0badd5059e09997856de90007aab7eff0ec531c729443fba3b1683f0f5a11086(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__45ad04b498dd94ad4b631c0e83922aa6205b167e8988a5b96beb1e45703e5a34(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d41a6d142572a98ad52c1661f4e0bf5fce59464a0487a99f0b0d78bf6ff96cd2(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db06648c0187d0b14124b33a854160f3bf95cde030f31afdd0c57ea542cbbb3e(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4d041a4c05ce7559da28b1bf5c37c28066e5d15da3c3baf7494c16023bd2a932(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCredentialProviderPool.EncryptionConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__835e027a3b51169d10d0e62653f842f6b28a730862b6bc16b097b2e6add3184d(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCredentialProviderPool.IdentityCenterConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aa9913885fd750e854b506a3d3ea3144ed758531b7997be916d0e6ecfe036895(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__68aef492f4d11352cae0119a54ef890c3ebfcc0b7aeaff6125d8ff8c6a53a92c(
    *,
    kms_key_identifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3a1bf37b30baaa1aa74cca02c80c46898d88a7892e4fec7d76208fbc262760f6(
    *,
    customer_managed: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProviderPool.CustomerManagedEncryptionProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    service_managed: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__945c249e9e713d1f07e24b364dc23deaeb604a77b9a817684030d296dd5cd98d(
    *,
    idc_instance_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__13fa7035a00a0bed8ea1ef3d16f9f10d9eb61882684948d195660d6123944aad(
    *,
    name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProviderPool.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    identity_center_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProviderPool.IdentityCenterConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6ca8b7eb1863c41bf1ef6fec671a0a65867cc4c7bf7dbb627ebe0d38ea9268a1(
    *,
    credential_provider_pool_identifier: builtins.str,
    name: builtins.str,
    provider_configuration_input: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCredentialProvider.CredentialProviderConfigurationInputProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
