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
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.DiscoveryReference",
    jsii_struct_bases=[],
    name_mapping={"account_id": "accountId"},
)
class DiscoveryReference:
    def __init__(self, *, account_id: builtins.str) -> None:
        '''A reference to a Discovery resource.

        :param account_id: The AccountId of the Discovery resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_applicationsignals as interfaces_applicationsignals
            
            discovery_reference = interfaces_applicationsignals.DiscoveryReference(
                account_id="accountId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d112322af801022df3ed7ef5219c298595cb73261017876bd6694b76ab8779e7)
            check_type(argname="argument account_id", value=account_id, expected_type=type_hints["account_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "account_id": account_id,
        }

    @builtins.property
    def account_id(self) -> builtins.str:
        '''The AccountId of the Discovery resource.'''
        result = self._values.get("account_id")
        assert result is not None, "Required property 'account_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DiscoveryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.GroupingConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"account_id": "accountId"},
)
class GroupingConfigurationReference:
    def __init__(self, *, account_id: builtins.str) -> None:
        '''A reference to a GroupingConfiguration resource.

        :param account_id: The AccountId of the GroupingConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_applicationsignals as interfaces_applicationsignals
            
            grouping_configuration_reference = interfaces_applicationsignals.GroupingConfigurationReference(
                account_id="accountId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__63cfc8e32ddc4fa983bee8463cd6da319f6fe3561d33da2f7e1d761b2b201fc9)
            check_type(argname="argument account_id", value=account_id, expected_type=type_hints["account_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "account_id": account_id,
        }

    @builtins.property
    def account_id(self) -> builtins.str:
        '''The AccountId of the GroupingConfiguration resource.'''
        result = self._values.get("account_id")
        assert result is not None, "Required property 'account_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GroupingConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.IDiscoveryRef"
)
class IDiscoveryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Discovery.'''

    @builtins.property
    @jsii.member(jsii_name="discoveryRef")
    def discovery_ref(self) -> "DiscoveryReference":
        '''A reference to a Discovery resource.'''
        ...


class _IDiscoveryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Discovery.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_applicationsignals.IDiscoveryRef"

    @builtins.property
    @jsii.member(jsii_name="discoveryRef")
    def discovery_ref(self) -> "DiscoveryReference":
        '''A reference to a Discovery resource.'''
        return typing.cast("DiscoveryReference", jsii.get(self, "discoveryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDiscoveryRef).__jsii_proxy_class__ = lambda : _IDiscoveryRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.IGroupingConfigurationRef"
)
class IGroupingConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a GroupingConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="groupingConfigurationRef")
    def grouping_configuration_ref(self) -> "GroupingConfigurationReference":
        '''A reference to a GroupingConfiguration resource.'''
        ...


class _IGroupingConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a GroupingConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_applicationsignals.IGroupingConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="groupingConfigurationRef")
    def grouping_configuration_ref(self) -> "GroupingConfigurationReference":
        '''A reference to a GroupingConfiguration resource.'''
        return typing.cast("GroupingConfigurationReference", jsii.get(self, "groupingConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGroupingConfigurationRef).__jsii_proxy_class__ = lambda : _IGroupingConfigurationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.IInstrumentationConfigRef"
)
class IInstrumentationConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InstrumentationConfig.'''

    @builtins.property
    @jsii.member(jsii_name="instrumentationConfigRef")
    def instrumentation_config_ref(self) -> "InstrumentationConfigReference":
        '''A reference to a InstrumentationConfig resource.'''
        ...


class _IInstrumentationConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InstrumentationConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_applicationsignals.IInstrumentationConfigRef"

    @builtins.property
    @jsii.member(jsii_name="instrumentationConfigRef")
    def instrumentation_config_ref(self) -> "InstrumentationConfigReference":
        '''A reference to a InstrumentationConfig resource.'''
        return typing.cast("InstrumentationConfigReference", jsii.get(self, "instrumentationConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInstrumentationConfigRef).__jsii_proxy_class__ = lambda : _IInstrumentationConfigRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.IServiceLevelObjectiveRef"
)
class IServiceLevelObjectiveRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ServiceLevelObjective.'''

    @builtins.property
    @jsii.member(jsii_name="serviceLevelObjectiveRef")
    def service_level_objective_ref(self) -> "ServiceLevelObjectiveReference":
        '''A reference to a ServiceLevelObjective resource.'''
        ...


class _IServiceLevelObjectiveRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ServiceLevelObjective.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_applicationsignals.IServiceLevelObjectiveRef"

    @builtins.property
    @jsii.member(jsii_name="serviceLevelObjectiveRef")
    def service_level_objective_ref(self) -> "ServiceLevelObjectiveReference":
        '''A reference to a ServiceLevelObjective resource.'''
        return typing.cast("ServiceLevelObjectiveReference", jsii.get(self, "serviceLevelObjectiveRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IServiceLevelObjectiveRef).__jsii_proxy_class__ = lambda : _IServiceLevelObjectiveRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.InstrumentationConfigReference",
    jsii_struct_bases=[],
    name_mapping={
        "environment": "environment",
        "instrumentation_config_arn": "instrumentationConfigArn",
        "instrumentation_type": "instrumentationType",
        "location_hash": "locationHash",
        "service": "service",
        "signal_type": "signalType",
    },
)
class InstrumentationConfigReference:
    def __init__(
        self,
        *,
        environment: builtins.str,
        instrumentation_config_arn: builtins.str,
        instrumentation_type: builtins.str,
        location_hash: builtins.str,
        service: builtins.str,
        signal_type: builtins.str,
    ) -> None:
        '''A reference to a InstrumentationConfig resource.

        :param environment: The Environment of the InstrumentationConfig resource.
        :param instrumentation_config_arn: The ARN of the InstrumentationConfig resource.
        :param instrumentation_type: The InstrumentationType of the InstrumentationConfig resource.
        :param location_hash: The LocationHash of the InstrumentationConfig resource.
        :param service: The Service of the InstrumentationConfig resource.
        :param signal_type: The SignalType of the InstrumentationConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_applicationsignals as interfaces_applicationsignals
            
            instrumentation_config_reference = interfaces_applicationsignals.InstrumentationConfigReference(
                environment="environment",
                instrumentation_config_arn="instrumentationConfigArn",
                instrumentation_type="instrumentationType",
                location_hash="locationHash",
                service="service",
                signal_type="signalType"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d3cc9d8c4a1181b4392489dc4c126f125e83cd446e8fafaf12f50913d7e506bb)
            check_type(argname="argument environment", value=environment, expected_type=type_hints["environment"])
            check_type(argname="argument instrumentation_config_arn", value=instrumentation_config_arn, expected_type=type_hints["instrumentation_config_arn"])
            check_type(argname="argument instrumentation_type", value=instrumentation_type, expected_type=type_hints["instrumentation_type"])
            check_type(argname="argument location_hash", value=location_hash, expected_type=type_hints["location_hash"])
            check_type(argname="argument service", value=service, expected_type=type_hints["service"])
            check_type(argname="argument signal_type", value=signal_type, expected_type=type_hints["signal_type"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "environment": environment,
            "instrumentation_config_arn": instrumentation_config_arn,
            "instrumentation_type": instrumentation_type,
            "location_hash": location_hash,
            "service": service,
            "signal_type": signal_type,
        }

    @builtins.property
    def environment(self) -> builtins.str:
        '''The Environment of the InstrumentationConfig resource.'''
        result = self._values.get("environment")
        assert result is not None, "Required property 'environment' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def instrumentation_config_arn(self) -> builtins.str:
        '''The ARN of the InstrumentationConfig resource.'''
        result = self._values.get("instrumentation_config_arn")
        assert result is not None, "Required property 'instrumentation_config_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def instrumentation_type(self) -> builtins.str:
        '''The InstrumentationType of the InstrumentationConfig resource.'''
        result = self._values.get("instrumentation_type")
        assert result is not None, "Required property 'instrumentation_type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def location_hash(self) -> builtins.str:
        '''The LocationHash of the InstrumentationConfig resource.'''
        result = self._values.get("location_hash")
        assert result is not None, "Required property 'location_hash' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def service(self) -> builtins.str:
        '''The Service of the InstrumentationConfig resource.'''
        result = self._values.get("service")
        assert result is not None, "Required property 'service' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def signal_type(self) -> builtins.str:
        '''The SignalType of the InstrumentationConfig resource.'''
        result = self._values.get("signal_type")
        assert result is not None, "Required property 'signal_type' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InstrumentationConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_applicationsignals.ServiceLevelObjectiveReference",
    jsii_struct_bases=[],
    name_mapping={"service_level_objective_arn": "serviceLevelObjectiveArn"},
)
class ServiceLevelObjectiveReference:
    def __init__(self, *, service_level_objective_arn: builtins.str) -> None:
        '''A reference to a ServiceLevelObjective resource.

        :param service_level_objective_arn: The Arn of the ServiceLevelObjective resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_applicationsignals as interfaces_applicationsignals
            
            service_level_objective_reference = interfaces_applicationsignals.ServiceLevelObjectiveReference(
                service_level_objective_arn="serviceLevelObjectiveArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c2e32f6fff740d39f1d435dbac6302f0703af42f33b9a51669c9841041bb9140)
            check_type(argname="argument service_level_objective_arn", value=service_level_objective_arn, expected_type=type_hints["service_level_objective_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "service_level_objective_arn": service_level_objective_arn,
        }

    @builtins.property
    def service_level_objective_arn(self) -> builtins.str:
        '''The Arn of the ServiceLevelObjective resource.'''
        result = self._values.get("service_level_objective_arn")
        assert result is not None, "Required property 'service_level_objective_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ServiceLevelObjectiveReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "DiscoveryReference",
    "GroupingConfigurationReference",
    "IDiscoveryRef",
    "IGroupingConfigurationRef",
    "IInstrumentationConfigRef",
    "IServiceLevelObjectiveRef",
    "InstrumentationConfigReference",
    "ServiceLevelObjectiveReference",
]

publication.publish()

def _typecheckingstub__d112322af801022df3ed7ef5219c298595cb73261017876bd6694b76ab8779e7(
    *,
    account_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__63cfc8e32ddc4fa983bee8463cd6da319f6fe3561d33da2f7e1d761b2b201fc9(
    *,
    account_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d3cc9d8c4a1181b4392489dc4c126f125e83cd446e8fafaf12f50913d7e506bb(
    *,
    environment: builtins.str,
    instrumentation_config_arn: builtins.str,
    instrumentation_type: builtins.str,
    location_hash: builtins.str,
    service: builtins.str,
    signal_type: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c2e32f6fff740d39f1d435dbac6302f0703af42f33b9a51669c9841041bb9140(
    *,
    service_level_objective_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IDiscoveryRef, IGroupingConfigurationRef, IInstrumentationConfigRef, IServiceLevelObjectiveRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
