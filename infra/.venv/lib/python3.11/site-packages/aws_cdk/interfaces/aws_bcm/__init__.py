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
    jsii_type="aws-cdk-lib.interfaces.aws_bcm.DashboardReference",
    jsii_struct_bases=[],
    name_mapping={"dashboard_arn": "dashboardArn"},
)
class DashboardReference:
    def __init__(self, *, dashboard_arn: builtins.str) -> None:
        '''A reference to a Dashboard resource.

        :param dashboard_arn: The Arn of the Dashboard resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bcm as interfaces_bcm
            
            dashboard_reference = interfaces_bcm.DashboardReference(
                dashboard_arn="dashboardArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e1b039c6c3e2d8f8b98787a58253cb3f88d8932e939e00d3de68164384df1099)
            check_type(argname="argument dashboard_arn", value=dashboard_arn, expected_type=type_hints["dashboard_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "dashboard_arn": dashboard_arn,
        }

    @builtins.property
    def dashboard_arn(self) -> builtins.str:
        '''The Arn of the Dashboard resource.'''
        result = self._values.get("dashboard_arn")
        assert result is not None, "Required property 'dashboard_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DashboardReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bcm.IDashboardRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bcm.IDashboardRef"

    @builtins.property
    @jsii.member(jsii_name="dashboardRef")
    def dashboard_ref(self) -> "DashboardReference":
        '''A reference to a Dashboard resource.'''
        return typing.cast("DashboardReference", jsii.get(self, "dashboardRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDashboardRef).__jsii_proxy_class__ = lambda : _IDashboardRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bcm.IScheduledReportRef")
class IScheduledReportRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ScheduledReport.'''

    @builtins.property
    @jsii.member(jsii_name="scheduledReportRef")
    def scheduled_report_ref(self) -> "ScheduledReportReference":
        '''A reference to a ScheduledReport resource.'''
        ...


class _IScheduledReportRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ScheduledReport.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bcm.IScheduledReportRef"

    @builtins.property
    @jsii.member(jsii_name="scheduledReportRef")
    def scheduled_report_ref(self) -> "ScheduledReportReference":
        '''A reference to a ScheduledReport resource.'''
        return typing.cast("ScheduledReportReference", jsii.get(self, "scheduledReportRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IScheduledReportRef).__jsii_proxy_class__ = lambda : _IScheduledReportRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bcm.ScheduledReportReference",
    jsii_struct_bases=[],
    name_mapping={"scheduled_report_arn": "scheduledReportArn"},
)
class ScheduledReportReference:
    def __init__(self, *, scheduled_report_arn: builtins.str) -> None:
        '''A reference to a ScheduledReport resource.

        :param scheduled_report_arn: The Arn of the ScheduledReport resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bcm as interfaces_bcm
            
            scheduled_report_reference = interfaces_bcm.ScheduledReportReference(
                scheduled_report_arn="scheduledReportArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7549b6dc95b41e6bbe16905e990b6e96da4574f2d91193b1c4ad569a2f5532eb)
            check_type(argname="argument scheduled_report_arn", value=scheduled_report_arn, expected_type=type_hints["scheduled_report_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "scheduled_report_arn": scheduled_report_arn,
        }

    @builtins.property
    def scheduled_report_arn(self) -> builtins.str:
        '''The Arn of the ScheduledReport resource.'''
        result = self._values.get("scheduled_report_arn")
        assert result is not None, "Required property 'scheduled_report_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ScheduledReportReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "DashboardReference",
    "IDashboardRef",
    "IScheduledReportRef",
    "ScheduledReportReference",
]

publication.publish()

def _typecheckingstub__e1b039c6c3e2d8f8b98787a58253cb3f88d8932e939e00d3de68164384df1099(
    *,
    dashboard_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7549b6dc95b41e6bbe16905e990b6e96da4574f2d91193b1c4ad569a2f5532eb(
    *,
    scheduled_report_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IDashboardRef, IScheduledReportRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
