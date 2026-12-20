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


from ..._jsii import *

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

    import aws_cdk.interfaces as _interfaces_8ca7e747
    import constructs as _constructs_77d1e7e8
else:

    _constructs_77d1e7e8 = _LazyImport("constructs")
    _interfaces_8ca7e747 = _LazyImport("aws_cdk.interfaces")


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ApiKeyCredentialProviderReference",
    jsii_struct_bases=[],
    name_mapping={"credential_provider_arn": "credentialProviderArn"},
)
class ApiKeyCredentialProviderReference:
    def __init__(self, *, credential_provider_arn: builtins.str) -> None:
        '''A reference to a ApiKeyCredentialProvider resource.

        :param credential_provider_arn: The CredentialProviderArn of the ApiKeyCredentialProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            api_key_credential_provider_reference = interfaces_bedrockagentcore.ApiKeyCredentialProviderReference(
                credential_provider_arn="credentialProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e873aa1b64ab8f28ce684bcc8bfaba0338ec1191734cc547837d88e0151cced8)
            check_type(argname="argument credential_provider_arn", value=credential_provider_arn, expected_type=type_hints["credential_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_arn": credential_provider_arn,
        }

    @builtins.property
    def credential_provider_arn(self) -> builtins.str:
        '''The CredentialProviderArn of the ApiKeyCredentialProvider resource.'''
        result = self._values.get("credential_provider_arn")
        assert result is not None, "Required property 'credential_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApiKeyCredentialProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.BrowserCustomReference",
    jsii_struct_bases=[],
    name_mapping={"browser_arn": "browserArn", "browser_id": "browserId"},
)
class BrowserCustomReference:
    def __init__(self, *, browser_arn: builtins.str, browser_id: builtins.str) -> None:
        '''A reference to a BrowserCustom resource.

        :param browser_arn: The ARN of the BrowserCustom resource.
        :param browser_id: The BrowserId of the BrowserCustom resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            browser_custom_reference = interfaces_bedrockagentcore.BrowserCustomReference(
                browser_arn="browserArn",
                browser_id="browserId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__30d539b77517d652d5c6fba79e5a649664ea046fd158b0c2a9c0c103e93f28a2)
            check_type(argname="argument browser_arn", value=browser_arn, expected_type=type_hints["browser_arn"])
            check_type(argname="argument browser_id", value=browser_id, expected_type=type_hints["browser_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "browser_arn": browser_arn,
            "browser_id": browser_id,
        }

    @builtins.property
    def browser_arn(self) -> builtins.str:
        '''The ARN of the BrowserCustom resource.'''
        result = self._values.get("browser_arn")
        assert result is not None, "Required property 'browser_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def browser_id(self) -> builtins.str:
        '''The BrowserId of the BrowserCustom resource.'''
        result = self._values.get("browser_id")
        assert result is not None, "Required property 'browser_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "BrowserCustomReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.BrowserProfileReference",
    jsii_struct_bases=[],
    name_mapping={"profile_arn": "profileArn", "profile_id": "profileId"},
)
class BrowserProfileReference:
    def __init__(self, *, profile_arn: builtins.str, profile_id: builtins.str) -> None:
        '''A reference to a BrowserProfile resource.

        :param profile_arn: The ARN of the BrowserProfile resource.
        :param profile_id: The ProfileId of the BrowserProfile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            browser_profile_reference = interfaces_bedrockagentcore.BrowserProfileReference(
                profile_arn="profileArn",
                profile_id="profileId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a7892c81335b99bdd3f64213133e62d6d9197507de560d727bce231271663010)
            check_type(argname="argument profile_arn", value=profile_arn, expected_type=type_hints["profile_arn"])
            check_type(argname="argument profile_id", value=profile_id, expected_type=type_hints["profile_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "profile_arn": profile_arn,
            "profile_id": profile_id,
        }

    @builtins.property
    def profile_arn(self) -> builtins.str:
        '''The ARN of the BrowserProfile resource.'''
        result = self._values.get("profile_arn")
        assert result is not None, "Required property 'profile_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def profile_id(self) -> builtins.str:
        '''The ProfileId of the BrowserProfile resource.'''
        result = self._values.get("profile_id")
        assert result is not None, "Required property 'profile_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "BrowserProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.CapacityProviderReference",
    jsii_struct_bases=[],
    name_mapping={"capacity_provider_arn": "capacityProviderArn"},
)
class CapacityProviderReference:
    def __init__(self, *, capacity_provider_arn: builtins.str) -> None:
        '''A reference to a CapacityProvider resource.

        :param capacity_provider_arn: The Arn of the CapacityProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            capacity_provider_reference = interfaces_bedrockagentcore.CapacityProviderReference(
                capacity_provider_arn="capacityProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e32c7f423154cb785f3752875ab4d2ff0b868c5fbe0a594a434bcf157ffec135)
            check_type(argname="argument capacity_provider_arn", value=capacity_provider_arn, expected_type=type_hints["capacity_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "capacity_provider_arn": capacity_provider_arn,
        }

    @builtins.property
    def capacity_provider_arn(self) -> builtins.str:
        '''The Arn of the CapacityProvider resource.'''
        result = self._values.get("capacity_provider_arn")
        assert result is not None, "Required property 'capacity_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CapacityProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.CodeInterpreterCustomReference",
    jsii_struct_bases=[],
    name_mapping={
        "code_interpreter_arn": "codeInterpreterArn",
        "code_interpreter_id": "codeInterpreterId",
    },
)
class CodeInterpreterCustomReference:
    def __init__(
        self,
        *,
        code_interpreter_arn: builtins.str,
        code_interpreter_id: builtins.str,
    ) -> None:
        '''A reference to a CodeInterpreterCustom resource.

        :param code_interpreter_arn: The ARN of the CodeInterpreterCustom resource.
        :param code_interpreter_id: The CodeInterpreterId of the CodeInterpreterCustom resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            code_interpreter_custom_reference = interfaces_bedrockagentcore.CodeInterpreterCustomReference(
                code_interpreter_arn="codeInterpreterArn",
                code_interpreter_id="codeInterpreterId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__31803efaee1e805b6555da7f5c0c2c409540346b67d7cb412b9f78fbe7b6198d)
            check_type(argname="argument code_interpreter_arn", value=code_interpreter_arn, expected_type=type_hints["code_interpreter_arn"])
            check_type(argname="argument code_interpreter_id", value=code_interpreter_id, expected_type=type_hints["code_interpreter_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "code_interpreter_arn": code_interpreter_arn,
            "code_interpreter_id": code_interpreter_id,
        }

    @builtins.property
    def code_interpreter_arn(self) -> builtins.str:
        '''The ARN of the CodeInterpreterCustom resource.'''
        result = self._values.get("code_interpreter_arn")
        assert result is not None, "Required property 'code_interpreter_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def code_interpreter_id(self) -> builtins.str:
        '''The CodeInterpreterId of the CodeInterpreterCustom resource.'''
        result = self._values.get("code_interpreter_id")
        assert result is not None, "Required property 'code_interpreter_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CodeInterpreterCustomReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ConfigurationBundleReference",
    jsii_struct_bases=[],
    name_mapping={"bundle_arn": "bundleArn"},
)
class ConfigurationBundleReference:
    def __init__(self, *, bundle_arn: builtins.str) -> None:
        '''A reference to a ConfigurationBundle resource.

        :param bundle_arn: The BundleArn of the ConfigurationBundle resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            configuration_bundle_reference = interfaces_bedrockagentcore.ConfigurationBundleReference(
                bundle_arn="bundleArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d4077e99ca28fc73499ed58a9874ac2a75db28beeb6d2aac12da2d1d3b026668)
            check_type(argname="argument bundle_arn", value=bundle_arn, expected_type=type_hints["bundle_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "bundle_arn": bundle_arn,
        }

    @builtins.property
    def bundle_arn(self) -> builtins.str:
        '''The BundleArn of the ConfigurationBundle resource.'''
        result = self._values.get("bundle_arn")
        assert result is not None, "Required property 'bundle_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigurationBundleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ConsentPortalReference",
    jsii_struct_bases=[],
    name_mapping={"consent_portal_arn": "consentPortalArn"},
)
class ConsentPortalReference:
    def __init__(self, *, consent_portal_arn: builtins.str) -> None:
        '''A reference to a ConsentPortal resource.

        :param consent_portal_arn: The ConsentPortalArn of the ConsentPortal resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            consent_portal_reference = interfaces_bedrockagentcore.ConsentPortalReference(
                consent_portal_arn="consentPortalArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__748da381ea90eae6430b2e2e527fceca8518024f781c9e6b74d5c921ed684417)
            check_type(argname="argument consent_portal_arn", value=consent_portal_arn, expected_type=type_hints["consent_portal_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "consent_portal_arn": consent_portal_arn,
        }

    @builtins.property
    def consent_portal_arn(self) -> builtins.str:
        '''The ConsentPortalArn of the ConsentPortal resource.'''
        result = self._values.get("consent_portal_arn")
        assert result is not None, "Required property 'consent_portal_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConsentPortalReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.DatasetReference",
    jsii_struct_bases=[],
    name_mapping={"dataset_arn": "datasetArn"},
)
class DatasetReference:
    def __init__(self, *, dataset_arn: builtins.str) -> None:
        '''A reference to a Dataset resource.

        :param dataset_arn: The DatasetArn of the Dataset resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            dataset_reference = interfaces_bedrockagentcore.DatasetReference(
                dataset_arn="datasetArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__892f4a169fe54fa26e4beb701efe1a436171d66c9e1900a7b62e379514a9b301)
            check_type(argname="argument dataset_arn", value=dataset_arn, expected_type=type_hints["dataset_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "dataset_arn": dataset_arn,
        }

    @builtins.property
    def dataset_arn(self) -> builtins.str:
        '''The DatasetArn of the Dataset resource.'''
        result = self._values.get("dataset_arn")
        assert result is not None, "Required property 'dataset_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DatasetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.EvaluatorReference",
    jsii_struct_bases=[],
    name_mapping={"evaluator_arn": "evaluatorArn"},
)
class EvaluatorReference:
    def __init__(self, *, evaluator_arn: builtins.str) -> None:
        '''A reference to a Evaluator resource.

        :param evaluator_arn: The EvaluatorArn of the Evaluator resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            evaluator_reference = interfaces_bedrockagentcore.EvaluatorReference(
                evaluator_arn="evaluatorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5f1fa2ba5daf86bd2c75ee6985f54875f6e176a5051bbaf53aadbabb2c0604e2)
            check_type(argname="argument evaluator_arn", value=evaluator_arn, expected_type=type_hints["evaluator_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "evaluator_arn": evaluator_arn,
        }

    @builtins.property
    def evaluator_arn(self) -> builtins.str:
        '''The EvaluatorArn of the Evaluator resource.'''
        result = self._values.get("evaluator_arn")
        assert result is not None, "Required property 'evaluator_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EvaluatorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.GatewayRateLimitReference",
    jsii_struct_bases=[],
    name_mapping={
        "gateway_identifier": "gatewayIdentifier",
        "rate_limit_id": "rateLimitId",
    },
)
class GatewayRateLimitReference:
    def __init__(
        self,
        *,
        gateway_identifier: builtins.str,
        rate_limit_id: builtins.str,
    ) -> None:
        '''A reference to a GatewayRateLimit resource.

        :param gateway_identifier: The GatewayIdentifier of the GatewayRateLimit resource.
        :param rate_limit_id: The RateLimitId of the GatewayRateLimit resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            gateway_rate_limit_reference = interfaces_bedrockagentcore.GatewayRateLimitReference(
                gateway_identifier="gatewayIdentifier",
                rate_limit_id="rateLimitId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e8ab090e71244a25ab8bc28d8666d3182cfbe4eaed9219c631e6b4ffe9d27a23)
            check_type(argname="argument gateway_identifier", value=gateway_identifier, expected_type=type_hints["gateway_identifier"])
            check_type(argname="argument rate_limit_id", value=rate_limit_id, expected_type=type_hints["rate_limit_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "gateway_identifier": gateway_identifier,
            "rate_limit_id": rate_limit_id,
        }

    @builtins.property
    def gateway_identifier(self) -> builtins.str:
        '''The GatewayIdentifier of the GatewayRateLimit resource.'''
        result = self._values.get("gateway_identifier")
        assert result is not None, "Required property 'gateway_identifier' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def rate_limit_id(self) -> builtins.str:
        '''The RateLimitId of the GatewayRateLimit resource.'''
        result = self._values.get("rate_limit_id")
        assert result is not None, "Required property 'rate_limit_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GatewayRateLimitReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.GatewayReference",
    jsii_struct_bases=[],
    name_mapping={
        "gateway_arn": "gatewayArn",
        "gateway_identifier": "gatewayIdentifier",
    },
)
class GatewayReference:
    def __init__(
        self,
        *,
        gateway_arn: builtins.str,
        gateway_identifier: builtins.str,
    ) -> None:
        '''A reference to a Gateway resource.

        :param gateway_arn: The ARN of the Gateway resource.
        :param gateway_identifier: The GatewayIdentifier of the Gateway resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            gateway_reference = interfaces_bedrockagentcore.GatewayReference(
                gateway_arn="gatewayArn",
                gateway_identifier="gatewayIdentifier"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f0d4b1089724a6b1cb8eaa1115a2c124f0d3516237c16f992947cb2b890de904)
            check_type(argname="argument gateway_arn", value=gateway_arn, expected_type=type_hints["gateway_arn"])
            check_type(argname="argument gateway_identifier", value=gateway_identifier, expected_type=type_hints["gateway_identifier"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "gateway_arn": gateway_arn,
            "gateway_identifier": gateway_identifier,
        }

    @builtins.property
    def gateway_arn(self) -> builtins.str:
        '''The ARN of the Gateway resource.'''
        result = self._values.get("gateway_arn")
        assert result is not None, "Required property 'gateway_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def gateway_identifier(self) -> builtins.str:
        '''The GatewayIdentifier of the Gateway resource.'''
        result = self._values.get("gateway_identifier")
        assert result is not None, "Required property 'gateway_identifier' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GatewayReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.GatewayRuleReference",
    jsii_struct_bases=[],
    name_mapping={"gateway_identifier": "gatewayIdentifier", "rule_id": "ruleId"},
)
class GatewayRuleReference:
    def __init__(
        self,
        *,
        gateway_identifier: builtins.str,
        rule_id: builtins.str,
    ) -> None:
        '''A reference to a GatewayRule resource.

        :param gateway_identifier: The GatewayIdentifier of the GatewayRule resource.
        :param rule_id: The RuleId of the GatewayRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            gateway_rule_reference = interfaces_bedrockagentcore.GatewayRuleReference(
                gateway_identifier="gatewayIdentifier",
                rule_id="ruleId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6f29a874950451c446fe1e5102f21ed55e851e58bcc7a118d68ab3163a0e9911)
            check_type(argname="argument gateway_identifier", value=gateway_identifier, expected_type=type_hints["gateway_identifier"])
            check_type(argname="argument rule_id", value=rule_id, expected_type=type_hints["rule_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "gateway_identifier": gateway_identifier,
            "rule_id": rule_id,
        }

    @builtins.property
    def gateway_identifier(self) -> builtins.str:
        '''The GatewayIdentifier of the GatewayRule resource.'''
        result = self._values.get("gateway_identifier")
        assert result is not None, "Required property 'gateway_identifier' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def rule_id(self) -> builtins.str:
        '''The RuleId of the GatewayRule resource.'''
        result = self._values.get("rule_id")
        assert result is not None, "Required property 'rule_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GatewayRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.GatewayTargetReference",
    jsii_struct_bases=[],
    name_mapping={"gateway_identifier": "gatewayIdentifier", "target_id": "targetId"},
)
class GatewayTargetReference:
    def __init__(
        self,
        *,
        gateway_identifier: builtins.str,
        target_id: builtins.str,
    ) -> None:
        '''A reference to a GatewayTarget resource.

        :param gateway_identifier: The GatewayIdentifier of the GatewayTarget resource.
        :param target_id: The TargetId of the GatewayTarget resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            gateway_target_reference = interfaces_bedrockagentcore.GatewayTargetReference(
                gateway_identifier="gatewayIdentifier",
                target_id="targetId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__10c5b43c2a90eb380f924dad8dc36cab52c5988b4f78c98aa489c624cec4200d)
            check_type(argname="argument gateway_identifier", value=gateway_identifier, expected_type=type_hints["gateway_identifier"])
            check_type(argname="argument target_id", value=target_id, expected_type=type_hints["target_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "gateway_identifier": gateway_identifier,
            "target_id": target_id,
        }

    @builtins.property
    def gateway_identifier(self) -> builtins.str:
        '''The GatewayIdentifier of the GatewayTarget resource.'''
        result = self._values.get("gateway_identifier")
        assert result is not None, "Required property 'gateway_identifier' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def target_id(self) -> builtins.str:
        '''The TargetId of the GatewayTarget resource.'''
        result = self._values.get("target_id")
        assert result is not None, "Required property 'target_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GatewayTargetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.HarnessEndpointReference",
    jsii_struct_bases=[],
    name_mapping={"harness_endpoint_arn": "harnessEndpointArn"},
)
class HarnessEndpointReference:
    def __init__(self, *, harness_endpoint_arn: builtins.str) -> None:
        '''A reference to a HarnessEndpoint resource.

        :param harness_endpoint_arn: The Arn of the HarnessEndpoint resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            harness_endpoint_reference = interfaces_bedrockagentcore.HarnessEndpointReference(
                harness_endpoint_arn="harnessEndpointArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__765cfec6311aebf1582b09c10d5a137a5ca7c2ffd56ae4730529a5c0ac33e7a0)
            check_type(argname="argument harness_endpoint_arn", value=harness_endpoint_arn, expected_type=type_hints["harness_endpoint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "harness_endpoint_arn": harness_endpoint_arn,
        }

    @builtins.property
    def harness_endpoint_arn(self) -> builtins.str:
        '''The Arn of the HarnessEndpoint resource.'''
        result = self._values.get("harness_endpoint_arn")
        assert result is not None, "Required property 'harness_endpoint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HarnessEndpointReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.HarnessReference",
    jsii_struct_bases=[],
    name_mapping={"harness_arn": "harnessArn"},
)
class HarnessReference:
    def __init__(self, *, harness_arn: builtins.str) -> None:
        '''A reference to a Harness resource.

        :param harness_arn: The Arn of the Harness resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            harness_reference = interfaces_bedrockagentcore.HarnessReference(
                harness_arn="harnessArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5423e56eb0130579c15bf7b73b448dc9813323c5ceac8153e3c457adba126095)
            check_type(argname="argument harness_arn", value=harness_arn, expected_type=type_hints["harness_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "harness_arn": harness_arn,
        }

    @builtins.property
    def harness_arn(self) -> builtins.str:
        '''The Arn of the Harness resource.'''
        result = self._values.get("harness_arn")
        assert result is not None, "Required property 'harness_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HarnessReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IApiKeyCredentialProviderRef"
)
class IApiKeyCredentialProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ApiKeyCredentialProvider.'''

    @builtins.property
    @jsii.member(jsii_name="apiKeyCredentialProviderRef")
    def api_key_credential_provider_ref(self) -> "ApiKeyCredentialProviderReference":
        '''A reference to a ApiKeyCredentialProvider resource.'''
        ...


class _IApiKeyCredentialProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ApiKeyCredentialProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IApiKeyCredentialProviderRef"

    @builtins.property
    @jsii.member(jsii_name="apiKeyCredentialProviderRef")
    def api_key_credential_provider_ref(self) -> "ApiKeyCredentialProviderReference":
        '''A reference to a ApiKeyCredentialProvider resource.'''
        return typing.cast("ApiKeyCredentialProviderReference", jsii.get(self, "apiKeyCredentialProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApiKeyCredentialProviderRef).__jsii_proxy_class__ = lambda : _IApiKeyCredentialProviderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IBrowserCustomRef"
)
class IBrowserCustomRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a BrowserCustom.'''

    @builtins.property
    @jsii.member(jsii_name="browserCustomRef")
    def browser_custom_ref(self) -> "BrowserCustomReference":
        '''A reference to a BrowserCustom resource.'''
        ...


class _IBrowserCustomRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a BrowserCustom.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IBrowserCustomRef"

    @builtins.property
    @jsii.member(jsii_name="browserCustomRef")
    def browser_custom_ref(self) -> "BrowserCustomReference":
        '''A reference to a BrowserCustom resource.'''
        return typing.cast("BrowserCustomReference", jsii.get(self, "browserCustomRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IBrowserCustomRef).__jsii_proxy_class__ = lambda : _IBrowserCustomRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IBrowserProfileRef"
)
class IBrowserProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a BrowserProfile.'''

    @builtins.property
    @jsii.member(jsii_name="browserProfileRef")
    def browser_profile_ref(self) -> "BrowserProfileReference":
        '''A reference to a BrowserProfile resource.'''
        ...


class _IBrowserProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a BrowserProfile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IBrowserProfileRef"

    @builtins.property
    @jsii.member(jsii_name="browserProfileRef")
    def browser_profile_ref(self) -> "BrowserProfileReference":
        '''A reference to a BrowserProfile resource.'''
        return typing.cast("BrowserProfileReference", jsii.get(self, "browserProfileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IBrowserProfileRef).__jsii_proxy_class__ = lambda : _IBrowserProfileRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ICapacityProviderRef"
)
class ICapacityProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CapacityProvider.'''

    @builtins.property
    @jsii.member(jsii_name="capacityProviderRef")
    def capacity_provider_ref(self) -> "CapacityProviderReference":
        '''A reference to a CapacityProvider resource.'''
        ...


class _ICapacityProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CapacityProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.ICapacityProviderRef"

    @builtins.property
    @jsii.member(jsii_name="capacityProviderRef")
    def capacity_provider_ref(self) -> "CapacityProviderReference":
        '''A reference to a CapacityProvider resource.'''
        return typing.cast("CapacityProviderReference", jsii.get(self, "capacityProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICapacityProviderRef).__jsii_proxy_class__ = lambda : _ICapacityProviderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ICodeInterpreterCustomRef"
)
class ICodeInterpreterCustomRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CodeInterpreterCustom.'''

    @builtins.property
    @jsii.member(jsii_name="codeInterpreterCustomRef")
    def code_interpreter_custom_ref(self) -> "CodeInterpreterCustomReference":
        '''A reference to a CodeInterpreterCustom resource.'''
        ...


class _ICodeInterpreterCustomRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CodeInterpreterCustom.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.ICodeInterpreterCustomRef"

    @builtins.property
    @jsii.member(jsii_name="codeInterpreterCustomRef")
    def code_interpreter_custom_ref(self) -> "CodeInterpreterCustomReference":
        '''A reference to a CodeInterpreterCustom resource.'''
        return typing.cast("CodeInterpreterCustomReference", jsii.get(self, "codeInterpreterCustomRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICodeInterpreterCustomRef).__jsii_proxy_class__ = lambda : _ICodeInterpreterCustomRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IConfigurationBundleRef"
)
class IConfigurationBundleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigurationBundle.'''

    @builtins.property
    @jsii.member(jsii_name="configurationBundleRef")
    def configuration_bundle_ref(self) -> "ConfigurationBundleReference":
        '''A reference to a ConfigurationBundle resource.'''
        ...


class _IConfigurationBundleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigurationBundle.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IConfigurationBundleRef"

    @builtins.property
    @jsii.member(jsii_name="configurationBundleRef")
    def configuration_bundle_ref(self) -> "ConfigurationBundleReference":
        '''A reference to a ConfigurationBundle resource.'''
        return typing.cast("ConfigurationBundleReference", jsii.get(self, "configurationBundleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigurationBundleRef).__jsii_proxy_class__ = lambda : _IConfigurationBundleRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IConsentPortalRef"
)
class IConsentPortalRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConsentPortal.'''

    @builtins.property
    @jsii.member(jsii_name="consentPortalRef")
    def consent_portal_ref(self) -> "ConsentPortalReference":
        '''A reference to a ConsentPortal resource.'''
        ...


class _IConsentPortalRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConsentPortal.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IConsentPortalRef"

    @builtins.property
    @jsii.member(jsii_name="consentPortalRef")
    def consent_portal_ref(self) -> "ConsentPortalReference":
        '''A reference to a ConsentPortal resource.'''
        return typing.cast("ConsentPortalReference", jsii.get(self, "consentPortalRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConsentPortalRef).__jsii_proxy_class__ = lambda : _IConsentPortalRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IDatasetRef")
class IDatasetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Dataset.'''

    @builtins.property
    @jsii.member(jsii_name="datasetRef")
    def dataset_ref(self) -> "DatasetReference":
        '''A reference to a Dataset resource.'''
        ...


class _IDatasetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Dataset.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IDatasetRef"

    @builtins.property
    @jsii.member(jsii_name="datasetRef")
    def dataset_ref(self) -> "DatasetReference":
        '''A reference to a Dataset resource.'''
        return typing.cast("DatasetReference", jsii.get(self, "datasetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDatasetRef).__jsii_proxy_class__ = lambda : _IDatasetRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IEvaluatorRef")
class IEvaluatorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Evaluator.'''

    @builtins.property
    @jsii.member(jsii_name="evaluatorRef")
    def evaluator_ref(self) -> "EvaluatorReference":
        '''A reference to a Evaluator resource.'''
        ...


class _IEvaluatorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Evaluator.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IEvaluatorRef"

    @builtins.property
    @jsii.member(jsii_name="evaluatorRef")
    def evaluator_ref(self) -> "EvaluatorReference":
        '''A reference to a Evaluator resource.'''
        return typing.cast("EvaluatorReference", jsii.get(self, "evaluatorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEvaluatorRef).__jsii_proxy_class__ = lambda : _IEvaluatorRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRateLimitRef"
)
class IGatewayRateLimitRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a GatewayRateLimit.'''

    @builtins.property
    @jsii.member(jsii_name="gatewayRateLimitRef")
    def gateway_rate_limit_ref(self) -> "GatewayRateLimitReference":
        '''A reference to a GatewayRateLimit resource.'''
        ...


class _IGatewayRateLimitRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a GatewayRateLimit.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRateLimitRef"

    @builtins.property
    @jsii.member(jsii_name="gatewayRateLimitRef")
    def gateway_rate_limit_ref(self) -> "GatewayRateLimitReference":
        '''A reference to a GatewayRateLimit resource.'''
        return typing.cast("GatewayRateLimitReference", jsii.get(self, "gatewayRateLimitRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGatewayRateLimitRef).__jsii_proxy_class__ = lambda : _IGatewayRateLimitRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRef")
class IGatewayRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Gateway.'''

    @builtins.property
    @jsii.member(jsii_name="gatewayRef")
    def gateway_ref(self) -> "GatewayReference":
        '''A reference to a Gateway resource.'''
        ...


class _IGatewayRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Gateway.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRef"

    @builtins.property
    @jsii.member(jsii_name="gatewayRef")
    def gateway_ref(self) -> "GatewayReference":
        '''A reference to a Gateway resource.'''
        return typing.cast("GatewayReference", jsii.get(self, "gatewayRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGatewayRef).__jsii_proxy_class__ = lambda : _IGatewayRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRuleRef"
)
class IGatewayRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a GatewayRule.'''

    @builtins.property
    @jsii.member(jsii_name="gatewayRuleRef")
    def gateway_rule_ref(self) -> "GatewayRuleReference":
        '''A reference to a GatewayRule resource.'''
        ...


class _IGatewayRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a GatewayRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayRuleRef"

    @builtins.property
    @jsii.member(jsii_name="gatewayRuleRef")
    def gateway_rule_ref(self) -> "GatewayRuleReference":
        '''A reference to a GatewayRule resource.'''
        return typing.cast("GatewayRuleReference", jsii.get(self, "gatewayRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGatewayRuleRef).__jsii_proxy_class__ = lambda : _IGatewayRuleRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayTargetRef"
)
class IGatewayTargetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a GatewayTarget.'''

    @builtins.property
    @jsii.member(jsii_name="gatewayTargetRef")
    def gateway_target_ref(self) -> "GatewayTargetReference":
        '''A reference to a GatewayTarget resource.'''
        ...


class _IGatewayTargetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a GatewayTarget.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IGatewayTargetRef"

    @builtins.property
    @jsii.member(jsii_name="gatewayTargetRef")
    def gateway_target_ref(self) -> "GatewayTargetReference":
        '''A reference to a GatewayTarget resource.'''
        return typing.cast("GatewayTargetReference", jsii.get(self, "gatewayTargetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGatewayTargetRef).__jsii_proxy_class__ = lambda : _IGatewayTargetRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IHarnessEndpointRef"
)
class IHarnessEndpointRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a HarnessEndpoint.'''

    @builtins.property
    @jsii.member(jsii_name="harnessEndpointRef")
    def harness_endpoint_ref(self) -> "HarnessEndpointReference":
        '''A reference to a HarnessEndpoint resource.'''
        ...


class _IHarnessEndpointRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a HarnessEndpoint.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IHarnessEndpointRef"

    @builtins.property
    @jsii.member(jsii_name="harnessEndpointRef")
    def harness_endpoint_ref(self) -> "HarnessEndpointReference":
        '''A reference to a HarnessEndpoint resource.'''
        return typing.cast("HarnessEndpointReference", jsii.get(self, "harnessEndpointRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHarnessEndpointRef).__jsii_proxy_class__ = lambda : _IHarnessEndpointRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IHarnessRef")
class IHarnessRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Harness.'''

    @builtins.property
    @jsii.member(jsii_name="harnessRef")
    def harness_ref(self) -> "HarnessReference":
        '''A reference to a Harness resource.'''
        ...


class _IHarnessRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Harness.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IHarnessRef"

    @builtins.property
    @jsii.member(jsii_name="harnessRef")
    def harness_ref(self) -> "HarnessReference":
        '''A reference to a Harness resource.'''
        return typing.cast("HarnessReference", jsii.get(self, "harnessRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHarnessRef).__jsii_proxy_class__ = lambda : _IHarnessRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IMemoryRef")
class IMemoryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Memory.'''

    @builtins.property
    @jsii.member(jsii_name="memoryRef")
    def memory_ref(self) -> "MemoryReference":
        '''A reference to a Memory resource.'''
        ...


class _IMemoryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Memory.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IMemoryRef"

    @builtins.property
    @jsii.member(jsii_name="memoryRef")
    def memory_ref(self) -> "MemoryReference":
        '''A reference to a Memory resource.'''
        return typing.cast("MemoryReference", jsii.get(self, "memoryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMemoryRef).__jsii_proxy_class__ = lambda : _IMemoryRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IOAuth2CredentialProviderRef"
)
class IOAuth2CredentialProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OAuth2CredentialProvider.'''

    @builtins.property
    @jsii.member(jsii_name="oAuth2CredentialProviderRef")
    def o_auth2_credential_provider_ref(self) -> "OAuth2CredentialProviderReference":
        '''A reference to a OAuth2CredentialProvider resource.'''
        ...


class _IOAuth2CredentialProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OAuth2CredentialProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IOAuth2CredentialProviderRef"

    @builtins.property
    @jsii.member(jsii_name="oAuth2CredentialProviderRef")
    def o_auth2_credential_provider_ref(self) -> "OAuth2CredentialProviderReference":
        '''A reference to a OAuth2CredentialProvider resource.'''
        return typing.cast("OAuth2CredentialProviderReference", jsii.get(self, "oAuth2CredentialProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOAuth2CredentialProviderRef).__jsii_proxy_class__ = lambda : _IOAuth2CredentialProviderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IOnlineEvaluationConfigRef"
)
class IOnlineEvaluationConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OnlineEvaluationConfig.'''

    @builtins.property
    @jsii.member(jsii_name="onlineEvaluationConfigRef")
    def online_evaluation_config_ref(self) -> "OnlineEvaluationConfigReference":
        '''A reference to a OnlineEvaluationConfig resource.'''
        ...


class _IOnlineEvaluationConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OnlineEvaluationConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IOnlineEvaluationConfigRef"

    @builtins.property
    @jsii.member(jsii_name="onlineEvaluationConfigRef")
    def online_evaluation_config_ref(self) -> "OnlineEvaluationConfigReference":
        '''A reference to a OnlineEvaluationConfig resource.'''
        return typing.cast("OnlineEvaluationConfigReference", jsii.get(self, "onlineEvaluationConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOnlineEvaluationConfigRef).__jsii_proxy_class__ = lambda : _IOnlineEvaluationConfigRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentConnectorRef"
)
class IPaymentConnectorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PaymentConnector.'''

    @builtins.property
    @jsii.member(jsii_name="paymentConnectorRef")
    def payment_connector_ref(self) -> "PaymentConnectorReference":
        '''A reference to a PaymentConnector resource.'''
        ...


class _IPaymentConnectorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PaymentConnector.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentConnectorRef"

    @builtins.property
    @jsii.member(jsii_name="paymentConnectorRef")
    def payment_connector_ref(self) -> "PaymentConnectorReference":
        '''A reference to a PaymentConnector resource.'''
        return typing.cast("PaymentConnectorReference", jsii.get(self, "paymentConnectorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPaymentConnectorRef).__jsii_proxy_class__ = lambda : _IPaymentConnectorRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentCredentialProviderRef"
)
class IPaymentCredentialProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PaymentCredentialProvider.'''

    @builtins.property
    @jsii.member(jsii_name="paymentCredentialProviderRef")
    def payment_credential_provider_ref(self) -> "PaymentCredentialProviderReference":
        '''A reference to a PaymentCredentialProvider resource.'''
        ...


class _IPaymentCredentialProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PaymentCredentialProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentCredentialProviderRef"

    @builtins.property
    @jsii.member(jsii_name="paymentCredentialProviderRef")
    def payment_credential_provider_ref(self) -> "PaymentCredentialProviderReference":
        '''A reference to a PaymentCredentialProvider resource.'''
        return typing.cast("PaymentCredentialProviderReference", jsii.get(self, "paymentCredentialProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPaymentCredentialProviderRef).__jsii_proxy_class__ = lambda : _IPaymentCredentialProviderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentManagerRef"
)
class IPaymentManagerRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PaymentManager.'''

    @builtins.property
    @jsii.member(jsii_name="paymentManagerRef")
    def payment_manager_ref(self) -> "PaymentManagerReference":
        '''A reference to a PaymentManager resource.'''
        ...


class _IPaymentManagerRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PaymentManager.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IPaymentManagerRef"

    @builtins.property
    @jsii.member(jsii_name="paymentManagerRef")
    def payment_manager_ref(self) -> "PaymentManagerReference":
        '''A reference to a PaymentManager resource.'''
        return typing.cast("PaymentManagerReference", jsii.get(self, "paymentManagerRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPaymentManagerRef).__jsii_proxy_class__ = lambda : _IPaymentManagerRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IPolicyEngineRef"
)
class IPolicyEngineRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PolicyEngine.'''

    @builtins.property
    @jsii.member(jsii_name="policyEngineRef")
    def policy_engine_ref(self) -> "PolicyEngineReference":
        '''A reference to a PolicyEngine resource.'''
        ...


class _IPolicyEngineRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PolicyEngine.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IPolicyEngineRef"

    @builtins.property
    @jsii.member(jsii_name="policyEngineRef")
    def policy_engine_ref(self) -> "PolicyEngineReference":
        '''A reference to a PolicyEngine resource.'''
        return typing.cast("PolicyEngineReference", jsii.get(self, "policyEngineRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPolicyEngineRef).__jsii_proxy_class__ = lambda : _IPolicyEngineRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IPolicyRef")
class IPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Policy.'''

    @builtins.property
    @jsii.member(jsii_name="policyRef")
    def policy_ref(self) -> "PolicyReference":
        '''A reference to a Policy resource.'''
        ...


class _IPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Policy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="policyRef")
    def policy_ref(self) -> "PolicyReference":
        '''A reference to a Policy resource.'''
        return typing.cast("PolicyReference", jsii.get(self, "policyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPolicyRef).__jsii_proxy_class__ = lambda : _IPolicyRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IResourcePolicyRef"
)
class IResourcePolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResourcePolicy.'''

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        ...


class _IResourcePolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResourcePolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IResourcePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        return typing.cast("ResourcePolicyReference", jsii.get(self, "resourcePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourcePolicyRef).__jsii_proxy_class__ = lambda : _IResourcePolicyRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IRuntimeEndpointRef"
)
class IRuntimeEndpointRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RuntimeEndpoint.'''

    @builtins.property
    @jsii.member(jsii_name="runtimeEndpointRef")
    def runtime_endpoint_ref(self) -> "RuntimeEndpointReference":
        '''A reference to a RuntimeEndpoint resource.'''
        ...


class _IRuntimeEndpointRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RuntimeEndpoint.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IRuntimeEndpointRef"

    @builtins.property
    @jsii.member(jsii_name="runtimeEndpointRef")
    def runtime_endpoint_ref(self) -> "RuntimeEndpointReference":
        '''A reference to a RuntimeEndpoint resource.'''
        return typing.cast("RuntimeEndpointReference", jsii.get(self, "runtimeEndpointRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRuntimeEndpointRef).__jsii_proxy_class__ = lambda : _IRuntimeEndpointRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IRuntimeRef")
class IRuntimeRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Runtime.'''

    @builtins.property
    @jsii.member(jsii_name="runtimeRef")
    def runtime_ref(self) -> "RuntimeReference":
        '''A reference to a Runtime resource.'''
        ...


class _IRuntimeRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Runtime.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IRuntimeRef"

    @builtins.property
    @jsii.member(jsii_name="runtimeRef")
    def runtime_ref(self) -> "RuntimeReference":
        '''A reference to a Runtime resource.'''
        return typing.cast("RuntimeReference", jsii.get(self, "runtimeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRuntimeRef).__jsii_proxy_class__ = lambda : _IRuntimeRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.IWorkloadIdentityRef"
)
class IWorkloadIdentityRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a WorkloadIdentity.'''

    @builtins.property
    @jsii.member(jsii_name="workloadIdentityRef")
    def workload_identity_ref(self) -> "WorkloadIdentityReference":
        '''A reference to a WorkloadIdentity resource.'''
        ...


class _IWorkloadIdentityRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a WorkloadIdentity.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrockagentcore.IWorkloadIdentityRef"

    @builtins.property
    @jsii.member(jsii_name="workloadIdentityRef")
    def workload_identity_ref(self) -> "WorkloadIdentityReference":
        '''A reference to a WorkloadIdentity resource.'''
        return typing.cast("WorkloadIdentityReference", jsii.get(self, "workloadIdentityRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWorkloadIdentityRef).__jsii_proxy_class__ = lambda : _IWorkloadIdentityRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.MemoryReference",
    jsii_struct_bases=[],
    name_mapping={"memory_arn": "memoryArn"},
)
class MemoryReference:
    def __init__(self, *, memory_arn: builtins.str) -> None:
        '''A reference to a Memory resource.

        :param memory_arn: The MemoryArn of the Memory resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            memory_reference = interfaces_bedrockagentcore.MemoryReference(
                memory_arn="memoryArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f87b5beb1d0be1ca0ef1075ebb74f73e86e27b1cb381596715a5727c06212f54)
            check_type(argname="argument memory_arn", value=memory_arn, expected_type=type_hints["memory_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "memory_arn": memory_arn,
        }

    @builtins.property
    def memory_arn(self) -> builtins.str:
        '''The MemoryArn of the Memory resource.'''
        result = self._values.get("memory_arn")
        assert result is not None, "Required property 'memory_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MemoryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.OAuth2CredentialProviderReference",
    jsii_struct_bases=[],
    name_mapping={"credential_provider_arn": "credentialProviderArn"},
)
class OAuth2CredentialProviderReference:
    def __init__(self, *, credential_provider_arn: builtins.str) -> None:
        '''A reference to a OAuth2CredentialProvider resource.

        :param credential_provider_arn: The CredentialProviderArn of the OAuth2CredentialProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            o_auth2_credential_provider_reference = interfaces_bedrockagentcore.OAuth2CredentialProviderReference(
                credential_provider_arn="credentialProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ddfc2727711afa180a6f8dbaebaa229038e153a1480c6063e16c925fecad5b7c)
            check_type(argname="argument credential_provider_arn", value=credential_provider_arn, expected_type=type_hints["credential_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_arn": credential_provider_arn,
        }

    @builtins.property
    def credential_provider_arn(self) -> builtins.str:
        '''The CredentialProviderArn of the OAuth2CredentialProvider resource.'''
        result = self._values.get("credential_provider_arn")
        assert result is not None, "Required property 'credential_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OAuth2CredentialProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.OnlineEvaluationConfigReference",
    jsii_struct_bases=[],
    name_mapping={"online_evaluation_config_arn": "onlineEvaluationConfigArn"},
)
class OnlineEvaluationConfigReference:
    def __init__(self, *, online_evaluation_config_arn: builtins.str) -> None:
        '''A reference to a OnlineEvaluationConfig resource.

        :param online_evaluation_config_arn: The OnlineEvaluationConfigArn of the OnlineEvaluationConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            online_evaluation_config_reference = interfaces_bedrockagentcore.OnlineEvaluationConfigReference(
                online_evaluation_config_arn="onlineEvaluationConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__41b12f526905c57ce10965672acf38889fef11dffed975afd9fe0777ca5d18e9)
            check_type(argname="argument online_evaluation_config_arn", value=online_evaluation_config_arn, expected_type=type_hints["online_evaluation_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "online_evaluation_config_arn": online_evaluation_config_arn,
        }

    @builtins.property
    def online_evaluation_config_arn(self) -> builtins.str:
        '''The OnlineEvaluationConfigArn of the OnlineEvaluationConfig resource.'''
        result = self._values.get("online_evaluation_config_arn")
        assert result is not None, "Required property 'online_evaluation_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OnlineEvaluationConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.PaymentConnectorReference",
    jsii_struct_bases=[],
    name_mapping={"payment_connector_arn": "paymentConnectorArn"},
)
class PaymentConnectorReference:
    def __init__(self, *, payment_connector_arn: builtins.str) -> None:
        '''A reference to a PaymentConnector resource.

        :param payment_connector_arn: The PaymentConnectorArn of the PaymentConnector resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            payment_connector_reference = interfaces_bedrockagentcore.PaymentConnectorReference(
                payment_connector_arn="paymentConnectorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bcb1ebc7de3e8bacbb9df4d1d719f3685b702afe0efee8a42772386f75852d04)
            check_type(argname="argument payment_connector_arn", value=payment_connector_arn, expected_type=type_hints["payment_connector_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "payment_connector_arn": payment_connector_arn,
        }

    @builtins.property
    def payment_connector_arn(self) -> builtins.str:
        '''The PaymentConnectorArn of the PaymentConnector resource.'''
        result = self._values.get("payment_connector_arn")
        assert result is not None, "Required property 'payment_connector_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PaymentConnectorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.PaymentCredentialProviderReference",
    jsii_struct_bases=[],
    name_mapping={"credential_provider_arn": "credentialProviderArn"},
)
class PaymentCredentialProviderReference:
    def __init__(self, *, credential_provider_arn: builtins.str) -> None:
        '''A reference to a PaymentCredentialProvider resource.

        :param credential_provider_arn: The CredentialProviderArn of the PaymentCredentialProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            payment_credential_provider_reference = interfaces_bedrockagentcore.PaymentCredentialProviderReference(
                credential_provider_arn="credentialProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__222c796570baaba1677a4d42f8179ce210962bf8ea47a1af39ac0e9b76777c5d)
            check_type(argname="argument credential_provider_arn", value=credential_provider_arn, expected_type=type_hints["credential_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_arn": credential_provider_arn,
        }

    @builtins.property
    def credential_provider_arn(self) -> builtins.str:
        '''The CredentialProviderArn of the PaymentCredentialProvider resource.'''
        result = self._values.get("credential_provider_arn")
        assert result is not None, "Required property 'credential_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PaymentCredentialProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.PaymentManagerReference",
    jsii_struct_bases=[],
    name_mapping={"payment_manager_arn": "paymentManagerArn"},
)
class PaymentManagerReference:
    def __init__(self, *, payment_manager_arn: builtins.str) -> None:
        '''A reference to a PaymentManager resource.

        :param payment_manager_arn: The PaymentManagerArn of the PaymentManager resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            payment_manager_reference = interfaces_bedrockagentcore.PaymentManagerReference(
                payment_manager_arn="paymentManagerArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1ec1eebf52580691f7e5b4d5fe3a6538f9127d80e3a1dfcdeed4c78b30aabf02)
            check_type(argname="argument payment_manager_arn", value=payment_manager_arn, expected_type=type_hints["payment_manager_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "payment_manager_arn": payment_manager_arn,
        }

    @builtins.property
    def payment_manager_arn(self) -> builtins.str:
        '''The PaymentManagerArn of the PaymentManager resource.'''
        result = self._values.get("payment_manager_arn")
        assert result is not None, "Required property 'payment_manager_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PaymentManagerReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.PolicyEngineReference",
    jsii_struct_bases=[],
    name_mapping={"policy_engine_arn": "policyEngineArn"},
)
class PolicyEngineReference:
    def __init__(self, *, policy_engine_arn: builtins.str) -> None:
        '''A reference to a PolicyEngine resource.

        :param policy_engine_arn: The PolicyEngineArn of the PolicyEngine resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            policy_engine_reference = interfaces_bedrockagentcore.PolicyEngineReference(
                policy_engine_arn="policyEngineArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2fa924f63bb2382a1f90bd31f51c74f59ed9157e097951038e7aa14c70bbe994)
            check_type(argname="argument policy_engine_arn", value=policy_engine_arn, expected_type=type_hints["policy_engine_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "policy_engine_arn": policy_engine_arn,
        }

    @builtins.property
    def policy_engine_arn(self) -> builtins.str:
        '''The PolicyEngineArn of the PolicyEngine resource.'''
        result = self._values.get("policy_engine_arn")
        assert result is not None, "Required property 'policy_engine_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PolicyEngineReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.PolicyReference",
    jsii_struct_bases=[],
    name_mapping={"policy_arn": "policyArn"},
)
class PolicyReference:
    def __init__(self, *, policy_arn: builtins.str) -> None:
        '''A reference to a Policy resource.

        :param policy_arn: The PolicyArn of the Policy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            policy_reference = interfaces_bedrockagentcore.PolicyReference(
                policy_arn="policyArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__08bc4654cb104ca74cd4550a6ac0a70ed1abc6c342ed1e4ac3a12ace8f5bee9e)
            check_type(argname="argument policy_arn", value=policy_arn, expected_type=type_hints["policy_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "policy_arn": policy_arn,
        }

    @builtins.property
    def policy_arn(self) -> builtins.str:
        '''The PolicyArn of the Policy resource.'''
        result = self._values.get("policy_arn")
        assert result is not None, "Required property 'policy_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.ResourcePolicyReference",
    jsii_struct_bases=[],
    name_mapping={"resource_arn": "resourceArn"},
)
class ResourcePolicyReference:
    def __init__(self, *, resource_arn: builtins.str) -> None:
        '''A reference to a ResourcePolicy resource.

        :param resource_arn: The ResourceArn of the ResourcePolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            resource_policy_reference = interfaces_bedrockagentcore.ResourcePolicyReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7687acee033eb53cb193a177cc4eaf668063158686010e426c789d1498b79b8b)
            check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_arn": resource_arn,
        }

    @builtins.property
    def resource_arn(self) -> builtins.str:
        '''The ResourceArn of the ResourcePolicy resource.'''
        result = self._values.get("resource_arn")
        assert result is not None, "Required property 'resource_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResourcePolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.RuntimeEndpointReference",
    jsii_struct_bases=[],
    name_mapping={"agent_runtime_endpoint_arn": "agentRuntimeEndpointArn"},
)
class RuntimeEndpointReference:
    def __init__(self, *, agent_runtime_endpoint_arn: builtins.str) -> None:
        '''A reference to a RuntimeEndpoint resource.

        :param agent_runtime_endpoint_arn: The AgentRuntimeEndpointArn of the RuntimeEndpoint resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            runtime_endpoint_reference = interfaces_bedrockagentcore.RuntimeEndpointReference(
                agent_runtime_endpoint_arn="agentRuntimeEndpointArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__77f731eb99d3edd4594a77aea4dc91d39b42d1521809385fa10f06922fbc1c08)
            check_type(argname="argument agent_runtime_endpoint_arn", value=agent_runtime_endpoint_arn, expected_type=type_hints["agent_runtime_endpoint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "agent_runtime_endpoint_arn": agent_runtime_endpoint_arn,
        }

    @builtins.property
    def agent_runtime_endpoint_arn(self) -> builtins.str:
        '''The AgentRuntimeEndpointArn of the RuntimeEndpoint resource.'''
        result = self._values.get("agent_runtime_endpoint_arn")
        assert result is not None, "Required property 'agent_runtime_endpoint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RuntimeEndpointReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.RuntimeReference",
    jsii_struct_bases=[],
    name_mapping={
        "agent_runtime_arn": "agentRuntimeArn",
        "agent_runtime_id": "agentRuntimeId",
    },
)
class RuntimeReference:
    def __init__(
        self,
        *,
        agent_runtime_arn: builtins.str,
        agent_runtime_id: builtins.str,
    ) -> None:
        '''A reference to a Runtime resource.

        :param agent_runtime_arn: The ARN of the Runtime resource.
        :param agent_runtime_id: The AgentRuntimeId of the Runtime resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            runtime_reference = interfaces_bedrockagentcore.RuntimeReference(
                agent_runtime_arn="agentRuntimeArn",
                agent_runtime_id="agentRuntimeId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a1435ab047fbb10ad1262aabe5dcc3598ed76fcfee17487287cbf9bfe742cb8a)
            check_type(argname="argument agent_runtime_arn", value=agent_runtime_arn, expected_type=type_hints["agent_runtime_arn"])
            check_type(argname="argument agent_runtime_id", value=agent_runtime_id, expected_type=type_hints["agent_runtime_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "agent_runtime_arn": agent_runtime_arn,
            "agent_runtime_id": agent_runtime_id,
        }

    @builtins.property
    def agent_runtime_arn(self) -> builtins.str:
        '''The ARN of the Runtime resource.'''
        result = self._values.get("agent_runtime_arn")
        assert result is not None, "Required property 'agent_runtime_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def agent_runtime_id(self) -> builtins.str:
        '''The AgentRuntimeId of the Runtime resource.'''
        result = self._values.get("agent_runtime_id")
        assert result is not None, "Required property 'agent_runtime_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RuntimeReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrockagentcore.WorkloadIdentityReference",
    jsii_struct_bases=[],
    name_mapping={
        "workload_identity_arn": "workloadIdentityArn",
        "workload_identity_name": "workloadIdentityName",
    },
)
class WorkloadIdentityReference:
    def __init__(
        self,
        *,
        workload_identity_arn: builtins.str,
        workload_identity_name: builtins.str,
    ) -> None:
        '''A reference to a WorkloadIdentity resource.

        :param workload_identity_arn: The ARN of the WorkloadIdentity resource.
        :param workload_identity_name: The Name of the WorkloadIdentity resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrockagentcore as interfaces_bedrockagentcore
            
            workload_identity_reference = interfaces_bedrockagentcore.WorkloadIdentityReference(
                workload_identity_arn="workloadIdentityArn",
                workload_identity_name="workloadIdentityName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f4c87d0628ada636c999bb25ecf8067b788ff440bac34ff64b11d374db18dc71)
            check_type(argname="argument workload_identity_arn", value=workload_identity_arn, expected_type=type_hints["workload_identity_arn"])
            check_type(argname="argument workload_identity_name", value=workload_identity_name, expected_type=type_hints["workload_identity_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "workload_identity_arn": workload_identity_arn,
            "workload_identity_name": workload_identity_name,
        }

    @builtins.property
    def workload_identity_arn(self) -> builtins.str:
        '''The ARN of the WorkloadIdentity resource.'''
        result = self._values.get("workload_identity_arn")
        assert result is not None, "Required property 'workload_identity_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def workload_identity_name(self) -> builtins.str:
        '''The Name of the WorkloadIdentity resource.'''
        result = self._values.get("workload_identity_name")
        assert result is not None, "Required property 'workload_identity_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WorkloadIdentityReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ApiKeyCredentialProviderReference",
    "BrowserCustomReference",
    "BrowserProfileReference",
    "CapacityProviderReference",
    "CodeInterpreterCustomReference",
    "ConfigurationBundleReference",
    "ConsentPortalReference",
    "DatasetReference",
    "EvaluatorReference",
    "GatewayRateLimitReference",
    "GatewayReference",
    "GatewayRuleReference",
    "GatewayTargetReference",
    "HarnessEndpointReference",
    "HarnessReference",
    "IApiKeyCredentialProviderRef",
    "IBrowserCustomRef",
    "IBrowserProfileRef",
    "ICapacityProviderRef",
    "ICodeInterpreterCustomRef",
    "IConfigurationBundleRef",
    "IConsentPortalRef",
    "IDatasetRef",
    "IEvaluatorRef",
    "IGatewayRateLimitRef",
    "IGatewayRef",
    "IGatewayRuleRef",
    "IGatewayTargetRef",
    "IHarnessEndpointRef",
    "IHarnessRef",
    "IMemoryRef",
    "IOAuth2CredentialProviderRef",
    "IOnlineEvaluationConfigRef",
    "IPaymentConnectorRef",
    "IPaymentCredentialProviderRef",
    "IPaymentManagerRef",
    "IPolicyEngineRef",
    "IPolicyRef",
    "IResourcePolicyRef",
    "IRuntimeEndpointRef",
    "IRuntimeRef",
    "IWorkloadIdentityRef",
    "MemoryReference",
    "OAuth2CredentialProviderReference",
    "OnlineEvaluationConfigReference",
    "PaymentConnectorReference",
    "PaymentCredentialProviderReference",
    "PaymentManagerReference",
    "PolicyEngineReference",
    "PolicyReference",
    "ResourcePolicyReference",
    "RuntimeEndpointReference",
    "RuntimeReference",
    "WorkloadIdentityReference",
]

publication.publish()

def _typecheckingstub__e873aa1b64ab8f28ce684bcc8bfaba0338ec1191734cc547837d88e0151cced8(
    *,
    credential_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__30d539b77517d652d5c6fba79e5a649664ea046fd158b0c2a9c0c103e93f28a2(
    *,
    browser_arn: builtins.str,
    browser_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a7892c81335b99bdd3f64213133e62d6d9197507de560d727bce231271663010(
    *,
    profile_arn: builtins.str,
    profile_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e32c7f423154cb785f3752875ab4d2ff0b868c5fbe0a594a434bcf157ffec135(
    *,
    capacity_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__31803efaee1e805b6555da7f5c0c2c409540346b67d7cb412b9f78fbe7b6198d(
    *,
    code_interpreter_arn: builtins.str,
    code_interpreter_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d4077e99ca28fc73499ed58a9874ac2a75db28beeb6d2aac12da2d1d3b026668(
    *,
    bundle_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__748da381ea90eae6430b2e2e527fceca8518024f781c9e6b74d5c921ed684417(
    *,
    consent_portal_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__892f4a169fe54fa26e4beb701efe1a436171d66c9e1900a7b62e379514a9b301(
    *,
    dataset_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5f1fa2ba5daf86bd2c75ee6985f54875f6e176a5051bbaf53aadbabb2c0604e2(
    *,
    evaluator_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e8ab090e71244a25ab8bc28d8666d3182cfbe4eaed9219c631e6b4ffe9d27a23(
    *,
    gateway_identifier: builtins.str,
    rate_limit_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f0d4b1089724a6b1cb8eaa1115a2c124f0d3516237c16f992947cb2b890de904(
    *,
    gateway_arn: builtins.str,
    gateway_identifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6f29a874950451c446fe1e5102f21ed55e851e58bcc7a118d68ab3163a0e9911(
    *,
    gateway_identifier: builtins.str,
    rule_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__10c5b43c2a90eb380f924dad8dc36cab52c5988b4f78c98aa489c624cec4200d(
    *,
    gateway_identifier: builtins.str,
    target_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__765cfec6311aebf1582b09c10d5a137a5ca7c2ffd56ae4730529a5c0ac33e7a0(
    *,
    harness_endpoint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5423e56eb0130579c15bf7b73b448dc9813323c5ceac8153e3c457adba126095(
    *,
    harness_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f87b5beb1d0be1ca0ef1075ebb74f73e86e27b1cb381596715a5727c06212f54(
    *,
    memory_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ddfc2727711afa180a6f8dbaebaa229038e153a1480c6063e16c925fecad5b7c(
    *,
    credential_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__41b12f526905c57ce10965672acf38889fef11dffed975afd9fe0777ca5d18e9(
    *,
    online_evaluation_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bcb1ebc7de3e8bacbb9df4d1d719f3685b702afe0efee8a42772386f75852d04(
    *,
    payment_connector_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__222c796570baaba1677a4d42f8179ce210962bf8ea47a1af39ac0e9b76777c5d(
    *,
    credential_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1ec1eebf52580691f7e5b4d5fe3a6538f9127d80e3a1dfcdeed4c78b30aabf02(
    *,
    payment_manager_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2fa924f63bb2382a1f90bd31f51c74f59ed9157e097951038e7aa14c70bbe994(
    *,
    policy_engine_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__08bc4654cb104ca74cd4550a6ac0a70ed1abc6c342ed1e4ac3a12ace8f5bee9e(
    *,
    policy_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7687acee033eb53cb193a177cc4eaf668063158686010e426c789d1498b79b8b(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__77f731eb99d3edd4594a77aea4dc91d39b42d1521809385fa10f06922fbc1c08(
    *,
    agent_runtime_endpoint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a1435ab047fbb10ad1262aabe5dcc3598ed76fcfee17487287cbf9bfe742cb8a(
    *,
    agent_runtime_arn: builtins.str,
    agent_runtime_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f4c87d0628ada636c999bb25ecf8067b788ff440bac34ff64b11d374db18dc71(
    *,
    workload_identity_arn: builtins.str,
    workload_identity_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IApiKeyCredentialProviderRef, IBrowserCustomRef, IBrowserProfileRef, ICapacityProviderRef, ICodeInterpreterCustomRef, IConfigurationBundleRef, IConsentPortalRef, IDatasetRef, IEvaluatorRef, IGatewayRateLimitRef, IGatewayRef, IGatewayRuleRef, IGatewayTargetRef, IHarnessEndpointRef, IHarnessRef, IMemoryRef, IOAuth2CredentialProviderRef, IOnlineEvaluationConfigRef, IPaymentConnectorRef, IPaymentCredentialProviderRef, IPaymentManagerRef, IPolicyEngineRef, IPolicyRef, IResourcePolicyRef, IRuntimeEndpointRef, IRuntimeRef, IWorkloadIdentityRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
