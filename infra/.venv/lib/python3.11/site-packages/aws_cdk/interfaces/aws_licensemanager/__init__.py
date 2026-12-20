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
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.GrantReference",
    jsii_struct_bases=[],
    name_mapping={"grant_arn": "grantArn"},
)
class GrantReference:
    def __init__(self, *, grant_arn: builtins.str) -> None:
        '''A reference to a Grant resource.

        :param grant_arn: The GrantArn of the Grant resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            grant_reference = interfaces_licensemanager.GrantReference(
                grant_arn="grantArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__509345cf0b8df3531dd2233cb8ca72a49893c49948d88feade0b6e134b33772d)
            check_type(argname="argument grant_arn", value=grant_arn, expected_type=type_hints["grant_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "grant_arn": grant_arn,
        }

    @builtins.property
    def grant_arn(self) -> builtins.str:
        '''The GrantArn of the Grant resource.'''
        result = self._values.get("grant_arn")
        assert result is not None, "Required property 'grant_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GrantReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.IGrantRef")
class IGrantRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Grant.'''

    @builtins.property
    @jsii.member(jsii_name="grantRef")
    def grant_ref(self) -> "GrantReference":
        '''A reference to a Grant resource.'''
        ...


class _IGrantRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Grant.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.IGrantRef"

    @builtins.property
    @jsii.member(jsii_name="grantRef")
    def grant_ref(self) -> "GrantReference":
        '''A reference to a Grant resource.'''
        return typing.cast("GrantReference", jsii.get(self, "grantRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGrantRef).__jsii_proxy_class__ = lambda : _IGrantRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.ILicenseAssetGroupRef"
)
class ILicenseAssetGroupRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LicenseAssetGroup.'''

    @builtins.property
    @jsii.member(jsii_name="licenseAssetGroupRef")
    def license_asset_group_ref(self) -> "LicenseAssetGroupReference":
        '''A reference to a LicenseAssetGroup resource.'''
        ...


class _ILicenseAssetGroupRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LicenseAssetGroup.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.ILicenseAssetGroupRef"

    @builtins.property
    @jsii.member(jsii_name="licenseAssetGroupRef")
    def license_asset_group_ref(self) -> "LicenseAssetGroupReference":
        '''A reference to a LicenseAssetGroup resource.'''
        return typing.cast("LicenseAssetGroupReference", jsii.get(self, "licenseAssetGroupRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILicenseAssetGroupRef).__jsii_proxy_class__ = lambda : _ILicenseAssetGroupRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.ILicenseAssetRuleSetRef"
)
class ILicenseAssetRuleSetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LicenseAssetRuleSet.'''

    @builtins.property
    @jsii.member(jsii_name="licenseAssetRuleSetRef")
    def license_asset_rule_set_ref(self) -> "LicenseAssetRuleSetReference":
        '''A reference to a LicenseAssetRuleSet resource.'''
        ...


class _ILicenseAssetRuleSetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LicenseAssetRuleSet.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.ILicenseAssetRuleSetRef"

    @builtins.property
    @jsii.member(jsii_name="licenseAssetRuleSetRef")
    def license_asset_rule_set_ref(self) -> "LicenseAssetRuleSetReference":
        '''A reference to a LicenseAssetRuleSet resource.'''
        return typing.cast("LicenseAssetRuleSetReference", jsii.get(self, "licenseAssetRuleSetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILicenseAssetRuleSetRef).__jsii_proxy_class__ = lambda : _ILicenseAssetRuleSetRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.ILicenseConfigurationRef"
)
class ILicenseConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LicenseConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="licenseConfigurationRef")
    def license_configuration_ref(self) -> "LicenseConfigurationReference":
        '''A reference to a LicenseConfiguration resource.'''
        ...


class _ILicenseConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LicenseConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.ILicenseConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="licenseConfigurationRef")
    def license_configuration_ref(self) -> "LicenseConfigurationReference":
        '''A reference to a LicenseConfiguration resource.'''
        return typing.cast("LicenseConfigurationReference", jsii.get(self, "licenseConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILicenseConfigurationRef).__jsii_proxy_class__ = lambda : _ILicenseConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.ILicenseRef")
class ILicenseRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a License.'''

    @builtins.property
    @jsii.member(jsii_name="licenseRef")
    def license_ref(self) -> "LicenseReference":
        '''A reference to a License resource.'''
        ...


class _ILicenseRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a License.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.ILicenseRef"

    @builtins.property
    @jsii.member(jsii_name="licenseRef")
    def license_ref(self) -> "LicenseReference":
        '''A reference to a License resource.'''
        return typing.cast("LicenseReference", jsii.get(self, "licenseRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILicenseRef).__jsii_proxy_class__ = lambda : _ILicenseRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.IReportGeneratorRef"
)
class IReportGeneratorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ReportGenerator.'''

    @builtins.property
    @jsii.member(jsii_name="reportGeneratorRef")
    def report_generator_ref(self) -> "ReportGeneratorReference":
        '''A reference to a ReportGenerator resource.'''
        ...


class _IReportGeneratorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ReportGenerator.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_licensemanager.IReportGeneratorRef"

    @builtins.property
    @jsii.member(jsii_name="reportGeneratorRef")
    def report_generator_ref(self) -> "ReportGeneratorReference":
        '''A reference to a ReportGenerator resource.'''
        return typing.cast("ReportGeneratorReference", jsii.get(self, "reportGeneratorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IReportGeneratorRef).__jsii_proxy_class__ = lambda : _IReportGeneratorRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.LicenseAssetGroupReference",
    jsii_struct_bases=[],
    name_mapping={"license_asset_group_arn": "licenseAssetGroupArn"},
)
class LicenseAssetGroupReference:
    def __init__(self, *, license_asset_group_arn: builtins.str) -> None:
        '''A reference to a LicenseAssetGroup resource.

        :param license_asset_group_arn: The LicenseAssetGroupArn of the LicenseAssetGroup resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            license_asset_group_reference = interfaces_licensemanager.LicenseAssetGroupReference(
                license_asset_group_arn="licenseAssetGroupArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__59780563bdf44abd42df591c81293dccf84129019e4a6ae293cee0344c060ffd)
            check_type(argname="argument license_asset_group_arn", value=license_asset_group_arn, expected_type=type_hints["license_asset_group_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "license_asset_group_arn": license_asset_group_arn,
        }

    @builtins.property
    def license_asset_group_arn(self) -> builtins.str:
        '''The LicenseAssetGroupArn of the LicenseAssetGroup resource.'''
        result = self._values.get("license_asset_group_arn")
        assert result is not None, "Required property 'license_asset_group_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LicenseAssetGroupReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.LicenseAssetRuleSetReference",
    jsii_struct_bases=[],
    name_mapping={"license_asset_ruleset_arn": "licenseAssetRulesetArn"},
)
class LicenseAssetRuleSetReference:
    def __init__(self, *, license_asset_ruleset_arn: builtins.str) -> None:
        '''A reference to a LicenseAssetRuleSet resource.

        :param license_asset_ruleset_arn: The LicenseAssetRulesetArn of the LicenseAssetRuleSet resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            license_asset_rule_set_reference = interfaces_licensemanager.LicenseAssetRuleSetReference(
                license_asset_ruleset_arn="licenseAssetRulesetArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__db24271a3c7b0124bc790d44c59879c5714dc1da35ad778acfa7f85886b06e2d)
            check_type(argname="argument license_asset_ruleset_arn", value=license_asset_ruleset_arn, expected_type=type_hints["license_asset_ruleset_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "license_asset_ruleset_arn": license_asset_ruleset_arn,
        }

    @builtins.property
    def license_asset_ruleset_arn(self) -> builtins.str:
        '''The LicenseAssetRulesetArn of the LicenseAssetRuleSet resource.'''
        result = self._values.get("license_asset_ruleset_arn")
        assert result is not None, "Required property 'license_asset_ruleset_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LicenseAssetRuleSetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.LicenseConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"license_configuration_arn": "licenseConfigurationArn"},
)
class LicenseConfigurationReference:
    def __init__(self, *, license_configuration_arn: builtins.str) -> None:
        '''A reference to a LicenseConfiguration resource.

        :param license_configuration_arn: The LicenseConfigurationArn of the LicenseConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            license_configuration_reference = interfaces_licensemanager.LicenseConfigurationReference(
                license_configuration_arn="licenseConfigurationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0f28c222d5cac97bec6450c390f3ba8ecbd7b72c027e4beb5851db041edc12e8)
            check_type(argname="argument license_configuration_arn", value=license_configuration_arn, expected_type=type_hints["license_configuration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "license_configuration_arn": license_configuration_arn,
        }

    @builtins.property
    def license_configuration_arn(self) -> builtins.str:
        '''The LicenseConfigurationArn of the LicenseConfiguration resource.'''
        result = self._values.get("license_configuration_arn")
        assert result is not None, "Required property 'license_configuration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LicenseConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.LicenseReference",
    jsii_struct_bases=[],
    name_mapping={"license_arn": "licenseArn"},
)
class LicenseReference:
    def __init__(self, *, license_arn: builtins.str) -> None:
        '''A reference to a License resource.

        :param license_arn: The LicenseArn of the License resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            license_reference = interfaces_licensemanager.LicenseReference(
                license_arn="licenseArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0ce44a0b5c8ac0b1ac5b4c7e7e57091674992170e45de59a47767d1279342850)
            check_type(argname="argument license_arn", value=license_arn, expected_type=type_hints["license_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "license_arn": license_arn,
        }

    @builtins.property
    def license_arn(self) -> builtins.str:
        '''The LicenseArn of the License resource.'''
        result = self._values.get("license_arn")
        assert result is not None, "Required property 'license_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LicenseReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_licensemanager.ReportGeneratorReference",
    jsii_struct_bases=[],
    name_mapping={"report_generator_arn": "reportGeneratorArn"},
)
class ReportGeneratorReference:
    def __init__(self, *, report_generator_arn: builtins.str) -> None:
        '''A reference to a ReportGenerator resource.

        :param report_generator_arn: The Arn of the ReportGenerator resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_licensemanager as interfaces_licensemanager
            
            report_generator_reference = interfaces_licensemanager.ReportGeneratorReference(
                report_generator_arn="reportGeneratorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c9d910704290ea048066cf3416b52eeab32f401db132f595b2abb33279a4ace1)
            check_type(argname="argument report_generator_arn", value=report_generator_arn, expected_type=type_hints["report_generator_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "report_generator_arn": report_generator_arn,
        }

    @builtins.property
    def report_generator_arn(self) -> builtins.str:
        '''The Arn of the ReportGenerator resource.'''
        result = self._values.get("report_generator_arn")
        assert result is not None, "Required property 'report_generator_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ReportGeneratorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "GrantReference",
    "IGrantRef",
    "ILicenseAssetGroupRef",
    "ILicenseAssetRuleSetRef",
    "ILicenseConfigurationRef",
    "ILicenseRef",
    "IReportGeneratorRef",
    "LicenseAssetGroupReference",
    "LicenseAssetRuleSetReference",
    "LicenseConfigurationReference",
    "LicenseReference",
    "ReportGeneratorReference",
]

publication.publish()

def _typecheckingstub__509345cf0b8df3531dd2233cb8ca72a49893c49948d88feade0b6e134b33772d(
    *,
    grant_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__59780563bdf44abd42df591c81293dccf84129019e4a6ae293cee0344c060ffd(
    *,
    license_asset_group_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db24271a3c7b0124bc790d44c59879c5714dc1da35ad778acfa7f85886b06e2d(
    *,
    license_asset_ruleset_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f28c222d5cac97bec6450c390f3ba8ecbd7b72c027e4beb5851db041edc12e8(
    *,
    license_configuration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0ce44a0b5c8ac0b1ac5b4c7e7e57091674992170e45de59a47767d1279342850(
    *,
    license_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c9d910704290ea048066cf3416b52eeab32f401db132f595b2abb33279a4ace1(
    *,
    report_generator_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IGrantRef, ILicenseAssetGroupRef, ILicenseAssetRuleSetRef, ILicenseConfigurationRef, ILicenseRef, IReportGeneratorRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
