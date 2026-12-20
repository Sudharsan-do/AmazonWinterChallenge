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
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AccessGrantReference",
    jsii_struct_bases=[],
    name_mapping={"access_grant_arn": "accessGrantArn"},
)
class AccessGrantReference:
    def __init__(self, *, access_grant_arn: builtins.str) -> None:
        '''A reference to a AccessGrant resource.

        :param access_grant_arn: The Arn of the AccessGrant resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            access_grant_reference = interfaces_cloudwatch.AccessGrantReference(
                access_grant_arn="accessGrantArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e07ec82757189cb7cce2ead671e43988de4f1345ea7c2a25a638260a917655fd)
            check_type(argname="argument access_grant_arn", value=access_grant_arn, expected_type=type_hints["access_grant_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "access_grant_arn": access_grant_arn,
        }

    @builtins.property
    def access_grant_arn(self) -> builtins.str:
        '''The Arn of the AccessGrant resource.'''
        result = self._values.get("access_grant_arn")
        assert result is not None, "Required property 'access_grant_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AccessGrantReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AccessProfileReference",
    jsii_struct_bases=[],
    name_mapping={
        "access_profile_arn": "accessProfileArn",
        "profile_id": "profileId",
        "space_id": "spaceId",
    },
)
class AccessProfileReference:
    def __init__(
        self,
        *,
        access_profile_arn: builtins.str,
        profile_id: builtins.str,
        space_id: builtins.str,
    ) -> None:
        '''A reference to a AccessProfile resource.

        :param access_profile_arn: The ARN of the AccessProfile resource.
        :param profile_id: The ProfileId of the AccessProfile resource.
        :param space_id: The SpaceId of the AccessProfile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            access_profile_reference = interfaces_cloudwatch.AccessProfileReference(
                access_profile_arn="accessProfileArn",
                profile_id="profileId",
                space_id="spaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5640b91b6854e49160edd74bfc6c0aaa620e11892bab0fe00ba5e1b676ae94e9)
            check_type(argname="argument access_profile_arn", value=access_profile_arn, expected_type=type_hints["access_profile_arn"])
            check_type(argname="argument profile_id", value=profile_id, expected_type=type_hints["profile_id"])
            check_type(argname="argument space_id", value=space_id, expected_type=type_hints["space_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "access_profile_arn": access_profile_arn,
            "profile_id": profile_id,
            "space_id": space_id,
        }

    @builtins.property
    def access_profile_arn(self) -> builtins.str:
        '''The ARN of the AccessProfile resource.'''
        result = self._values.get("access_profile_arn")
        assert result is not None, "Required property 'access_profile_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def profile_id(self) -> builtins.str:
        '''The ProfileId of the AccessProfile resource.'''
        result = self._values.get("profile_id")
        assert result is not None, "Required property 'profile_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def space_id(self) -> builtins.str:
        '''The SpaceId of the AccessProfile resource.'''
        result = self._values.get("space_id")
        assert result is not None, "Required property 'space_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AccessProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AlarmMuteRuleReference",
    jsii_struct_bases=[],
    name_mapping={"alarm_mute_rule_arn": "alarmMuteRuleArn"},
)
class AlarmMuteRuleReference:
    def __init__(self, *, alarm_mute_rule_arn: builtins.str) -> None:
        '''A reference to a AlarmMuteRule resource.

        :param alarm_mute_rule_arn: The Arn of the AlarmMuteRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            alarm_mute_rule_reference = interfaces_cloudwatch.AlarmMuteRuleReference(
                alarm_mute_rule_arn="alarmMuteRuleArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3a96a894c3e3ce3a85ad1fdae64962a99174f720bb052efd2e1096d6fde57c59)
            check_type(argname="argument alarm_mute_rule_arn", value=alarm_mute_rule_arn, expected_type=type_hints["alarm_mute_rule_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alarm_mute_rule_arn": alarm_mute_rule_arn,
        }

    @builtins.property
    def alarm_mute_rule_arn(self) -> builtins.str:
        '''The Arn of the AlarmMuteRule resource.'''
        result = self._values.get("alarm_mute_rule_arn")
        assert result is not None, "Required property 'alarm_mute_rule_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AlarmMuteRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AlarmReference",
    jsii_struct_bases=[],
    name_mapping={"alarm_arn": "alarmArn", "alarm_name": "alarmName"},
)
class AlarmReference:
    def __init__(self, *, alarm_arn: builtins.str, alarm_name: builtins.str) -> None:
        '''A reference to a Alarm resource.

        :param alarm_arn: The ARN of the Alarm resource.
        :param alarm_name: The AlarmName of the Alarm resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            alarm_reference = interfaces_cloudwatch.AlarmReference(
                alarm_arn="alarmArn",
                alarm_name="alarmName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a217ba13c11edc5835368167ddbaa01cba65af05c8b67482c46acd94b5fc5758)
            check_type(argname="argument alarm_arn", value=alarm_arn, expected_type=type_hints["alarm_arn"])
            check_type(argname="argument alarm_name", value=alarm_name, expected_type=type_hints["alarm_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alarm_arn": alarm_arn,
            "alarm_name": alarm_name,
        }

    @builtins.property
    def alarm_arn(self) -> builtins.str:
        '''The ARN of the Alarm resource.'''
        result = self._values.get("alarm_arn")
        assert result is not None, "Required property 'alarm_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def alarm_name(self) -> builtins.str:
        '''The AlarmName of the Alarm resource.'''
        result = self._values.get("alarm_name")
        assert result is not None, "Required property 'alarm_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AlarmReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AlertReference",
    jsii_struct_bases=[],
    name_mapping={
        "alert_arn": "alertArn",
        "alert_id": "alertId",
        "space_id": "spaceId",
    },
)
class AlertReference:
    def __init__(
        self,
        *,
        alert_arn: builtins.str,
        alert_id: builtins.str,
        space_id: builtins.str,
    ) -> None:
        '''A reference to a Alert resource.

        :param alert_arn: The ARN of the Alert resource.
        :param alert_id: The AlertId of the Alert resource.
        :param space_id: The SpaceId of the Alert resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            alert_reference = interfaces_cloudwatch.AlertReference(
                alert_arn="alertArn",
                alert_id="alertId",
                space_id="spaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e64c21fae1d6b0ea9a74d506be09ffaf22bad8ae3c0c09cf468037a649ef6d20)
            check_type(argname="argument alert_arn", value=alert_arn, expected_type=type_hints["alert_arn"])
            check_type(argname="argument alert_id", value=alert_id, expected_type=type_hints["alert_id"])
            check_type(argname="argument space_id", value=space_id, expected_type=type_hints["space_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alert_arn": alert_arn,
            "alert_id": alert_id,
            "space_id": space_id,
        }

    @builtins.property
    def alert_arn(self) -> builtins.str:
        '''The ARN of the Alert resource.'''
        result = self._values.get("alert_arn")
        assert result is not None, "Required property 'alert_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def alert_id(self) -> builtins.str:
        '''The AlertId of the Alert resource.'''
        result = self._values.get("alert_id")
        assert result is not None, "Required property 'alert_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def space_id(self) -> builtins.str:
        '''The SpaceId of the Alert resource.'''
        result = self._values.get("space_id")
        assert result is not None, "Required property 'space_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AlertReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.AnomalyDetectorReference",
    jsii_struct_bases=[],
    name_mapping={"anomaly_detector_id": "anomalyDetectorId"},
)
class AnomalyDetectorReference:
    def __init__(self, *, anomaly_detector_id: builtins.str) -> None:
        '''A reference to a AnomalyDetector resource.

        :param anomaly_detector_id: The Id of the AnomalyDetector resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            anomaly_detector_reference = interfaces_cloudwatch.AnomalyDetectorReference(
                anomaly_detector_id="anomalyDetectorId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__08bbcba6a5b09a6a3e92c9b464ff62ea24aa01e023d7db746485a8f8bc579a4d)
            check_type(argname="argument anomaly_detector_id", value=anomaly_detector_id, expected_type=type_hints["anomaly_detector_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "anomaly_detector_id": anomaly_detector_id,
        }

    @builtins.property
    def anomaly_detector_id(self) -> builtins.str:
        '''The Id of the AnomalyDetector resource.'''
        result = self._values.get("anomaly_detector_id")
        assert result is not None, "Required property 'anomaly_detector_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AnomalyDetectorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.CompositeAlarmReference",
    jsii_struct_bases=[],
    name_mapping={
        "alarm_name": "alarmName",
        "composite_alarm_arn": "compositeAlarmArn",
    },
)
class CompositeAlarmReference:
    def __init__(
        self,
        *,
        alarm_name: builtins.str,
        composite_alarm_arn: builtins.str,
    ) -> None:
        '''A reference to a CompositeAlarm resource.

        :param alarm_name: The AlarmName of the CompositeAlarm resource.
        :param composite_alarm_arn: The ARN of the CompositeAlarm resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            composite_alarm_reference = interfaces_cloudwatch.CompositeAlarmReference(
                alarm_name="alarmName",
                composite_alarm_arn="compositeAlarmArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1042889d771e7e4d3b68678612b0204f4e8b84ad00f0672fd7f96a4d3095e8e8)
            check_type(argname="argument alarm_name", value=alarm_name, expected_type=type_hints["alarm_name"])
            check_type(argname="argument composite_alarm_arn", value=composite_alarm_arn, expected_type=type_hints["composite_alarm_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alarm_name": alarm_name,
            "composite_alarm_arn": composite_alarm_arn,
        }

    @builtins.property
    def alarm_name(self) -> builtins.str:
        '''The AlarmName of the CompositeAlarm resource.'''
        result = self._values.get("alarm_name")
        assert result is not None, "Required property 'alarm_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def composite_alarm_arn(self) -> builtins.str:
        '''The ARN of the CompositeAlarm resource.'''
        result = self._values.get("composite_alarm_arn")
        assert result is not None, "Required property 'composite_alarm_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CompositeAlarmReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.DashboardReference",
    jsii_struct_bases=[],
    name_mapping={"dashboard_name": "dashboardName"},
)
class DashboardReference:
    def __init__(self, *, dashboard_name: builtins.str) -> None:
        '''A reference to a Dashboard resource.

        :param dashboard_name: The DashboardName of the Dashboard resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            dashboard_reference = interfaces_cloudwatch.DashboardReference(
                dashboard_name="dashboardName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b8a69e4049e357c44415bff967a5b2a7dd2e87def21cda4b468303b1a5be2771)
            check_type(argname="argument dashboard_name", value=dashboard_name, expected_type=type_hints["dashboard_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "dashboard_name": dashboard_name,
        }

    @builtins.property
    def dashboard_name(self) -> builtins.str:
        '''The DashboardName of the Dashboard resource.'''
        result = self._values.get("dashboard_name")
        assert result is not None, "Required property 'dashboard_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DashboardReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.DomainAccessGrantForOrganizationReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_access_grant_for_organization_arn": "domainAccessGrantForOrganizationArn",
    },
)
class DomainAccessGrantForOrganizationReference:
    def __init__(
        self,
        *,
        domain_access_grant_for_organization_arn: builtins.str,
    ) -> None:
        '''A reference to a DomainAccessGrantForOrganization resource.

        :param domain_access_grant_for_organization_arn: The Arn of the DomainAccessGrantForOrganization resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            domain_access_grant_for_organization_reference = interfaces_cloudwatch.DomainAccessGrantForOrganizationReference(
                domain_access_grant_for_organization_arn="domainAccessGrantForOrganizationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7c4c77552faa32375582b759dbbd2dba56e6f388bddba29667d69fd99143a111)
            check_type(argname="argument domain_access_grant_for_organization_arn", value=domain_access_grant_for_organization_arn, expected_type=type_hints["domain_access_grant_for_organization_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_access_grant_for_organization_arn": domain_access_grant_for_organization_arn,
        }

    @builtins.property
    def domain_access_grant_for_organization_arn(self) -> builtins.str:
        '''The Arn of the DomainAccessGrantForOrganization resource.'''
        result = self._values.get("domain_access_grant_for_organization_arn")
        assert result is not None, "Required property 'domain_access_grant_for_organization_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainAccessGrantForOrganizationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.DomainForOrganizationReference",
    jsii_struct_bases=[],
    name_mapping={"domain_for_organization_arn": "domainForOrganizationArn"},
)
class DomainForOrganizationReference:
    def __init__(self, *, domain_for_organization_arn: builtins.str) -> None:
        '''A reference to a DomainForOrganization resource.

        :param domain_for_organization_arn: The Arn of the DomainForOrganization resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            domain_for_organization_reference = interfaces_cloudwatch.DomainForOrganizationReference(
                domain_for_organization_arn="domainForOrganizationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6ffd86aaf79fc122182457588489eb75226a9bd4eb694c59c6167c79c8b11565)
            check_type(argname="argument domain_for_organization_arn", value=domain_for_organization_arn, expected_type=type_hints["domain_for_organization_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_for_organization_arn": domain_for_organization_arn,
        }

    @builtins.property
    def domain_for_organization_arn(self) -> builtins.str:
        '''The Arn of the DomainForOrganization resource.'''
        result = self._values.get("domain_for_organization_arn")
        assert result is not None, "Required property 'domain_for_organization_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainForOrganizationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.DomainReference",
    jsii_struct_bases=[],
    name_mapping={"domain_arn": "domainArn"},
)
class DomainReference:
    def __init__(self, *, domain_arn: builtins.str) -> None:
        '''A reference to a Domain resource.

        :param domain_arn: The Arn of the Domain resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            domain_reference = interfaces_cloudwatch.DomainReference(
                domain_arn="domainArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c04c0929436cc503237c8d05d4bedb07bdcd958c1e0510fcc0a89b97a1b5f436)
            check_type(argname="argument domain_arn", value=domain_arn, expected_type=type_hints["domain_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_arn": domain_arn,
        }

    @builtins.property
    def domain_arn(self) -> builtins.str:
        '''The Arn of the Domain resource.'''
        result = self._values.get("domain_arn")
        assert result is not None, "Required property 'domain_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ExperimentReference",
    jsii_struct_bases=[],
    name_mapping={"experiment_arn": "experimentArn"},
)
class ExperimentReference:
    def __init__(self, *, experiment_arn: builtins.str) -> None:
        '''A reference to a Experiment resource.

        :param experiment_arn: The Arn of the Experiment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            experiment_reference = interfaces_cloudwatch.ExperimentReference(
                experiment_arn="experimentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fe3834d40c1f3acdc672bcc7c86164ba34b313bbacf04b896d548c764b1ea879)
            check_type(argname="argument experiment_arn", value=experiment_arn, expected_type=type_hints["experiment_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "experiment_arn": experiment_arn,
        }

    @builtins.property
    def experiment_arn(self) -> builtins.str:
        '''The Arn of the Experiment resource.'''
        result = self._values.get("experiment_arn")
        assert result is not None, "Required property 'experiment_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExperimentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAccessGrantRef")
class IAccessGrantRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AccessGrant.'''

    @builtins.property
    @jsii.member(jsii_name="accessGrantRef")
    def access_grant_ref(self) -> "AccessGrantReference":
        '''A reference to a AccessGrant resource.'''
        ...


class _IAccessGrantRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AccessGrant.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAccessGrantRef"

    @builtins.property
    @jsii.member(jsii_name="accessGrantRef")
    def access_grant_ref(self) -> "AccessGrantReference":
        '''A reference to a AccessGrant resource.'''
        return typing.cast("AccessGrantReference", jsii.get(self, "accessGrantRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAccessGrantRef).__jsii_proxy_class__ = lambda : _IAccessGrantRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAccessProfileRef")
class IAccessProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AccessProfile.'''

    @builtins.property
    @jsii.member(jsii_name="accessProfileRef")
    def access_profile_ref(self) -> "AccessProfileReference":
        '''A reference to a AccessProfile resource.'''
        ...


class _IAccessProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AccessProfile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAccessProfileRef"

    @builtins.property
    @jsii.member(jsii_name="accessProfileRef")
    def access_profile_ref(self) -> "AccessProfileReference":
        '''A reference to a AccessProfile resource.'''
        return typing.cast("AccessProfileReference", jsii.get(self, "accessProfileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAccessProfileRef).__jsii_proxy_class__ = lambda : _IAccessProfileRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAlarmMuteRuleRef")
class IAlarmMuteRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AlarmMuteRule.'''

    @builtins.property
    @jsii.member(jsii_name="alarmMuteRuleRef")
    def alarm_mute_rule_ref(self) -> "AlarmMuteRuleReference":
        '''A reference to a AlarmMuteRule resource.'''
        ...


class _IAlarmMuteRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AlarmMuteRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAlarmMuteRuleRef"

    @builtins.property
    @jsii.member(jsii_name="alarmMuteRuleRef")
    def alarm_mute_rule_ref(self) -> "AlarmMuteRuleReference":
        '''A reference to a AlarmMuteRule resource.'''
        return typing.cast("AlarmMuteRuleReference", jsii.get(self, "alarmMuteRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAlarmMuteRuleRef).__jsii_proxy_class__ = lambda : _IAlarmMuteRuleRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAlarmRef")
class IAlarmRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Alarm.'''

    @builtins.property
    @jsii.member(jsii_name="alarmRef")
    def alarm_ref(self) -> "AlarmReference":
        '''A reference to a Alarm resource.'''
        ...


class _IAlarmRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Alarm.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAlarmRef"

    @builtins.property
    @jsii.member(jsii_name="alarmRef")
    def alarm_ref(self) -> "AlarmReference":
        '''A reference to a Alarm resource.'''
        return typing.cast("AlarmReference", jsii.get(self, "alarmRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAlarmRef).__jsii_proxy_class__ = lambda : _IAlarmRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAlertRef")
class IAlertRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Alert.'''

    @builtins.property
    @jsii.member(jsii_name="alertRef")
    def alert_ref(self) -> "AlertReference":
        '''A reference to a Alert resource.'''
        ...


class _IAlertRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Alert.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAlertRef"

    @builtins.property
    @jsii.member(jsii_name="alertRef")
    def alert_ref(self) -> "AlertReference":
        '''A reference to a Alert resource.'''
        return typing.cast("AlertReference", jsii.get(self, "alertRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAlertRef).__jsii_proxy_class__ = lambda : _IAlertRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IAnomalyDetectorRef")
class IAnomalyDetectorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AnomalyDetector.'''

    @builtins.property
    @jsii.member(jsii_name="anomalyDetectorRef")
    def anomaly_detector_ref(self) -> "AnomalyDetectorReference":
        '''A reference to a AnomalyDetector resource.'''
        ...


class _IAnomalyDetectorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AnomalyDetector.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IAnomalyDetectorRef"

    @builtins.property
    @jsii.member(jsii_name="anomalyDetectorRef")
    def anomaly_detector_ref(self) -> "AnomalyDetectorReference":
        '''A reference to a AnomalyDetector resource.'''
        return typing.cast("AnomalyDetectorReference", jsii.get(self, "anomalyDetectorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAnomalyDetectorRef).__jsii_proxy_class__ = lambda : _IAnomalyDetectorRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ICompositeAlarmRef")
class ICompositeAlarmRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CompositeAlarm.'''

    @builtins.property
    @jsii.member(jsii_name="compositeAlarmRef")
    def composite_alarm_ref(self) -> "CompositeAlarmReference":
        '''A reference to a CompositeAlarm resource.'''
        ...


class _ICompositeAlarmRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CompositeAlarm.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.ICompositeAlarmRef"

    @builtins.property
    @jsii.member(jsii_name="compositeAlarmRef")
    def composite_alarm_ref(self) -> "CompositeAlarmReference":
        '''A reference to a CompositeAlarm resource.'''
        return typing.cast("CompositeAlarmReference", jsii.get(self, "compositeAlarmRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICompositeAlarmRef).__jsii_proxy_class__ = lambda : _ICompositeAlarmRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IDashboardRef")
class IDashboardRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Dashboard.'''

    @builtins.property
    @jsii.member(jsii_name="dashboardRef")
    def dashboard_ref(self) -> "DashboardReference":
        '''A reference to a Dashboard resource.'''
        ...


class _IDashboardRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Dashboard.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IDashboardRef"

    @builtins.property
    @jsii.member(jsii_name="dashboardRef")
    def dashboard_ref(self) -> "DashboardReference":
        '''A reference to a Dashboard resource.'''
        return typing.cast("DashboardReference", jsii.get(self, "dashboardRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDashboardRef).__jsii_proxy_class__ = lambda : _IDashboardRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IDomainAccessGrantForOrganizationRef"
)
class IDomainAccessGrantForOrganizationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DomainAccessGrantForOrganization.'''

    @builtins.property
    @jsii.member(jsii_name="domainAccessGrantForOrganizationRef")
    def domain_access_grant_for_organization_ref(
        self,
    ) -> "DomainAccessGrantForOrganizationReference":
        '''A reference to a DomainAccessGrantForOrganization resource.'''
        ...


class _IDomainAccessGrantForOrganizationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DomainAccessGrantForOrganization.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IDomainAccessGrantForOrganizationRef"

    @builtins.property
    @jsii.member(jsii_name="domainAccessGrantForOrganizationRef")
    def domain_access_grant_for_organization_ref(
        self,
    ) -> "DomainAccessGrantForOrganizationReference":
        '''A reference to a DomainAccessGrantForOrganization resource.'''
        return typing.cast("DomainAccessGrantForOrganizationReference", jsii.get(self, "domainAccessGrantForOrganizationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainAccessGrantForOrganizationRef).__jsii_proxy_class__ = lambda : _IDomainAccessGrantForOrganizationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IDomainForOrganizationRef"
)
class IDomainForOrganizationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DomainForOrganization.'''

    @builtins.property
    @jsii.member(jsii_name="domainForOrganizationRef")
    def domain_for_organization_ref(self) -> "DomainForOrganizationReference":
        '''A reference to a DomainForOrganization resource.'''
        ...


class _IDomainForOrganizationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DomainForOrganization.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IDomainForOrganizationRef"

    @builtins.property
    @jsii.member(jsii_name="domainForOrganizationRef")
    def domain_for_organization_ref(self) -> "DomainForOrganizationReference":
        '''A reference to a DomainForOrganization resource.'''
        return typing.cast("DomainForOrganizationReference", jsii.get(self, "domainForOrganizationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainForOrganizationRef).__jsii_proxy_class__ = lambda : _IDomainForOrganizationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IDomainRef")
class IDomainRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Domain.'''

    @builtins.property
    @jsii.member(jsii_name="domainRef")
    def domain_ref(self) -> "DomainReference":
        '''A reference to a Domain resource.'''
        ...


class _IDomainRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Domain.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IDomainRef"

    @builtins.property
    @jsii.member(jsii_name="domainRef")
    def domain_ref(self) -> "DomainReference":
        '''A reference to a Domain resource.'''
        return typing.cast("DomainReference", jsii.get(self, "domainRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainRef).__jsii_proxy_class__ = lambda : _IDomainRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IExperimentRef")
class IExperimentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Experiment.'''

    @builtins.property
    @jsii.member(jsii_name="experimentRef")
    def experiment_ref(self) -> "ExperimentReference":
        '''A reference to a Experiment resource.'''
        ...


class _IExperimentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Experiment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IExperimentRef"

    @builtins.property
    @jsii.member(jsii_name="experimentRef")
    def experiment_ref(self) -> "ExperimentReference":
        '''A reference to a Experiment resource.'''
        return typing.cast("ExperimentReference", jsii.get(self, "experimentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExperimentRef).__jsii_proxy_class__ = lambda : _IExperimentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IInsightRuleRef")
class IInsightRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InsightRule.'''

    @builtins.property
    @jsii.member(jsii_name="insightRuleRef")
    def insight_rule_ref(self) -> "InsightRuleReference":
        '''A reference to a InsightRule resource.'''
        ...


class _IInsightRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InsightRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IInsightRuleRef"

    @builtins.property
    @jsii.member(jsii_name="insightRuleRef")
    def insight_rule_ref(self) -> "InsightRuleReference":
        '''A reference to a InsightRule resource.'''
        return typing.cast("InsightRuleReference", jsii.get(self, "insightRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInsightRuleRef).__jsii_proxy_class__ = lambda : _IInsightRuleRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IIntegrationRef")
class IIntegrationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Integration.'''

    @builtins.property
    @jsii.member(jsii_name="integrationRef")
    def integration_ref(self) -> "IntegrationReference":
        '''A reference to a Integration resource.'''
        ...


class _IIntegrationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Integration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IIntegrationRef"

    @builtins.property
    @jsii.member(jsii_name="integrationRef")
    def integration_ref(self) -> "IntegrationReference":
        '''A reference to a Integration resource.'''
        return typing.cast("IntegrationReference", jsii.get(self, "integrationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IIntegrationRef).__jsii_proxy_class__ = lambda : _IIntegrationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ILogAlarmRef")
class ILogAlarmRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LogAlarm.'''

    @builtins.property
    @jsii.member(jsii_name="logAlarmRef")
    def log_alarm_ref(self) -> "LogAlarmReference":
        '''A reference to a LogAlarm resource.'''
        ...


class _ILogAlarmRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LogAlarm.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.ILogAlarmRef"

    @builtins.property
    @jsii.member(jsii_name="logAlarmRef")
    def log_alarm_ref(self) -> "LogAlarmReference":
        '''A reference to a LogAlarm resource.'''
        return typing.cast("LogAlarmReference", jsii.get(self, "logAlarmRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILogAlarmRef).__jsii_proxy_class__ = lambda : _ILogAlarmRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IMetricDataQueryDefinitionRef"
)
class IMetricDataQueryDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MetricDataQueryDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="metricDataQueryDefinitionRef")
    def metric_data_query_definition_ref(self) -> "MetricDataQueryDefinitionReference":
        '''A reference to a MetricDataQueryDefinition resource.'''
        ...


class _IMetricDataQueryDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MetricDataQueryDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IMetricDataQueryDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="metricDataQueryDefinitionRef")
    def metric_data_query_definition_ref(self) -> "MetricDataQueryDefinitionReference":
        '''A reference to a MetricDataQueryDefinition resource.'''
        return typing.cast("MetricDataQueryDefinitionReference", jsii.get(self, "metricDataQueryDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMetricDataQueryDefinitionRef).__jsii_proxy_class__ = lambda : _IMetricDataQueryDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IMetricStreamRef")
class IMetricStreamRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MetricStream.'''

    @builtins.property
    @jsii.member(jsii_name="metricStreamRef")
    def metric_stream_ref(self) -> "MetricStreamReference":
        '''A reference to a MetricStream resource.'''
        ...


class _IMetricStreamRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MetricStream.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IMetricStreamRef"

    @builtins.property
    @jsii.member(jsii_name="metricStreamRef")
    def metric_stream_ref(self) -> "MetricStreamReference":
        '''A reference to a MetricStream resource.'''
        return typing.cast("MetricStreamReference", jsii.get(self, "metricStreamRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMetricStreamRef).__jsii_proxy_class__ = lambda : _IMetricStreamRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IOTelEnrichmentRef")
class IOTelEnrichmentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OTelEnrichment.'''

    @builtins.property
    @jsii.member(jsii_name="oTelEnrichmentRef")
    def o_tel_enrichment_ref(self) -> "OTelEnrichmentReference":
        '''A reference to a OTelEnrichment resource.'''
        ...


class _IOTelEnrichmentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OTelEnrichment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IOTelEnrichmentRef"

    @builtins.property
    @jsii.member(jsii_name="oTelEnrichmentRef")
    def o_tel_enrichment_ref(self) -> "OTelEnrichmentReference":
        '''A reference to a OTelEnrichment resource.'''
        return typing.cast("OTelEnrichmentReference", jsii.get(self, "oTelEnrichmentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOTelEnrichmentRef).__jsii_proxy_class__ = lambda : _IOTelEnrichmentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IOmniDashboardRef")
class IOmniDashboardRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OmniDashboard.'''

    @builtins.property
    @jsii.member(jsii_name="omniDashboardRef")
    def omni_dashboard_ref(self) -> "OmniDashboardReference":
        '''A reference to a OmniDashboard resource.'''
        ...


class _IOmniDashboardRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OmniDashboard.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IOmniDashboardRef"

    @builtins.property
    @jsii.member(jsii_name="omniDashboardRef")
    def omni_dashboard_ref(self) -> "OmniDashboardReference":
        '''A reference to a OmniDashboard resource.'''
        return typing.cast("OmniDashboardReference", jsii.get(self, "omniDashboardRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOmniDashboardRef).__jsii_proxy_class__ = lambda : _IOmniDashboardRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IResourceMetricsConfigurationRef"
)
class IResourceMetricsConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResourceMetricsConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="resourceMetricsConfigurationRef")
    def resource_metrics_configuration_ref(
        self,
    ) -> "ResourceMetricsConfigurationReference":
        '''A reference to a ResourceMetricsConfiguration resource.'''
        ...


class _IResourceMetricsConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResourceMetricsConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IResourceMetricsConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="resourceMetricsConfigurationRef")
    def resource_metrics_configuration_ref(
        self,
    ) -> "ResourceMetricsConfigurationReference":
        '''A reference to a ResourceMetricsConfiguration resource.'''
        return typing.cast("ResourceMetricsConfigurationReference", jsii.get(self, "resourceMetricsConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourceMetricsConfigurationRef).__jsii_proxy_class__ = lambda : _IResourceMetricsConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ISpaceRef")
class ISpaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Space.'''

    @builtins.property
    @jsii.member(jsii_name="spaceRef")
    def space_ref(self) -> "SpaceReference":
        '''A reference to a Space resource.'''
        ...


class _ISpaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Space.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.ISpaceRef"

    @builtins.property
    @jsii.member(jsii_name="spaceRef")
    def space_ref(self) -> "SpaceReference":
        '''A reference to a Space resource.'''
        return typing.cast("SpaceReference", jsii.get(self, "spaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISpaceRef).__jsii_proxy_class__ = lambda : _ISpaceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IViewRef")
class IViewRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a View.'''

    @builtins.property
    @jsii.member(jsii_name="viewRef")
    def view_ref(self) -> "ViewReference":
        '''A reference to a View resource.'''
        ...


class _IViewRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a View.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudwatch.IViewRef"

    @builtins.property
    @jsii.member(jsii_name="viewRef")
    def view_ref(self) -> "ViewReference":
        '''A reference to a View resource.'''
        return typing.cast("ViewReference", jsii.get(self, "viewRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IViewRef).__jsii_proxy_class__ = lambda : _IViewRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.InsightRuleReference",
    jsii_struct_bases=[],
    name_mapping={"insight_rule_arn": "insightRuleArn"},
)
class InsightRuleReference:
    def __init__(self, *, insight_rule_arn: builtins.str) -> None:
        '''A reference to a InsightRule resource.

        :param insight_rule_arn: The Arn of the InsightRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            insight_rule_reference = interfaces_cloudwatch.InsightRuleReference(
                insight_rule_arn="insightRuleArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5c9eaae14b7b5fd4caa9ee9685f1e4ff2ed87f7d35cc2260e8e46c3852afb6be)
            check_type(argname="argument insight_rule_arn", value=insight_rule_arn, expected_type=type_hints["insight_rule_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "insight_rule_arn": insight_rule_arn,
        }

    @builtins.property
    def insight_rule_arn(self) -> builtins.str:
        '''The Arn of the InsightRule resource.'''
        result = self._values.get("insight_rule_arn")
        assert result is not None, "Required property 'insight_rule_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InsightRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.IntegrationReference",
    jsii_struct_bases=[],
    name_mapping={"integration_arn": "integrationArn"},
)
class IntegrationReference:
    def __init__(self, *, integration_arn: builtins.str) -> None:
        '''A reference to a Integration resource.

        :param integration_arn: The IntegrationArn of the Integration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            integration_reference = interfaces_cloudwatch.IntegrationReference(
                integration_arn="integrationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4eda751fc8609cde4d442dab3c3d8edd65d54b29a4b31474c6c2dc606e43b450)
            check_type(argname="argument integration_arn", value=integration_arn, expected_type=type_hints["integration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "integration_arn": integration_arn,
        }

    @builtins.property
    def integration_arn(self) -> builtins.str:
        '''The IntegrationArn of the Integration resource.'''
        result = self._values.get("integration_arn")
        assert result is not None, "Required property 'integration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "IntegrationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.LogAlarmReference",
    jsii_struct_bases=[],
    name_mapping={"alarm_name": "alarmName", "log_alarm_arn": "logAlarmArn"},
)
class LogAlarmReference:
    def __init__(
        self,
        *,
        alarm_name: builtins.str,
        log_alarm_arn: builtins.str,
    ) -> None:
        '''A reference to a LogAlarm resource.

        :param alarm_name: The AlarmName of the LogAlarm resource.
        :param log_alarm_arn: The ARN of the LogAlarm resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            log_alarm_reference = interfaces_cloudwatch.LogAlarmReference(
                alarm_name="alarmName",
                log_alarm_arn="logAlarmArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__28e9a8e96824ec45b3c3ea530f8f54c48a10639b7f1722f186ef9cc69f7355f4)
            check_type(argname="argument alarm_name", value=alarm_name, expected_type=type_hints["alarm_name"])
            check_type(argname="argument log_alarm_arn", value=log_alarm_arn, expected_type=type_hints["log_alarm_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "alarm_name": alarm_name,
            "log_alarm_arn": log_alarm_arn,
        }

    @builtins.property
    def alarm_name(self) -> builtins.str:
        '''The AlarmName of the LogAlarm resource.'''
        result = self._values.get("alarm_name")
        assert result is not None, "Required property 'alarm_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def log_alarm_arn(self) -> builtins.str:
        '''The ARN of the LogAlarm resource.'''
        result = self._values.get("log_alarm_arn")
        assert result is not None, "Required property 'log_alarm_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LogAlarmReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.MetricDataQueryDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={"metric_data_query_definition_arn": "metricDataQueryDefinitionArn"},
)
class MetricDataQueryDefinitionReference:
    def __init__(self, *, metric_data_query_definition_arn: builtins.str) -> None:
        '''A reference to a MetricDataQueryDefinition resource.

        :param metric_data_query_definition_arn: The Arn of the MetricDataQueryDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            metric_data_query_definition_reference = interfaces_cloudwatch.MetricDataQueryDefinitionReference(
                metric_data_query_definition_arn="metricDataQueryDefinitionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b91a312327fc21c7560b736a323543d34b5bfb8da7ebabfff0a05fe13b079d3f)
            check_type(argname="argument metric_data_query_definition_arn", value=metric_data_query_definition_arn, expected_type=type_hints["metric_data_query_definition_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "metric_data_query_definition_arn": metric_data_query_definition_arn,
        }

    @builtins.property
    def metric_data_query_definition_arn(self) -> builtins.str:
        '''The Arn of the MetricDataQueryDefinition resource.'''
        result = self._values.get("metric_data_query_definition_arn")
        assert result is not None, "Required property 'metric_data_query_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MetricDataQueryDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.MetricStreamReference",
    jsii_struct_bases=[],
    name_mapping={
        "metric_stream_arn": "metricStreamArn",
        "metric_stream_name": "metricStreamName",
    },
)
class MetricStreamReference:
    def __init__(
        self,
        *,
        metric_stream_arn: builtins.str,
        metric_stream_name: builtins.str,
    ) -> None:
        '''A reference to a MetricStream resource.

        :param metric_stream_arn: The ARN of the MetricStream resource.
        :param metric_stream_name: The Name of the MetricStream resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            metric_stream_reference = interfaces_cloudwatch.MetricStreamReference(
                metric_stream_arn="metricStreamArn",
                metric_stream_name="metricStreamName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fd4b5eb67c7a5b2c989d807371acca126080a0b48d263d4d19312a05a27ad715)
            check_type(argname="argument metric_stream_arn", value=metric_stream_arn, expected_type=type_hints["metric_stream_arn"])
            check_type(argname="argument metric_stream_name", value=metric_stream_name, expected_type=type_hints["metric_stream_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "metric_stream_arn": metric_stream_arn,
            "metric_stream_name": metric_stream_name,
        }

    @builtins.property
    def metric_stream_arn(self) -> builtins.str:
        '''The ARN of the MetricStream resource.'''
        result = self._values.get("metric_stream_arn")
        assert result is not None, "Required property 'metric_stream_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def metric_stream_name(self) -> builtins.str:
        '''The Name of the MetricStream resource.'''
        result = self._values.get("metric_stream_name")
        assert result is not None, "Required property 'metric_stream_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MetricStreamReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.OTelEnrichmentReference",
    jsii_struct_bases=[],
    name_mapping={"account_id": "accountId"},
)
class OTelEnrichmentReference:
    def __init__(self, *, account_id: builtins.str) -> None:
        '''A reference to a OTelEnrichment resource.

        :param account_id: The AccountId of the OTelEnrichment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            o_tel_enrichment_reference = interfaces_cloudwatch.OTelEnrichmentReference(
                account_id="accountId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a72478b59e18716d7b088eea5376f19505d1e07e3dc74672316f85c013550f10)
            check_type(argname="argument account_id", value=account_id, expected_type=type_hints["account_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "account_id": account_id,
        }

    @builtins.property
    def account_id(self) -> builtins.str:
        '''The AccountId of the OTelEnrichment resource.'''
        result = self._values.get("account_id")
        assert result is not None, "Required property 'account_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OTelEnrichmentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.OmniDashboardReference",
    jsii_struct_bases=[],
    name_mapping={
        "dashboard_id": "dashboardId",
        "omni_dashboard_arn": "omniDashboardArn",
        "space_id": "spaceId",
    },
)
class OmniDashboardReference:
    def __init__(
        self,
        *,
        dashboard_id: builtins.str,
        omni_dashboard_arn: builtins.str,
        space_id: builtins.str,
    ) -> None:
        '''A reference to a OmniDashboard resource.

        :param dashboard_id: The DashboardId of the OmniDashboard resource.
        :param omni_dashboard_arn: The ARN of the OmniDashboard resource.
        :param space_id: The SpaceId of the OmniDashboard resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            omni_dashboard_reference = interfaces_cloudwatch.OmniDashboardReference(
                dashboard_id="dashboardId",
                omni_dashboard_arn="omniDashboardArn",
                space_id="spaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__546800fdc9e2f801fe650322fb740db8ed0e2a010db6ded0e9e822cbc4757608)
            check_type(argname="argument dashboard_id", value=dashboard_id, expected_type=type_hints["dashboard_id"])
            check_type(argname="argument omni_dashboard_arn", value=omni_dashboard_arn, expected_type=type_hints["omni_dashboard_arn"])
            check_type(argname="argument space_id", value=space_id, expected_type=type_hints["space_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "dashboard_id": dashboard_id,
            "omni_dashboard_arn": omni_dashboard_arn,
            "space_id": space_id,
        }

    @builtins.property
    def dashboard_id(self) -> builtins.str:
        '''The DashboardId of the OmniDashboard resource.'''
        result = self._values.get("dashboard_id")
        assert result is not None, "Required property 'dashboard_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def omni_dashboard_arn(self) -> builtins.str:
        '''The ARN of the OmniDashboard resource.'''
        result = self._values.get("omni_dashboard_arn")
        assert result is not None, "Required property 'omni_dashboard_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def space_id(self) -> builtins.str:
        '''The SpaceId of the OmniDashboard resource.'''
        result = self._values.get("space_id")
        assert result is not None, "Required property 'space_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OmniDashboardReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ResourceMetricsConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"resource_arn": "resourceArn"},
)
class ResourceMetricsConfigurationReference:
    def __init__(self, *, resource_arn: builtins.str) -> None:
        '''A reference to a ResourceMetricsConfiguration resource.

        :param resource_arn: The ResourceArn of the ResourceMetricsConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            resource_metrics_configuration_reference = interfaces_cloudwatch.ResourceMetricsConfigurationReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6f9ebe063604c60ac79278954c382c68f40c11bf77a8d558d7d5c2ab1d8751bb)
            check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_arn": resource_arn,
        }

    @builtins.property
    def resource_arn(self) -> builtins.str:
        '''The ResourceArn of the ResourceMetricsConfiguration resource.'''
        result = self._values.get("resource_arn")
        assert result is not None, "Required property 'resource_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResourceMetricsConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.SpaceReference",
    jsii_struct_bases=[],
    name_mapping={"space_arn": "spaceArn"},
)
class SpaceReference:
    def __init__(self, *, space_arn: builtins.str) -> None:
        '''A reference to a Space resource.

        :param space_arn: The Arn of the Space resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            space_reference = interfaces_cloudwatch.SpaceReference(
                space_arn="spaceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ff714d1753001152aac5ff0296c413f2250d752e14d4609a94779157fdf24dc9)
            check_type(argname="argument space_arn", value=space_arn, expected_type=type_hints["space_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "space_arn": space_arn,
        }

    @builtins.property
    def space_arn(self) -> builtins.str:
        '''The Arn of the Space resource.'''
        result = self._values.get("space_arn")
        assert result is not None, "Required property 'space_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SpaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudwatch.ViewReference",
    jsii_struct_bases=[],
    name_mapping={"view_arn": "viewArn", "view_name": "viewName"},
)
class ViewReference:
    def __init__(self, *, view_arn: builtins.str, view_name: builtins.str) -> None:
        '''A reference to a View resource.

        :param view_arn: The ARN of the View resource.
        :param view_name: The Name of the View resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudwatch as interfaces_cloudwatch
            
            view_reference = interfaces_cloudwatch.ViewReference(
                view_arn="viewArn",
                view_name="viewName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__05ebab8b587ee4cf5b5a00c1b85685b2fcfa1e308f34bc1df1b2dece2a7c693f)
            check_type(argname="argument view_arn", value=view_arn, expected_type=type_hints["view_arn"])
            check_type(argname="argument view_name", value=view_name, expected_type=type_hints["view_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "view_arn": view_arn,
            "view_name": view_name,
        }

    @builtins.property
    def view_arn(self) -> builtins.str:
        '''The ARN of the View resource.'''
        result = self._values.get("view_arn")
        assert result is not None, "Required property 'view_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def view_name(self) -> builtins.str:
        '''The Name of the View resource.'''
        result = self._values.get("view_name")
        assert result is not None, "Required property 'view_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ViewReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AccessGrantReference",
    "AccessProfileReference",
    "AlarmMuteRuleReference",
    "AlarmReference",
    "AlertReference",
    "AnomalyDetectorReference",
    "CompositeAlarmReference",
    "DashboardReference",
    "DomainAccessGrantForOrganizationReference",
    "DomainForOrganizationReference",
    "DomainReference",
    "ExperimentReference",
    "IAccessGrantRef",
    "IAccessProfileRef",
    "IAlarmMuteRuleRef",
    "IAlarmRef",
    "IAlertRef",
    "IAnomalyDetectorRef",
    "ICompositeAlarmRef",
    "IDashboardRef",
    "IDomainAccessGrantForOrganizationRef",
    "IDomainForOrganizationRef",
    "IDomainRef",
    "IExperimentRef",
    "IInsightRuleRef",
    "IIntegrationRef",
    "ILogAlarmRef",
    "IMetricDataQueryDefinitionRef",
    "IMetricStreamRef",
    "IOTelEnrichmentRef",
    "IOmniDashboardRef",
    "IResourceMetricsConfigurationRef",
    "ISpaceRef",
    "IViewRef",
    "InsightRuleReference",
    "IntegrationReference",
    "LogAlarmReference",
    "MetricDataQueryDefinitionReference",
    "MetricStreamReference",
    "OTelEnrichmentReference",
    "OmniDashboardReference",
    "ResourceMetricsConfigurationReference",
    "SpaceReference",
    "ViewReference",
]

publication.publish()

def _typecheckingstub__e07ec82757189cb7cce2ead671e43988de4f1345ea7c2a25a638260a917655fd(
    *,
    access_grant_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5640b91b6854e49160edd74bfc6c0aaa620e11892bab0fe00ba5e1b676ae94e9(
    *,
    access_profile_arn: builtins.str,
    profile_id: builtins.str,
    space_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3a96a894c3e3ce3a85ad1fdae64962a99174f720bb052efd2e1096d6fde57c59(
    *,
    alarm_mute_rule_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a217ba13c11edc5835368167ddbaa01cba65af05c8b67482c46acd94b5fc5758(
    *,
    alarm_arn: builtins.str,
    alarm_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e64c21fae1d6b0ea9a74d506be09ffaf22bad8ae3c0c09cf468037a649ef6d20(
    *,
    alert_arn: builtins.str,
    alert_id: builtins.str,
    space_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__08bbcba6a5b09a6a3e92c9b464ff62ea24aa01e023d7db746485a8f8bc579a4d(
    *,
    anomaly_detector_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1042889d771e7e4d3b68678612b0204f4e8b84ad00f0672fd7f96a4d3095e8e8(
    *,
    alarm_name: builtins.str,
    composite_alarm_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b8a69e4049e357c44415bff967a5b2a7dd2e87def21cda4b468303b1a5be2771(
    *,
    dashboard_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7c4c77552faa32375582b759dbbd2dba56e6f388bddba29667d69fd99143a111(
    *,
    domain_access_grant_for_organization_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6ffd86aaf79fc122182457588489eb75226a9bd4eb694c59c6167c79c8b11565(
    *,
    domain_for_organization_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c04c0929436cc503237c8d05d4bedb07bdcd958c1e0510fcc0a89b97a1b5f436(
    *,
    domain_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fe3834d40c1f3acdc672bcc7c86164ba34b313bbacf04b896d548c764b1ea879(
    *,
    experiment_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5c9eaae14b7b5fd4caa9ee9685f1e4ff2ed87f7d35cc2260e8e46c3852afb6be(
    *,
    insight_rule_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4eda751fc8609cde4d442dab3c3d8edd65d54b29a4b31474c6c2dc606e43b450(
    *,
    integration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__28e9a8e96824ec45b3c3ea530f8f54c48a10639b7f1722f186ef9cc69f7355f4(
    *,
    alarm_name: builtins.str,
    log_alarm_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b91a312327fc21c7560b736a323543d34b5bfb8da7ebabfff0a05fe13b079d3f(
    *,
    metric_data_query_definition_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fd4b5eb67c7a5b2c989d807371acca126080a0b48d263d4d19312a05a27ad715(
    *,
    metric_stream_arn: builtins.str,
    metric_stream_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a72478b59e18716d7b088eea5376f19505d1e07e3dc74672316f85c013550f10(
    *,
    account_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__546800fdc9e2f801fe650322fb740db8ed0e2a010db6ded0e9e822cbc4757608(
    *,
    dashboard_id: builtins.str,
    omni_dashboard_arn: builtins.str,
    space_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6f9ebe063604c60ac79278954c382c68f40c11bf77a8d558d7d5c2ab1d8751bb(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ff714d1753001152aac5ff0296c413f2250d752e14d4609a94779157fdf24dc9(
    *,
    space_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__05ebab8b587ee4cf5b5a00c1b85685b2fcfa1e308f34bc1df1b2dece2a7c693f(
    *,
    view_arn: builtins.str,
    view_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAccessGrantRef, IAccessProfileRef, IAlarmMuteRuleRef, IAlarmRef, IAlertRef, IAnomalyDetectorRef, ICompositeAlarmRef, IDashboardRef, IDomainAccessGrantForOrganizationRef, IDomainForOrganizationRef, IDomainRef, IExperimentRef, IInsightRuleRef, IIntegrationRef, ILogAlarmRef, IMetricDataQueryDefinitionRef, IMetricStreamRef, IOTelEnrichmentRef, IOmniDashboardRef, IResourceMetricsConfigurationRef, ISpaceRef, IViewRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
