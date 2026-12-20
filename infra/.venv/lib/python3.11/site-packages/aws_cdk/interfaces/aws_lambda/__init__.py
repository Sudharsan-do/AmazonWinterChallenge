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
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.AliasReference",
    jsii_struct_bases=[],
    name_mapping={"alias_arn": "aliasArn"},
)
class AliasReference:
    def __init__(self, *, alias_arn: builtins.str) -> None:
        '''A reference to a Alias resource.

        :param alias_arn: The AliasArn of the Alias resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            alias_reference = interfaces_lambda.AliasReference(
                alias_arn="aliasArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0b5bdc37a9ac06d42b682902b37a528e61143ca57e7d401996ee0bf55267110d)
            check_type(argname="argument alias_arn", value=alias_arn, expected_type=type_hints["alias_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alias_arn": alias_arn,
        }

    @builtins.property
    def alias_arn(self) -> builtins.str:
        '''The AliasArn of the Alias resource.'''
        result = self._values.get("alias_arn")
        assert result is not None, "Required property 'alias_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AliasReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.CapacityProviderReference",
    jsii_struct_bases=[],
    name_mapping={
        "capacity_provider_arn": "capacityProviderArn",
        "capacity_provider_name": "capacityProviderName",
    },
)
class CapacityProviderReference:
    def __init__(
        self,
        *,
        capacity_provider_arn: builtins.str,
        capacity_provider_name: builtins.str,
    ) -> None:
        '''A reference to a CapacityProvider resource.

        :param capacity_provider_arn: The ARN of the CapacityProvider resource.
        :param capacity_provider_name: The CapacityProviderName of the CapacityProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            capacity_provider_reference = interfaces_lambda.CapacityProviderReference(
                capacity_provider_arn="capacityProviderArn",
                capacity_provider_name="capacityProviderName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__00dca94efa22346b052a6470fe46fd4bd396570533c2cf79a9e8680d82ea3171)
            check_type(argname="argument capacity_provider_arn", value=capacity_provider_arn, expected_type=type_hints["capacity_provider_arn"])
            check_type(argname="argument capacity_provider_name", value=capacity_provider_name, expected_type=type_hints["capacity_provider_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "capacity_provider_arn": capacity_provider_arn,
            "capacity_provider_name": capacity_provider_name,
        }

    @builtins.property
    def capacity_provider_arn(self) -> builtins.str:
        '''The ARN of the CapacityProvider resource.'''
        result = self._values.get("capacity_provider_arn")
        assert result is not None, "Required property 'capacity_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def capacity_provider_name(self) -> builtins.str:
        '''The CapacityProviderName of the CapacityProvider resource.'''
        result = self._values.get("capacity_provider_name")
        assert result is not None, "Required property 'capacity_provider_name' is missing"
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
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.CodeSigningConfigReference",
    jsii_struct_bases=[],
    name_mapping={"code_signing_config_arn": "codeSigningConfigArn"},
)
class CodeSigningConfigReference:
    def __init__(self, *, code_signing_config_arn: builtins.str) -> None:
        '''A reference to a CodeSigningConfig resource.

        :param code_signing_config_arn: The CodeSigningConfigArn of the CodeSigningConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            code_signing_config_reference = interfaces_lambda.CodeSigningConfigReference(
                code_signing_config_arn="codeSigningConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2a65cb8c0b429ec22cf1d0fcf55d6e640e2f1752d66573677dfa9b12e9b1ad46)
            check_type(argname="argument code_signing_config_arn", value=code_signing_config_arn, expected_type=type_hints["code_signing_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "code_signing_config_arn": code_signing_config_arn,
        }

    @builtins.property
    def code_signing_config_arn(self) -> builtins.str:
        '''The CodeSigningConfigArn of the CodeSigningConfig resource.'''
        result = self._values.get("code_signing_config_arn")
        assert result is not None, "Required property 'code_signing_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CodeSigningConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.EventInvokeConfigReference",
    jsii_struct_bases=[],
    name_mapping={"function_name": "functionName", "qualifier": "qualifier"},
)
class EventInvokeConfigReference:
    def __init__(self, *, function_name: builtins.str, qualifier: builtins.str) -> None:
        '''A reference to a EventInvokeConfig resource.

        :param function_name: The FunctionName of the EventInvokeConfig resource.
        :param qualifier: The Qualifier of the EventInvokeConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            event_invoke_config_reference = interfaces_lambda.EventInvokeConfigReference(
                function_name="functionName",
                qualifier="qualifier"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8869408494c20506fc78a425087fa4248d28fe6ce88a0a8defcb34070253257c)
            check_type(argname="argument function_name", value=function_name, expected_type=type_hints["function_name"])
            check_type(argname="argument qualifier", value=qualifier, expected_type=type_hints["qualifier"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_name": function_name,
            "qualifier": qualifier,
        }

    @builtins.property
    def function_name(self) -> builtins.str:
        '''The FunctionName of the EventInvokeConfig resource.'''
        result = self._values.get("function_name")
        assert result is not None, "Required property 'function_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def qualifier(self) -> builtins.str:
        '''The Qualifier of the EventInvokeConfig resource.'''
        result = self._values.get("qualifier")
        assert result is not None, "Required property 'qualifier' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EventInvokeConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.EventSourceMappingReference",
    jsii_struct_bases=[],
    name_mapping={
        "event_source_mapping_arn": "eventSourceMappingArn",
        "event_source_mapping_id": "eventSourceMappingId",
    },
)
class EventSourceMappingReference:
    def __init__(
        self,
        *,
        event_source_mapping_arn: builtins.str,
        event_source_mapping_id: builtins.str,
    ) -> None:
        '''A reference to a EventSourceMapping resource.

        :param event_source_mapping_arn: The ARN of the EventSourceMapping resource.
        :param event_source_mapping_id: The Id of the EventSourceMapping resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            event_source_mapping_reference = interfaces_lambda.EventSourceMappingReference(
                event_source_mapping_arn="eventSourceMappingArn",
                event_source_mapping_id="eventSourceMappingId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__914c7bca34a11dc37f498de7d99986f5ca17a68862b75858d85f142f5eca98ff)
            check_type(argname="argument event_source_mapping_arn", value=event_source_mapping_arn, expected_type=type_hints["event_source_mapping_arn"])
            check_type(argname="argument event_source_mapping_id", value=event_source_mapping_id, expected_type=type_hints["event_source_mapping_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "event_source_mapping_arn": event_source_mapping_arn,
            "event_source_mapping_id": event_source_mapping_id,
        }

    @builtins.property
    def event_source_mapping_arn(self) -> builtins.str:
        '''The ARN of the EventSourceMapping resource.'''
        result = self._values.get("event_source_mapping_arn")
        assert result is not None, "Required property 'event_source_mapping_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def event_source_mapping_id(self) -> builtins.str:
        '''The Id of the EventSourceMapping resource.'''
        result = self._values.get("event_source_mapping_id")
        assert result is not None, "Required property 'event_source_mapping_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EventSourceMappingReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.FunctionReference",
    jsii_struct_bases=[],
    name_mapping={"function_arn": "functionArn", "function_name": "functionName"},
)
class FunctionReference:
    def __init__(
        self,
        *,
        function_arn: builtins.str,
        function_name: builtins.str,
    ) -> None:
        '''A reference to a Function resource.

        :param function_arn: The ARN of the Function resource.
        :param function_name: The FunctionName of the Function resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            function_reference = interfaces_lambda.FunctionReference(
                function_arn="functionArn",
                function_name="functionName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2622d2568fff85e244bc224e1e86796ca1a12d869401ce912f5ed6c1b88ec8eb)
            check_type(argname="argument function_arn", value=function_arn, expected_type=type_hints["function_arn"])
            check_type(argname="argument function_name", value=function_name, expected_type=type_hints["function_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_arn": function_arn,
            "function_name": function_name,
        }

    @builtins.property
    def function_arn(self) -> builtins.str:
        '''The ARN of the Function resource.'''
        result = self._values.get("function_arn")
        assert result is not None, "Required property 'function_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def function_name(self) -> builtins.str:
        '''The FunctionName of the Function resource.'''
        result = self._values.get("function_name")
        assert result is not None, "Required property 'function_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FunctionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IAliasRef")
class IAliasRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Alias.'''

    @builtins.property
    @jsii.member(jsii_name="aliasRef")
    def alias_ref(self) -> "AliasReference":
        '''A reference to a Alias resource.'''
        ...


class _IAliasRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Alias.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IAliasRef"

    @builtins.property
    @jsii.member(jsii_name="aliasRef")
    def alias_ref(self) -> "AliasReference":
        '''A reference to a Alias resource.'''
        return typing.cast("AliasReference", jsii.get(self, "aliasRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAliasRef).__jsii_proxy_class__ = lambda : _IAliasRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.ICapacityProviderRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.ICapacityProviderRef"

    @builtins.property
    @jsii.member(jsii_name="capacityProviderRef")
    def capacity_provider_ref(self) -> "CapacityProviderReference":
        '''A reference to a CapacityProvider resource.'''
        return typing.cast("CapacityProviderReference", jsii.get(self, "capacityProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICapacityProviderRef).__jsii_proxy_class__ = lambda : _ICapacityProviderRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.ICodeSigningConfigRef")
class ICodeSigningConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CodeSigningConfig.'''

    @builtins.property
    @jsii.member(jsii_name="codeSigningConfigRef")
    def code_signing_config_ref(self) -> "CodeSigningConfigReference":
        '''A reference to a CodeSigningConfig resource.'''
        ...


class _ICodeSigningConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CodeSigningConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.ICodeSigningConfigRef"

    @builtins.property
    @jsii.member(jsii_name="codeSigningConfigRef")
    def code_signing_config_ref(self) -> "CodeSigningConfigReference":
        '''A reference to a CodeSigningConfig resource.'''
        return typing.cast("CodeSigningConfigReference", jsii.get(self, "codeSigningConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICodeSigningConfigRef).__jsii_proxy_class__ = lambda : _ICodeSigningConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IEventInvokeConfigRef")
class IEventInvokeConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EventInvokeConfig.'''

    @builtins.property
    @jsii.member(jsii_name="eventInvokeConfigRef")
    def event_invoke_config_ref(self) -> "EventInvokeConfigReference":
        '''A reference to a EventInvokeConfig resource.'''
        ...


class _IEventInvokeConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EventInvokeConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IEventInvokeConfigRef"

    @builtins.property
    @jsii.member(jsii_name="eventInvokeConfigRef")
    def event_invoke_config_ref(self) -> "EventInvokeConfigReference":
        '''A reference to a EventInvokeConfig resource.'''
        return typing.cast("EventInvokeConfigReference", jsii.get(self, "eventInvokeConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEventInvokeConfigRef).__jsii_proxy_class__ = lambda : _IEventInvokeConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IEventSourceMappingRef")
class IEventSourceMappingRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EventSourceMapping.'''

    @builtins.property
    @jsii.member(jsii_name="eventSourceMappingRef")
    def event_source_mapping_ref(self) -> "EventSourceMappingReference":
        '''A reference to a EventSourceMapping resource.'''
        ...


class _IEventSourceMappingRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EventSourceMapping.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IEventSourceMappingRef"

    @builtins.property
    @jsii.member(jsii_name="eventSourceMappingRef")
    def event_source_mapping_ref(self) -> "EventSourceMappingReference":
        '''A reference to a EventSourceMapping resource.'''
        return typing.cast("EventSourceMappingReference", jsii.get(self, "eventSourceMappingRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEventSourceMappingRef).__jsii_proxy_class__ = lambda : _IEventSourceMappingRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IFunctionRef")
class IFunctionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Function.'''

    @builtins.property
    @jsii.member(jsii_name="functionRef")
    def function_ref(self) -> "FunctionReference":
        '''A reference to a Function resource.'''
        ...


class _IFunctionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Function.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IFunctionRef"

    @builtins.property
    @jsii.member(jsii_name="functionRef")
    def function_ref(self) -> "FunctionReference":
        '''A reference to a Function resource.'''
        return typing.cast("FunctionReference", jsii.get(self, "functionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFunctionRef).__jsii_proxy_class__ = lambda : _IFunctionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.ILayerVersionPermissionRef"
)
class ILayerVersionPermissionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LayerVersionPermission.'''

    @builtins.property
    @jsii.member(jsii_name="layerVersionPermissionRef")
    def layer_version_permission_ref(self) -> "LayerVersionPermissionReference":
        '''A reference to a LayerVersionPermission resource.'''
        ...


class _ILayerVersionPermissionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LayerVersionPermission.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.ILayerVersionPermissionRef"

    @builtins.property
    @jsii.member(jsii_name="layerVersionPermissionRef")
    def layer_version_permission_ref(self) -> "LayerVersionPermissionReference":
        '''A reference to a LayerVersionPermission resource.'''
        return typing.cast("LayerVersionPermissionReference", jsii.get(self, "layerVersionPermissionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILayerVersionPermissionRef).__jsii_proxy_class__ = lambda : _ILayerVersionPermissionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.ILayerVersionRef")
class ILayerVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LayerVersion.'''

    @builtins.property
    @jsii.member(jsii_name="layerVersionRef")
    def layer_version_ref(self) -> "LayerVersionReference":
        '''A reference to a LayerVersion resource.'''
        ...


class _ILayerVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LayerVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.ILayerVersionRef"

    @builtins.property
    @jsii.member(jsii_name="layerVersionRef")
    def layer_version_ref(self) -> "LayerVersionReference":
        '''A reference to a LayerVersion resource.'''
        return typing.cast("LayerVersionReference", jsii.get(self, "layerVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILayerVersionRef).__jsii_proxy_class__ = lambda : _ILayerVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IMicrovmImageRef")
class IMicrovmImageRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MicrovmImage.'''

    @builtins.property
    @jsii.member(jsii_name="microvmImageRef")
    def microvm_image_ref(self) -> "MicrovmImageReference":
        '''A reference to a MicrovmImage resource.'''
        ...


class _IMicrovmImageRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MicrovmImage.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IMicrovmImageRef"

    @builtins.property
    @jsii.member(jsii_name="microvmImageRef")
    def microvm_image_ref(self) -> "MicrovmImageReference":
        '''A reference to a MicrovmImage resource.'''
        return typing.cast("MicrovmImageReference", jsii.get(self, "microvmImageRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMicrovmImageRef).__jsii_proxy_class__ = lambda : _IMicrovmImageRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.INetworkConnectorRef")
class INetworkConnectorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a NetworkConnector.'''

    @builtins.property
    @jsii.member(jsii_name="networkConnectorRef")
    def network_connector_ref(self) -> "NetworkConnectorReference":
        '''A reference to a NetworkConnector resource.'''
        ...


class _INetworkConnectorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a NetworkConnector.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.INetworkConnectorRef"

    @builtins.property
    @jsii.member(jsii_name="networkConnectorRef")
    def network_connector_ref(self) -> "NetworkConnectorReference":
        '''A reference to a NetworkConnector resource.'''
        return typing.cast("NetworkConnectorReference", jsii.get(self, "networkConnectorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INetworkConnectorRef).__jsii_proxy_class__ = lambda : _INetworkConnectorRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IPermissionRef")
class IPermissionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Permission.'''

    @builtins.property
    @jsii.member(jsii_name="permissionRef")
    def permission_ref(self) -> "PermissionReference":
        '''A reference to a Permission resource.'''
        ...


class _IPermissionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Permission.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IPermissionRef"

    @builtins.property
    @jsii.member(jsii_name="permissionRef")
    def permission_ref(self) -> "PermissionReference":
        '''A reference to a Permission resource.'''
        return typing.cast("PermissionReference", jsii.get(self, "permissionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPermissionRef).__jsii_proxy_class__ = lambda : _IPermissionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IResourcePolicyRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IResourcePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        return typing.cast("ResourcePolicyReference", jsii.get(self, "resourcePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourcePolicyRef).__jsii_proxy_class__ = lambda : _IResourcePolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IRuntimeAliasRef")
class IRuntimeAliasRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RuntimeAlias.'''

    @builtins.property
    @jsii.member(jsii_name="runtimeAliasRef")
    def runtime_alias_ref(self) -> "RuntimeAliasReference":
        '''A reference to a RuntimeAlias resource.'''
        ...


class _IRuntimeAliasRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RuntimeAlias.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IRuntimeAliasRef"

    @builtins.property
    @jsii.member(jsii_name="runtimeAliasRef")
    def runtime_alias_ref(self) -> "RuntimeAliasReference":
        '''A reference to a RuntimeAlias resource.'''
        return typing.cast("RuntimeAliasReference", jsii.get(self, "runtimeAliasRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRuntimeAliasRef).__jsii_proxy_class__ = lambda : _IRuntimeAliasRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IRuntimeRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IRuntimeRef"

    @builtins.property
    @jsii.member(jsii_name="runtimeRef")
    def runtime_ref(self) -> "RuntimeReference":
        '''A reference to a Runtime resource.'''
        return typing.cast("RuntimeReference", jsii.get(self, "runtimeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRuntimeRef).__jsii_proxy_class__ = lambda : _IRuntimeRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IRuntimeVersionRef")
class IRuntimeVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RuntimeVersion.'''

    @builtins.property
    @jsii.member(jsii_name="runtimeVersionRef")
    def runtime_version_ref(self) -> "RuntimeVersionReference":
        '''A reference to a RuntimeVersion resource.'''
        ...


class _IRuntimeVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RuntimeVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IRuntimeVersionRef"

    @builtins.property
    @jsii.member(jsii_name="runtimeVersionRef")
    def runtime_version_ref(self) -> "RuntimeVersionReference":
        '''A reference to a RuntimeVersion resource.'''
        return typing.cast("RuntimeVersionReference", jsii.get(self, "runtimeVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRuntimeVersionRef).__jsii_proxy_class__ = lambda : _IRuntimeVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IUrlRef")
class IUrlRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Url.'''

    @builtins.property
    @jsii.member(jsii_name="urlRef")
    def url_ref(self) -> "UrlReference":
        '''A reference to a Url resource.'''
        ...


class _IUrlRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Url.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IUrlRef"

    @builtins.property
    @jsii.member(jsii_name="urlRef")
    def url_ref(self) -> "UrlReference":
        '''A reference to a Url resource.'''
        return typing.cast("UrlReference", jsii.get(self, "urlRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IUrlRef).__jsii_proxy_class__ = lambda : _IUrlRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IVersionRef")
class IVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Version.'''

    @builtins.property
    @jsii.member(jsii_name="versionRef")
    def version_ref(self) -> "VersionReference":
        '''A reference to a Version resource.'''
        ...


class _IVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Version.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IVersionRef"

    @builtins.property
    @jsii.member(jsii_name="versionRef")
    def version_ref(self) -> "VersionReference":
        '''A reference to a Version resource.'''
        return typing.cast("VersionReference", jsii.get(self, "versionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IVersionRef).__jsii_proxy_class__ = lambda : _IVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IWebFunctionEndpointRef")
class IWebFunctionEndpointRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a WebFunctionEndpoint.'''

    @builtins.property
    @jsii.member(jsii_name="webFunctionEndpointRef")
    def web_function_endpoint_ref(self) -> "WebFunctionEndpointReference":
        '''A reference to a WebFunctionEndpoint resource.'''
        ...


class _IWebFunctionEndpointRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a WebFunctionEndpoint.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IWebFunctionEndpointRef"

    @builtins.property
    @jsii.member(jsii_name="webFunctionEndpointRef")
    def web_function_endpoint_ref(self) -> "WebFunctionEndpointReference":
        '''A reference to a WebFunctionEndpoint resource.'''
        return typing.cast("WebFunctionEndpointReference", jsii.get(self, "webFunctionEndpointRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWebFunctionEndpointRef).__jsii_proxy_class__ = lambda : _IWebFunctionEndpointRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IWebFunctionRef")
class IWebFunctionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a WebFunction.'''

    @builtins.property
    @jsii.member(jsii_name="webFunctionRef")
    def web_function_ref(self) -> "WebFunctionReference":
        '''A reference to a WebFunction resource.'''
        ...


class _IWebFunctionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a WebFunction.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IWebFunctionRef"

    @builtins.property
    @jsii.member(jsii_name="webFunctionRef")
    def web_function_ref(self) -> "WebFunctionReference":
        '''A reference to a WebFunction resource.'''
        return typing.cast("WebFunctionReference", jsii.get(self, "webFunctionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWebFunctionRef).__jsii_proxy_class__ = lambda : _IWebFunctionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_lambda.IWebFunctionRevisionRef")
class IWebFunctionRevisionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a WebFunctionRevision.'''

    @builtins.property
    @jsii.member(jsii_name="webFunctionRevisionRef")
    def web_function_revision_ref(self) -> "WebFunctionRevisionReference":
        '''A reference to a WebFunctionRevision resource.'''
        ...


class _IWebFunctionRevisionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a WebFunctionRevision.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_lambda.IWebFunctionRevisionRef"

    @builtins.property
    @jsii.member(jsii_name="webFunctionRevisionRef")
    def web_function_revision_ref(self) -> "WebFunctionRevisionReference":
        '''A reference to a WebFunctionRevision resource.'''
        return typing.cast("WebFunctionRevisionReference", jsii.get(self, "webFunctionRevisionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWebFunctionRevisionRef).__jsii_proxy_class__ = lambda : _IWebFunctionRevisionRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.LayerVersionPermissionReference",
    jsii_struct_bases=[],
    name_mapping={"layer_version_permission_id": "layerVersionPermissionId"},
)
class LayerVersionPermissionReference:
    def __init__(self, *, layer_version_permission_id: builtins.str) -> None:
        '''A reference to a LayerVersionPermission resource.

        :param layer_version_permission_id: The Id of the LayerVersionPermission resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            layer_version_permission_reference = interfaces_lambda.LayerVersionPermissionReference(
                layer_version_permission_id="layerVersionPermissionId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3fce6482a550bee55dfb2043ffc5f2c335c77c3f0024e8ba1a17120766954f0d)
            check_type(argname="argument layer_version_permission_id", value=layer_version_permission_id, expected_type=type_hints["layer_version_permission_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "layer_version_permission_id": layer_version_permission_id,
        }

    @builtins.property
    def layer_version_permission_id(self) -> builtins.str:
        '''The Id of the LayerVersionPermission resource.'''
        result = self._values.get("layer_version_permission_id")
        assert result is not None, "Required property 'layer_version_permission_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LayerVersionPermissionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.LayerVersionReference",
    jsii_struct_bases=[],
    name_mapping={"layer_version_arn": "layerVersionArn"},
)
class LayerVersionReference:
    def __init__(self, *, layer_version_arn: builtins.str) -> None:
        '''A reference to a LayerVersion resource.

        :param layer_version_arn: The LayerVersionArn of the LayerVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            layer_version_reference = interfaces_lambda.LayerVersionReference(
                layer_version_arn="layerVersionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f7abcb136f4f2b538a6636e1bb18d321c62bd48d1cecd42d19f1ba521ddcb7ef)
            check_type(argname="argument layer_version_arn", value=layer_version_arn, expected_type=type_hints["layer_version_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "layer_version_arn": layer_version_arn,
        }

    @builtins.property
    def layer_version_arn(self) -> builtins.str:
        '''The LayerVersionArn of the LayerVersion resource.'''
        result = self._values.get("layer_version_arn")
        assert result is not None, "Required property 'layer_version_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LayerVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.MicrovmImageReference",
    jsii_struct_bases=[],
    name_mapping={"image_arn": "imageArn"},
)
class MicrovmImageReference:
    def __init__(self, *, image_arn: builtins.str) -> None:
        '''A reference to a MicrovmImage resource.

        :param image_arn: The ImageArn of the MicrovmImage resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            microvm_image_reference = interfaces_lambda.MicrovmImageReference(
                image_arn="imageArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1ea7b5a6e3425c9648d7326067ea9a076b574aebf2581f2fbba38961af0ddf91)
            check_type(argname="argument image_arn", value=image_arn, expected_type=type_hints["image_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "image_arn": image_arn,
        }

    @builtins.property
    def image_arn(self) -> builtins.str:
        '''The ImageArn of the MicrovmImage resource.'''
        result = self._values.get("image_arn")
        assert result is not None, "Required property 'image_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MicrovmImageReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.NetworkConnectorReference",
    jsii_struct_bases=[],
    name_mapping={"network_connector_arn": "networkConnectorArn"},
)
class NetworkConnectorReference:
    def __init__(self, *, network_connector_arn: builtins.str) -> None:
        '''A reference to a NetworkConnector resource.

        :param network_connector_arn: The Arn of the NetworkConnector resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            network_connector_reference = interfaces_lambda.NetworkConnectorReference(
                network_connector_arn="networkConnectorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__72f6b972b6b0447a70c7d62d970e9d0ffd6dab395ef8d0e99c363b99fed42c0e)
            check_type(argname="argument network_connector_arn", value=network_connector_arn, expected_type=type_hints["network_connector_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "network_connector_arn": network_connector_arn,
        }

    @builtins.property
    def network_connector_arn(self) -> builtins.str:
        '''The Arn of the NetworkConnector resource.'''
        result = self._values.get("network_connector_arn")
        assert result is not None, "Required property 'network_connector_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NetworkConnectorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.PermissionReference",
    jsii_struct_bases=[],
    name_mapping={"function_name": "functionName", "permission_id": "permissionId"},
)
class PermissionReference:
    def __init__(
        self,
        *,
        function_name: builtins.str,
        permission_id: builtins.str,
    ) -> None:
        '''A reference to a Permission resource.

        :param function_name: The FunctionName of the Permission resource.
        :param permission_id: The Id of the Permission resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            permission_reference = interfaces_lambda.PermissionReference(
                function_name="functionName",
                permission_id="permissionId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4ae650600646cc849a26dcaf279873a6f95a9ec8ad73f8dc4af5d9055c6d7ba8)
            check_type(argname="argument function_name", value=function_name, expected_type=type_hints["function_name"])
            check_type(argname="argument permission_id", value=permission_id, expected_type=type_hints["permission_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_name": function_name,
            "permission_id": permission_id,
        }

    @builtins.property
    def function_name(self) -> builtins.str:
        '''The FunctionName of the Permission resource.'''
        result = self._values.get("function_name")
        assert result is not None, "Required property 'function_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def permission_id(self) -> builtins.str:
        '''The Id of the Permission resource.'''
        result = self._values.get("permission_id")
        assert result is not None, "Required property 'permission_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PermissionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.ResourcePolicyReference",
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
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            resource_policy_reference = interfaces_lambda.ResourcePolicyReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e4fff31c6055c9ef697bb2ed7e59004d538d89f2ef8bb8951ed19fc544e61d4a)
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
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.RuntimeAliasReference",
    jsii_struct_bases=[],
    name_mapping={"runtime_alias_arn": "runtimeAliasArn"},
)
class RuntimeAliasReference:
    def __init__(self, *, runtime_alias_arn: builtins.str) -> None:
        '''A reference to a RuntimeAlias resource.

        :param runtime_alias_arn: The Arn of the RuntimeAlias resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            runtime_alias_reference = interfaces_lambda.RuntimeAliasReference(
                runtime_alias_arn="runtimeAliasArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__27662ebc152e10c25eb87f336c5efccb177cb44dca23b8f56a95909949dd3f95)
            check_type(argname="argument runtime_alias_arn", value=runtime_alias_arn, expected_type=type_hints["runtime_alias_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "runtime_alias_arn": runtime_alias_arn,
        }

    @builtins.property
    def runtime_alias_arn(self) -> builtins.str:
        '''The Arn of the RuntimeAlias resource.'''
        result = self._values.get("runtime_alias_arn")
        assert result is not None, "Required property 'runtime_alias_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RuntimeAliasReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.RuntimeReference",
    jsii_struct_bases=[],
    name_mapping={"runtime_arn": "runtimeArn"},
)
class RuntimeReference:
    def __init__(self, *, runtime_arn: builtins.str) -> None:
        '''A reference to a Runtime resource.

        :param runtime_arn: The Arn of the Runtime resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            runtime_reference = interfaces_lambda.RuntimeReference(
                runtime_arn="runtimeArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a9ba827410b7b4665a13f7e361bca7a862bbebe754cdd6abf9ccc6d7922ffa56)
            check_type(argname="argument runtime_arn", value=runtime_arn, expected_type=type_hints["runtime_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "runtime_arn": runtime_arn,
        }

    @builtins.property
    def runtime_arn(self) -> builtins.str:
        '''The Arn of the Runtime resource.'''
        result = self._values.get("runtime_arn")
        assert result is not None, "Required property 'runtime_arn' is missing"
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
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.RuntimeVersionReference",
    jsii_struct_bases=[],
    name_mapping={"runtime_version_arn": "runtimeVersionArn"},
)
class RuntimeVersionReference:
    def __init__(self, *, runtime_version_arn: builtins.str) -> None:
        '''A reference to a RuntimeVersion resource.

        :param runtime_version_arn: The Arn of the RuntimeVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            runtime_version_reference = interfaces_lambda.RuntimeVersionReference(
                runtime_version_arn="runtimeVersionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e5bbf3ca712cd9b90d9f61113ba6037b45bbd61d0013af54a7e4a35744723610)
            check_type(argname="argument runtime_version_arn", value=runtime_version_arn, expected_type=type_hints["runtime_version_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "runtime_version_arn": runtime_version_arn,
        }

    @builtins.property
    def runtime_version_arn(self) -> builtins.str:
        '''The Arn of the RuntimeVersion resource.'''
        result = self._values.get("runtime_version_arn")
        assert result is not None, "Required property 'runtime_version_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RuntimeVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.UrlReference",
    jsii_struct_bases=[],
    name_mapping={"function_arn": "functionArn"},
)
class UrlReference:
    def __init__(self, *, function_arn: builtins.str) -> None:
        '''A reference to a Url resource.

        :param function_arn: The FunctionArn of the Url resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            url_reference = interfaces_lambda.UrlReference(
                function_arn="functionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7993d40300b6226e3801bcd00ef035491568259a4dee9da3e5a1980adb1133eb)
            check_type(argname="argument function_arn", value=function_arn, expected_type=type_hints["function_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_arn": function_arn,
        }

    @builtins.property
    def function_arn(self) -> builtins.str:
        '''The FunctionArn of the Url resource.'''
        result = self._values.get("function_arn")
        assert result is not None, "Required property 'function_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "UrlReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.VersionReference",
    jsii_struct_bases=[],
    name_mapping={"function_arn": "functionArn"},
)
class VersionReference:
    def __init__(self, *, function_arn: builtins.str) -> None:
        '''A reference to a Version resource.

        :param function_arn: The FunctionArn of the Version resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            version_reference = interfaces_lambda.VersionReference(
                function_arn="functionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4eef012bdf282178fc15f29261bb73aca6423bb74d9618d940489c8c85502423)
            check_type(argname="argument function_arn", value=function_arn, expected_type=type_hints["function_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_arn": function_arn,
        }

    @builtins.property
    def function_arn(self) -> builtins.str:
        '''The FunctionArn of the Version resource.'''
        result = self._values.get("function_arn")
        assert result is not None, "Required property 'function_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "VersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.WebFunctionEndpointReference",
    jsii_struct_bases=[],
    name_mapping={"endpoint_arn": "endpointArn"},
)
class WebFunctionEndpointReference:
    def __init__(self, *, endpoint_arn: builtins.str) -> None:
        '''A reference to a WebFunctionEndpoint resource.

        :param endpoint_arn: The EndpointArn of the WebFunctionEndpoint resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            web_function_endpoint_reference = interfaces_lambda.WebFunctionEndpointReference(
                endpoint_arn="endpointArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c47755ff19cf70d30d473f4e117e2057040893cdb671292a42c6b56116cf0c5b)
            check_type(argname="argument endpoint_arn", value=endpoint_arn, expected_type=type_hints["endpoint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "endpoint_arn": endpoint_arn,
        }

    @builtins.property
    def endpoint_arn(self) -> builtins.str:
        '''The EndpointArn of the WebFunctionEndpoint resource.'''
        result = self._values.get("endpoint_arn")
        assert result is not None, "Required property 'endpoint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WebFunctionEndpointReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.WebFunctionReference",
    jsii_struct_bases=[],
    name_mapping={"function_arn": "functionArn", "function_name": "functionName"},
)
class WebFunctionReference:
    def __init__(
        self,
        *,
        function_arn: builtins.str,
        function_name: builtins.str,
    ) -> None:
        '''A reference to a WebFunction resource.

        :param function_arn: The FunctionArn of the WebFunction resource.
        :param function_name: The FunctionName of the WebFunction resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            web_function_reference = interfaces_lambda.WebFunctionReference(
                function_arn="functionArn",
                function_name="functionName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7bd92300e29d4d6f87a65614de15d9dfd15781ddc2478c031d931f93fed9694c)
            check_type(argname="argument function_arn", value=function_arn, expected_type=type_hints["function_arn"])
            check_type(argname="argument function_name", value=function_name, expected_type=type_hints["function_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "function_arn": function_arn,
            "function_name": function_name,
        }

    @builtins.property
    def function_arn(self) -> builtins.str:
        '''The FunctionArn of the WebFunction resource.'''
        result = self._values.get("function_arn")
        assert result is not None, "Required property 'function_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def function_name(self) -> builtins.str:
        '''The FunctionName of the WebFunction resource.'''
        result = self._values.get("function_name")
        assert result is not None, "Required property 'function_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WebFunctionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_lambda.WebFunctionRevisionReference",
    jsii_struct_bases=[],
    name_mapping={"revision_arn": "revisionArn"},
)
class WebFunctionRevisionReference:
    def __init__(self, *, revision_arn: builtins.str) -> None:
        '''A reference to a WebFunctionRevision resource.

        :param revision_arn: The RevisionArn of the WebFunctionRevision resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_lambda as interfaces_lambda
            
            web_function_revision_reference = interfaces_lambda.WebFunctionRevisionReference(
                revision_arn="revisionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__07297b4f50f251ad77c407dbd8fb66167d358dac1ef6778d68cb3008a070303a)
            check_type(argname="argument revision_arn", value=revision_arn, expected_type=type_hints["revision_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "revision_arn": revision_arn,
        }

    @builtins.property
    def revision_arn(self) -> builtins.str:
        '''The RevisionArn of the WebFunctionRevision resource.'''
        result = self._values.get("revision_arn")
        assert result is not None, "Required property 'revision_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WebFunctionRevisionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AliasReference",
    "CapacityProviderReference",
    "CodeSigningConfigReference",
    "EventInvokeConfigReference",
    "EventSourceMappingReference",
    "FunctionReference",
    "IAliasRef",
    "ICapacityProviderRef",
    "ICodeSigningConfigRef",
    "IEventInvokeConfigRef",
    "IEventSourceMappingRef",
    "IFunctionRef",
    "ILayerVersionPermissionRef",
    "ILayerVersionRef",
    "IMicrovmImageRef",
    "INetworkConnectorRef",
    "IPermissionRef",
    "IResourcePolicyRef",
    "IRuntimeAliasRef",
    "IRuntimeRef",
    "IRuntimeVersionRef",
    "IUrlRef",
    "IVersionRef",
    "IWebFunctionEndpointRef",
    "IWebFunctionRef",
    "IWebFunctionRevisionRef",
    "LayerVersionPermissionReference",
    "LayerVersionReference",
    "MicrovmImageReference",
    "NetworkConnectorReference",
    "PermissionReference",
    "ResourcePolicyReference",
    "RuntimeAliasReference",
    "RuntimeReference",
    "RuntimeVersionReference",
    "UrlReference",
    "VersionReference",
    "WebFunctionEndpointReference",
    "WebFunctionReference",
    "WebFunctionRevisionReference",
]

publication.publish()

def _typecheckingstub__0b5bdc37a9ac06d42b682902b37a528e61143ca57e7d401996ee0bf55267110d(
    *,
    alias_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__00dca94efa22346b052a6470fe46fd4bd396570533c2cf79a9e8680d82ea3171(
    *,
    capacity_provider_arn: builtins.str,
    capacity_provider_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2a65cb8c0b429ec22cf1d0fcf55d6e640e2f1752d66573677dfa9b12e9b1ad46(
    *,
    code_signing_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8869408494c20506fc78a425087fa4248d28fe6ce88a0a8defcb34070253257c(
    *,
    function_name: builtins.str,
    qualifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__914c7bca34a11dc37f498de7d99986f5ca17a68862b75858d85f142f5eca98ff(
    *,
    event_source_mapping_arn: builtins.str,
    event_source_mapping_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2622d2568fff85e244bc224e1e86796ca1a12d869401ce912f5ed6c1b88ec8eb(
    *,
    function_arn: builtins.str,
    function_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3fce6482a550bee55dfb2043ffc5f2c335c77c3f0024e8ba1a17120766954f0d(
    *,
    layer_version_permission_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f7abcb136f4f2b538a6636e1bb18d321c62bd48d1cecd42d19f1ba521ddcb7ef(
    *,
    layer_version_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1ea7b5a6e3425c9648d7326067ea9a076b574aebf2581f2fbba38961af0ddf91(
    *,
    image_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__72f6b972b6b0447a70c7d62d970e9d0ffd6dab395ef8d0e99c363b99fed42c0e(
    *,
    network_connector_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4ae650600646cc849a26dcaf279873a6f95a9ec8ad73f8dc4af5d9055c6d7ba8(
    *,
    function_name: builtins.str,
    permission_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e4fff31c6055c9ef697bb2ed7e59004d538d89f2ef8bb8951ed19fc544e61d4a(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__27662ebc152e10c25eb87f336c5efccb177cb44dca23b8f56a95909949dd3f95(
    *,
    runtime_alias_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a9ba827410b7b4665a13f7e361bca7a862bbebe754cdd6abf9ccc6d7922ffa56(
    *,
    runtime_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e5bbf3ca712cd9b90d9f61113ba6037b45bbd61d0013af54a7e4a35744723610(
    *,
    runtime_version_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7993d40300b6226e3801bcd00ef035491568259a4dee9da3e5a1980adb1133eb(
    *,
    function_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4eef012bdf282178fc15f29261bb73aca6423bb74d9618d940489c8c85502423(
    *,
    function_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c47755ff19cf70d30d473f4e117e2057040893cdb671292a42c6b56116cf0c5b(
    *,
    endpoint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7bd92300e29d4d6f87a65614de15d9dfd15781ddc2478c031d931f93fed9694c(
    *,
    function_arn: builtins.str,
    function_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__07297b4f50f251ad77c407dbd8fb66167d358dac1ef6778d68cb3008a070303a(
    *,
    revision_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAliasRef, ICapacityProviderRef, ICodeSigningConfigRef, IEventInvokeConfigRef, IEventSourceMappingRef, IFunctionRef, ILayerVersionPermissionRef, ILayerVersionRef, IMicrovmImageRef, INetworkConnectorRef, IPermissionRef, IResourcePolicyRef, IRuntimeAliasRef, IRuntimeRef, IRuntimeVersionRef, IUrlRef, IVersionRef, IWebFunctionEndpointRef, IWebFunctionRef, IWebFunctionRevisionRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
