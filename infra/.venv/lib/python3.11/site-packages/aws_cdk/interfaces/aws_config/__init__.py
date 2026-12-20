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
    jsii_type="aws-cdk-lib.interfaces.aws_config.AggregationAuthorizationReference",
    jsii_struct_bases=[],
    name_mapping={
        "aggregation_authorization_arn": "aggregationAuthorizationArn",
        "authorized_account_id": "authorizedAccountId",
        "authorized_aws_region": "authorizedAwsRegion",
    },
)
class AggregationAuthorizationReference:
    def __init__(
        self,
        *,
        aggregation_authorization_arn: builtins.str,
        authorized_account_id: builtins.str,
        authorized_aws_region: builtins.str,
    ) -> None:
        '''A reference to a AggregationAuthorization resource.

        :param aggregation_authorization_arn: The ARN of the AggregationAuthorization resource.
        :param authorized_account_id: The AuthorizedAccountId of the AggregationAuthorization resource.
        :param authorized_aws_region: The AuthorizedAwsRegion of the AggregationAuthorization resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            aggregation_authorization_reference = interfaces_config.AggregationAuthorizationReference(
                aggregation_authorization_arn="aggregationAuthorizationArn",
                authorized_account_id="authorizedAccountId",
                authorized_aws_region="authorizedAwsRegion"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f475612b63168745aeaf0d7324ecb1c67eeb25f65b3d360fecc77d49f8706e41)
            check_type(argname="argument aggregation_authorization_arn", value=aggregation_authorization_arn, expected_type=type_hints["aggregation_authorization_arn"])
            check_type(argname="argument authorized_account_id", value=authorized_account_id, expected_type=type_hints["authorized_account_id"])
            check_type(argname="argument authorized_aws_region", value=authorized_aws_region, expected_type=type_hints["authorized_aws_region"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "aggregation_authorization_arn": aggregation_authorization_arn,
            "authorized_account_id": authorized_account_id,
            "authorized_aws_region": authorized_aws_region,
        }

    @builtins.property
    def aggregation_authorization_arn(self) -> builtins.str:
        '''The ARN of the AggregationAuthorization resource.'''
        result = self._values.get("aggregation_authorization_arn")
        assert result is not None, "Required property 'aggregation_authorization_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def authorized_account_id(self) -> builtins.str:
        '''The AuthorizedAccountId of the AggregationAuthorization resource.'''
        result = self._values.get("authorized_account_id")
        assert result is not None, "Required property 'authorized_account_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def authorized_aws_region(self) -> builtins.str:
        '''The AuthorizedAwsRegion of the AggregationAuthorization resource.'''
        result = self._values.get("authorized_aws_region")
        assert result is not None, "Required property 'authorized_aws_region' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AggregationAuthorizationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.ConfigRuleReference",
    jsii_struct_bases=[],
    name_mapping={
        "config_rule_arn": "configRuleArn",
        "config_rule_name": "configRuleName",
    },
)
class ConfigRuleReference:
    def __init__(
        self,
        *,
        config_rule_arn: builtins.str,
        config_rule_name: builtins.str,
    ) -> None:
        '''A reference to a ConfigRule resource.

        :param config_rule_arn: The ARN of the ConfigRule resource.
        :param config_rule_name: The ConfigRuleName of the ConfigRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            config_rule_reference = interfaces_config.ConfigRuleReference(
                config_rule_arn="configRuleArn",
                config_rule_name="configRuleName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e7bcc26b81961a1ca16b6a6b27418661f3859ae5eee0d9c655d69641ad34ebe0)
            check_type(argname="argument config_rule_arn", value=config_rule_arn, expected_type=type_hints["config_rule_arn"])
            check_type(argname="argument config_rule_name", value=config_rule_name, expected_type=type_hints["config_rule_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "config_rule_arn": config_rule_arn,
            "config_rule_name": config_rule_name,
        }

    @builtins.property
    def config_rule_arn(self) -> builtins.str:
        '''The ARN of the ConfigRule resource.'''
        result = self._values.get("config_rule_arn")
        assert result is not None, "Required property 'config_rule_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def config_rule_name(self) -> builtins.str:
        '''The ConfigRuleName of the ConfigRule resource.'''
        result = self._values.get("config_rule_name")
        assert result is not None, "Required property 'config_rule_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.ConfigurationAggregatorReference",
    jsii_struct_bases=[],
    name_mapping={
        "configuration_aggregator_arn": "configurationAggregatorArn",
        "configuration_aggregator_name": "configurationAggregatorName",
    },
)
class ConfigurationAggregatorReference:
    def __init__(
        self,
        *,
        configuration_aggregator_arn: builtins.str,
        configuration_aggregator_name: builtins.str,
    ) -> None:
        '''A reference to a ConfigurationAggregator resource.

        :param configuration_aggregator_arn: The ARN of the ConfigurationAggregator resource.
        :param configuration_aggregator_name: The ConfigurationAggregatorName of the ConfigurationAggregator resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            configuration_aggregator_reference = interfaces_config.ConfigurationAggregatorReference(
                configuration_aggregator_arn="configurationAggregatorArn",
                configuration_aggregator_name="configurationAggregatorName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b4857da1b529671a1a7c545b945a1d22a77f03b0a279d1e47b82b9ac7cde5c7d)
            check_type(argname="argument configuration_aggregator_arn", value=configuration_aggregator_arn, expected_type=type_hints["configuration_aggregator_arn"])
            check_type(argname="argument configuration_aggregator_name", value=configuration_aggregator_name, expected_type=type_hints["configuration_aggregator_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "configuration_aggregator_arn": configuration_aggregator_arn,
            "configuration_aggregator_name": configuration_aggregator_name,
        }

    @builtins.property
    def configuration_aggregator_arn(self) -> builtins.str:
        '''The ARN of the ConfigurationAggregator resource.'''
        result = self._values.get("configuration_aggregator_arn")
        assert result is not None, "Required property 'configuration_aggregator_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def configuration_aggregator_name(self) -> builtins.str:
        '''The ConfigurationAggregatorName of the ConfigurationAggregator resource.'''
        result = self._values.get("configuration_aggregator_name")
        assert result is not None, "Required property 'configuration_aggregator_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigurationAggregatorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.ConfigurationRecorderReference",
    jsii_struct_bases=[],
    name_mapping={"configuration_recorder_name": "configurationRecorderName"},
)
class ConfigurationRecorderReference:
    def __init__(self, *, configuration_recorder_name: builtins.str) -> None:
        '''A reference to a ConfigurationRecorder resource.

        :param configuration_recorder_name: The Name of the ConfigurationRecorder resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            configuration_recorder_reference = interfaces_config.ConfigurationRecorderReference(
                configuration_recorder_name="configurationRecorderName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__63416909aacc16f4b663be48b88e6851d224326d56dfd0b80c8619fd734ddf59)
            check_type(argname="argument configuration_recorder_name", value=configuration_recorder_name, expected_type=type_hints["configuration_recorder_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "configuration_recorder_name": configuration_recorder_name,
        }

    @builtins.property
    def configuration_recorder_name(self) -> builtins.str:
        '''The Name of the ConfigurationRecorder resource.'''
        result = self._values.get("configuration_recorder_name")
        assert result is not None, "Required property 'configuration_recorder_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigurationRecorderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.ConformancePackReference",
    jsii_struct_bases=[],
    name_mapping={
        "conformance_pack_arn": "conformancePackArn",
        "conformance_pack_name": "conformancePackName",
    },
)
class ConformancePackReference:
    def __init__(
        self,
        *,
        conformance_pack_arn: builtins.str,
        conformance_pack_name: builtins.str,
    ) -> None:
        '''A reference to a ConformancePack resource.

        :param conformance_pack_arn: The ARN of the ConformancePack resource.
        :param conformance_pack_name: The ConformancePackName of the ConformancePack resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            conformance_pack_reference = interfaces_config.ConformancePackReference(
                conformance_pack_arn="conformancePackArn",
                conformance_pack_name="conformancePackName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3d9ef7123d37db2269e5cdf462a02624d8d1913289786ec44f2e6bdf362833de)
            check_type(argname="argument conformance_pack_arn", value=conformance_pack_arn, expected_type=type_hints["conformance_pack_arn"])
            check_type(argname="argument conformance_pack_name", value=conformance_pack_name, expected_type=type_hints["conformance_pack_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "conformance_pack_arn": conformance_pack_arn,
            "conformance_pack_name": conformance_pack_name,
        }

    @builtins.property
    def conformance_pack_arn(self) -> builtins.str:
        '''The ARN of the ConformancePack resource.'''
        result = self._values.get("conformance_pack_arn")
        assert result is not None, "Required property 'conformance_pack_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def conformance_pack_name(self) -> builtins.str:
        '''The ConformancePackName of the ConformancePack resource.'''
        result = self._values.get("conformance_pack_name")
        assert result is not None, "Required property 'conformance_pack_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConformancePackReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.ConnectorReference",
    jsii_struct_bases=[],
    name_mapping={"connector_arn": "connectorArn"},
)
class ConnectorReference:
    def __init__(self, *, connector_arn: builtins.str) -> None:
        '''A reference to a Connector resource.

        :param connector_arn: The Arn of the Connector resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            connector_reference = interfaces_config.ConnectorReference(
                connector_arn="connectorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8783b174b3cfb1a3e14858e0d757bd09a04da610058c3f99a1113ffe669b46db)
            check_type(argname="argument connector_arn", value=connector_arn, expected_type=type_hints["connector_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "connector_arn": connector_arn,
        }

    @builtins.property
    def connector_arn(self) -> builtins.str:
        '''The Arn of the Connector resource.'''
        result = self._values.get("connector_arn")
        assert result is not None, "Required property 'connector_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConnectorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.DeliveryChannelReference",
    jsii_struct_bases=[],
    name_mapping={"delivery_channel_name": "deliveryChannelName"},
)
class DeliveryChannelReference:
    def __init__(self, *, delivery_channel_name: builtins.str) -> None:
        '''A reference to a DeliveryChannel resource.

        :param delivery_channel_name: The Name of the DeliveryChannel resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            delivery_channel_reference = interfaces_config.DeliveryChannelReference(
                delivery_channel_name="deliveryChannelName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__472166aca23b37c534f827dac5b5eac75427b1c455eacd9bbddb8e1b3b7dc081)
            check_type(argname="argument delivery_channel_name", value=delivery_channel_name, expected_type=type_hints["delivery_channel_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "delivery_channel_name": delivery_channel_name,
        }

    @builtins.property
    def delivery_channel_name(self) -> builtins.str:
        '''The Name of the DeliveryChannel resource.'''
        result = self._values.get("delivery_channel_name")
        assert result is not None, "Required property 'delivery_channel_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeliveryChannelReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IAggregationAuthorizationRef"
)
class IAggregationAuthorizationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AggregationAuthorization.'''

    @builtins.property
    @jsii.member(jsii_name="aggregationAuthorizationRef")
    def aggregation_authorization_ref(self) -> "AggregationAuthorizationReference":
        '''A reference to a AggregationAuthorization resource.'''
        ...


class _IAggregationAuthorizationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AggregationAuthorization.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IAggregationAuthorizationRef"

    @builtins.property
    @jsii.member(jsii_name="aggregationAuthorizationRef")
    def aggregation_authorization_ref(self) -> "AggregationAuthorizationReference":
        '''A reference to a AggregationAuthorization resource.'''
        return typing.cast("AggregationAuthorizationReference", jsii.get(self, "aggregationAuthorizationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAggregationAuthorizationRef).__jsii_proxy_class__ = lambda : _IAggregationAuthorizationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_config.IConfigRuleRef")
class IConfigRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigRule.'''

    @builtins.property
    @jsii.member(jsii_name="configRuleRef")
    def config_rule_ref(self) -> "ConfigRuleReference":
        '''A reference to a ConfigRule resource.'''
        ...


class _IConfigRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IConfigRuleRef"

    @builtins.property
    @jsii.member(jsii_name="configRuleRef")
    def config_rule_ref(self) -> "ConfigRuleReference":
        '''A reference to a ConfigRule resource.'''
        return typing.cast("ConfigRuleReference", jsii.get(self, "configRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigRuleRef).__jsii_proxy_class__ = lambda : _IConfigRuleRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IConfigurationAggregatorRef"
)
class IConfigurationAggregatorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigurationAggregator.'''

    @builtins.property
    @jsii.member(jsii_name="configurationAggregatorRef")
    def configuration_aggregator_ref(self) -> "ConfigurationAggregatorReference":
        '''A reference to a ConfigurationAggregator resource.'''
        ...


class _IConfigurationAggregatorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigurationAggregator.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IConfigurationAggregatorRef"

    @builtins.property
    @jsii.member(jsii_name="configurationAggregatorRef")
    def configuration_aggregator_ref(self) -> "ConfigurationAggregatorReference":
        '''A reference to a ConfigurationAggregator resource.'''
        return typing.cast("ConfigurationAggregatorReference", jsii.get(self, "configurationAggregatorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigurationAggregatorRef).__jsii_proxy_class__ = lambda : _IConfigurationAggregatorRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IConfigurationRecorderRef"
)
class IConfigurationRecorderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigurationRecorder.'''

    @builtins.property
    @jsii.member(jsii_name="configurationRecorderRef")
    def configuration_recorder_ref(self) -> "ConfigurationRecorderReference":
        '''A reference to a ConfigurationRecorder resource.'''
        ...


class _IConfigurationRecorderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigurationRecorder.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IConfigurationRecorderRef"

    @builtins.property
    @jsii.member(jsii_name="configurationRecorderRef")
    def configuration_recorder_ref(self) -> "ConfigurationRecorderReference":
        '''A reference to a ConfigurationRecorder resource.'''
        return typing.cast("ConfigurationRecorderReference", jsii.get(self, "configurationRecorderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigurationRecorderRef).__jsii_proxy_class__ = lambda : _IConfigurationRecorderRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_config.IConformancePackRef")
class IConformancePackRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConformancePack.'''

    @builtins.property
    @jsii.member(jsii_name="conformancePackRef")
    def conformance_pack_ref(self) -> "ConformancePackReference":
        '''A reference to a ConformancePack resource.'''
        ...


class _IConformancePackRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConformancePack.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IConformancePackRef"

    @builtins.property
    @jsii.member(jsii_name="conformancePackRef")
    def conformance_pack_ref(self) -> "ConformancePackReference":
        '''A reference to a ConformancePack resource.'''
        return typing.cast("ConformancePackReference", jsii.get(self, "conformancePackRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConformancePackRef).__jsii_proxy_class__ = lambda : _IConformancePackRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_config.IConnectorRef")
class IConnectorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Connector.'''

    @builtins.property
    @jsii.member(jsii_name="connectorRef")
    def connector_ref(self) -> "ConnectorReference":
        '''A reference to a Connector resource.'''
        ...


class _IConnectorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Connector.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IConnectorRef"

    @builtins.property
    @jsii.member(jsii_name="connectorRef")
    def connector_ref(self) -> "ConnectorReference":
        '''A reference to a Connector resource.'''
        return typing.cast("ConnectorReference", jsii.get(self, "connectorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConnectorRef).__jsii_proxy_class__ = lambda : _IConnectorRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_config.IDeliveryChannelRef")
class IDeliveryChannelRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DeliveryChannel.'''

    @builtins.property
    @jsii.member(jsii_name="deliveryChannelRef")
    def delivery_channel_ref(self) -> "DeliveryChannelReference":
        '''A reference to a DeliveryChannel resource.'''
        ...


class _IDeliveryChannelRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DeliveryChannel.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IDeliveryChannelRef"

    @builtins.property
    @jsii.member(jsii_name="deliveryChannelRef")
    def delivery_channel_ref(self) -> "DeliveryChannelReference":
        '''A reference to a DeliveryChannel resource.'''
        return typing.cast("DeliveryChannelReference", jsii.get(self, "deliveryChannelRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeliveryChannelRef).__jsii_proxy_class__ = lambda : _IDeliveryChannelRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IOrganizationConfigRuleRef"
)
class IOrganizationConfigRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OrganizationConfigRule.'''

    @builtins.property
    @jsii.member(jsii_name="organizationConfigRuleRef")
    def organization_config_rule_ref(self) -> "OrganizationConfigRuleReference":
        '''A reference to a OrganizationConfigRule resource.'''
        ...


class _IOrganizationConfigRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OrganizationConfigRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IOrganizationConfigRuleRef"

    @builtins.property
    @jsii.member(jsii_name="organizationConfigRuleRef")
    def organization_config_rule_ref(self) -> "OrganizationConfigRuleReference":
        '''A reference to a OrganizationConfigRule resource.'''
        return typing.cast("OrganizationConfigRuleReference", jsii.get(self, "organizationConfigRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOrganizationConfigRuleRef).__jsii_proxy_class__ = lambda : _IOrganizationConfigRuleRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IOrganizationConformancePackRef"
)
class IOrganizationConformancePackRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OrganizationConformancePack.'''

    @builtins.property
    @jsii.member(jsii_name="organizationConformancePackRef")
    def organization_conformance_pack_ref(
        self,
    ) -> "OrganizationConformancePackReference":
        '''A reference to a OrganizationConformancePack resource.'''
        ...


class _IOrganizationConformancePackRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OrganizationConformancePack.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IOrganizationConformancePackRef"

    @builtins.property
    @jsii.member(jsii_name="organizationConformancePackRef")
    def organization_conformance_pack_ref(
        self,
    ) -> "OrganizationConformancePackReference":
        '''A reference to a OrganizationConformancePack resource.'''
        return typing.cast("OrganizationConformancePackReference", jsii.get(self, "organizationConformancePackRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOrganizationConformancePackRef).__jsii_proxy_class__ = lambda : _IOrganizationConformancePackRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_config.IRemediationConfigurationRef"
)
class IRemediationConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RemediationConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="remediationConfigurationRef")
    def remediation_configuration_ref(self) -> "RemediationConfigurationReference":
        '''A reference to a RemediationConfiguration resource.'''
        ...


class _IRemediationConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RemediationConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IRemediationConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="remediationConfigurationRef")
    def remediation_configuration_ref(self) -> "RemediationConfigurationReference":
        '''A reference to a RemediationConfiguration resource.'''
        return typing.cast("RemediationConfigurationReference", jsii.get(self, "remediationConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRemediationConfigurationRef).__jsii_proxy_class__ = lambda : _IRemediationConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_config.IStoredQueryRef")
class IStoredQueryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a StoredQuery.'''

    @builtins.property
    @jsii.member(jsii_name="storedQueryRef")
    def stored_query_ref(self) -> "StoredQueryReference":
        '''A reference to a StoredQuery resource.'''
        ...


class _IStoredQueryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a StoredQuery.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_config.IStoredQueryRef"

    @builtins.property
    @jsii.member(jsii_name="storedQueryRef")
    def stored_query_ref(self) -> "StoredQueryReference":
        '''A reference to a StoredQuery resource.'''
        return typing.cast("StoredQueryReference", jsii.get(self, "storedQueryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStoredQueryRef).__jsii_proxy_class__ = lambda : _IStoredQueryRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.OrganizationConfigRuleReference",
    jsii_struct_bases=[],
    name_mapping={
        "organization_config_rule_arn": "organizationConfigRuleArn",
        "organization_config_rule_name": "organizationConfigRuleName",
    },
)
class OrganizationConfigRuleReference:
    def __init__(
        self,
        *,
        organization_config_rule_arn: builtins.str,
        organization_config_rule_name: builtins.str,
    ) -> None:
        '''A reference to a OrganizationConfigRule resource.

        :param organization_config_rule_arn: The ARN of the OrganizationConfigRule resource.
        :param organization_config_rule_name: The OrganizationConfigRuleName of the OrganizationConfigRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            organization_config_rule_reference = interfaces_config.OrganizationConfigRuleReference(
                organization_config_rule_arn="organizationConfigRuleArn",
                organization_config_rule_name="organizationConfigRuleName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cb822d1d5dc6ff37fc69eed1ccccc256efb622e5273788e4c1abbf28a9278368)
            check_type(argname="argument organization_config_rule_arn", value=organization_config_rule_arn, expected_type=type_hints["organization_config_rule_arn"])
            check_type(argname="argument organization_config_rule_name", value=organization_config_rule_name, expected_type=type_hints["organization_config_rule_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "organization_config_rule_arn": organization_config_rule_arn,
            "organization_config_rule_name": organization_config_rule_name,
        }

    @builtins.property
    def organization_config_rule_arn(self) -> builtins.str:
        '''The ARN of the OrganizationConfigRule resource.'''
        result = self._values.get("organization_config_rule_arn")
        assert result is not None, "Required property 'organization_config_rule_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def organization_config_rule_name(self) -> builtins.str:
        '''The OrganizationConfigRuleName of the OrganizationConfigRule resource.'''
        result = self._values.get("organization_config_rule_name")
        assert result is not None, "Required property 'organization_config_rule_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OrganizationConfigRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.OrganizationConformancePackReference",
    jsii_struct_bases=[],
    name_mapping={
        "organization_conformance_pack_arn": "organizationConformancePackArn",
        "organization_conformance_pack_name": "organizationConformancePackName",
    },
)
class OrganizationConformancePackReference:
    def __init__(
        self,
        *,
        organization_conformance_pack_arn: builtins.str,
        organization_conformance_pack_name: builtins.str,
    ) -> None:
        '''A reference to a OrganizationConformancePack resource.

        :param organization_conformance_pack_arn: The ARN of the OrganizationConformancePack resource.
        :param organization_conformance_pack_name: The OrganizationConformancePackName of the OrganizationConformancePack resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            organization_conformance_pack_reference = interfaces_config.OrganizationConformancePackReference(
                organization_conformance_pack_arn="organizationConformancePackArn",
                organization_conformance_pack_name="organizationConformancePackName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5daef4318559c53f3db81583c1922e04cf23be4f5e212436f0518974f39373fa)
            check_type(argname="argument organization_conformance_pack_arn", value=organization_conformance_pack_arn, expected_type=type_hints["organization_conformance_pack_arn"])
            check_type(argname="argument organization_conformance_pack_name", value=organization_conformance_pack_name, expected_type=type_hints["organization_conformance_pack_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "organization_conformance_pack_arn": organization_conformance_pack_arn,
            "organization_conformance_pack_name": organization_conformance_pack_name,
        }

    @builtins.property
    def organization_conformance_pack_arn(self) -> builtins.str:
        '''The ARN of the OrganizationConformancePack resource.'''
        result = self._values.get("organization_conformance_pack_arn")
        assert result is not None, "Required property 'organization_conformance_pack_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def organization_conformance_pack_name(self) -> builtins.str:
        '''The OrganizationConformancePackName of the OrganizationConformancePack resource.'''
        result = self._values.get("organization_conformance_pack_name")
        assert result is not None, "Required property 'organization_conformance_pack_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OrganizationConformancePackReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.RemediationConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"config_rule_name": "configRuleName"},
)
class RemediationConfigurationReference:
    def __init__(self, *, config_rule_name: builtins.str) -> None:
        '''A reference to a RemediationConfiguration resource.

        :param config_rule_name: The ConfigRuleName of the RemediationConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            remediation_configuration_reference = interfaces_config.RemediationConfigurationReference(
                config_rule_name="configRuleName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3aa8b82b87534836247bd222bc3affa2d1dbc927e8eef996b059f116a6d32def)
            check_type(argname="argument config_rule_name", value=config_rule_name, expected_type=type_hints["config_rule_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "config_rule_name": config_rule_name,
        }

    @builtins.property
    def config_rule_name(self) -> builtins.str:
        '''The ConfigRuleName of the RemediationConfiguration resource.'''
        result = self._values.get("config_rule_name")
        assert result is not None, "Required property 'config_rule_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RemediationConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_config.StoredQueryReference",
    jsii_struct_bases=[],
    name_mapping={"query_name": "queryName"},
)
class StoredQueryReference:
    def __init__(self, *, query_name: builtins.str) -> None:
        '''A reference to a StoredQuery resource.

        :param query_name: The QueryName of the StoredQuery resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_config as interfaces_config
            
            stored_query_reference = interfaces_config.StoredQueryReference(
                query_name="queryName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c93366677a5cf67294d183ffdb934354d0e522169238280163adf19f524e71af)
            check_type(argname="argument query_name", value=query_name, expected_type=type_hints["query_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "query_name": query_name,
        }

    @builtins.property
    def query_name(self) -> builtins.str:
        '''The QueryName of the StoredQuery resource.'''
        result = self._values.get("query_name")
        assert result is not None, "Required property 'query_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StoredQueryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AggregationAuthorizationReference",
    "ConfigRuleReference",
    "ConfigurationAggregatorReference",
    "ConfigurationRecorderReference",
    "ConformancePackReference",
    "ConnectorReference",
    "DeliveryChannelReference",
    "IAggregationAuthorizationRef",
    "IConfigRuleRef",
    "IConfigurationAggregatorRef",
    "IConfigurationRecorderRef",
    "IConformancePackRef",
    "IConnectorRef",
    "IDeliveryChannelRef",
    "IOrganizationConfigRuleRef",
    "IOrganizationConformancePackRef",
    "IRemediationConfigurationRef",
    "IStoredQueryRef",
    "OrganizationConfigRuleReference",
    "OrganizationConformancePackReference",
    "RemediationConfigurationReference",
    "StoredQueryReference",
]

publication.publish()

def _typecheckingstub__f475612b63168745aeaf0d7324ecb1c67eeb25f65b3d360fecc77d49f8706e41(
    *,
    aggregation_authorization_arn: builtins.str,
    authorized_account_id: builtins.str,
    authorized_aws_region: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e7bcc26b81961a1ca16b6a6b27418661f3859ae5eee0d9c655d69641ad34ebe0(
    *,
    config_rule_arn: builtins.str,
    config_rule_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b4857da1b529671a1a7c545b945a1d22a77f03b0a279d1e47b82b9ac7cde5c7d(
    *,
    configuration_aggregator_arn: builtins.str,
    configuration_aggregator_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__63416909aacc16f4b663be48b88e6851d224326d56dfd0b80c8619fd734ddf59(
    *,
    configuration_recorder_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3d9ef7123d37db2269e5cdf462a02624d8d1913289786ec44f2e6bdf362833de(
    *,
    conformance_pack_arn: builtins.str,
    conformance_pack_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8783b174b3cfb1a3e14858e0d757bd09a04da610058c3f99a1113ffe669b46db(
    *,
    connector_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__472166aca23b37c534f827dac5b5eac75427b1c455eacd9bbddb8e1b3b7dc081(
    *,
    delivery_channel_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cb822d1d5dc6ff37fc69eed1ccccc256efb622e5273788e4c1abbf28a9278368(
    *,
    organization_config_rule_arn: builtins.str,
    organization_config_rule_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5daef4318559c53f3db81583c1922e04cf23be4f5e212436f0518974f39373fa(
    *,
    organization_conformance_pack_arn: builtins.str,
    organization_conformance_pack_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3aa8b82b87534836247bd222bc3affa2d1dbc927e8eef996b059f116a6d32def(
    *,
    config_rule_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c93366677a5cf67294d183ffdb934354d0e522169238280163adf19f524e71af(
    *,
    query_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAggregationAuthorizationRef, IConfigRuleRef, IConfigurationAggregatorRef, IConfigurationRecorderRef, IConformancePackRef, IConnectorRef, IDeliveryChannelRef, IOrganizationConfigRuleRef, IOrganizationConformancePackRef, IRemediationConfigurationRef, IStoredQueryRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
