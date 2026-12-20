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


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudextensions.IProfileEntryRef"
)
class IProfileEntryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProfileEntry.'''

    @builtins.property
    @jsii.member(jsii_name="profileEntryRef")
    def profile_entry_ref(self) -> "ProfileEntryReference":
        '''A reference to a ProfileEntry resource.'''
        ...


class _IProfileEntryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProfileEntry.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudextensions.IProfileEntryRef"

    @builtins.property
    @jsii.member(jsii_name="profileEntryRef")
    def profile_entry_ref(self) -> "ProfileEntryReference":
        '''A reference to a ProfileEntry resource.'''
        return typing.cast("ProfileEntryReference", jsii.get(self, "profileEntryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProfileEntryRef).__jsii_proxy_class__ = lambda : _IProfileEntryRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cloudextensions.IProfileRef")
class IProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Profile.'''

    @builtins.property
    @jsii.member(jsii_name="profileRef")
    def profile_ref(self) -> "ProfileReference":
        '''A reference to a Profile resource.'''
        ...


class _IProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Profile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cloudextensions.IProfileRef"

    @builtins.property
    @jsii.member(jsii_name="profileRef")
    def profile_ref(self) -> "ProfileReference":
        '''A reference to a Profile resource.'''
        return typing.cast("ProfileReference", jsii.get(self, "profileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProfileRef).__jsii_proxy_class__ = lambda : _IProfileRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudextensions.ProfileEntryReference",
    jsii_struct_bases=[],
    name_mapping={"profile_entry_arn": "profileEntryArn"},
)
class ProfileEntryReference:
    def __init__(self, *, profile_entry_arn: builtins.str) -> None:
        '''A reference to a ProfileEntry resource.

        :param profile_entry_arn: The Arn of the ProfileEntry resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudextensions as interfaces_cloudextensions
            
            profile_entry_reference = interfaces_cloudextensions.ProfileEntryReference(
                profile_entry_arn="profileEntryArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__50a7ab1fed1bd1c1de79d8007f42770516b9624087d3d489a8aff3fc13be0e72)
            check_type(argname="argument profile_entry_arn", value=profile_entry_arn, expected_type=type_hints["profile_entry_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "profile_entry_arn": profile_entry_arn,
        }

    @builtins.property
    def profile_entry_arn(self) -> builtins.str:
        '''The Arn of the ProfileEntry resource.'''
        result = self._values.get("profile_entry_arn")
        assert result is not None, "Required property 'profile_entry_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProfileEntryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cloudextensions.ProfileReference",
    jsii_struct_bases=[],
    name_mapping={"profile_arn": "profileArn"},
)
class ProfileReference:
    def __init__(self, *, profile_arn: builtins.str) -> None:
        '''A reference to a Profile resource.

        :param profile_arn: The Arn of the Profile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cloudextensions as interfaces_cloudextensions
            
            profile_reference = interfaces_cloudextensions.ProfileReference(
                profile_arn="profileArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__38e68218fb9b5b74cb434b379ce80b3b910a8a02d1d58cc577f6dc91321e4678)
            check_type(argname="argument profile_arn", value=profile_arn, expected_type=type_hints["profile_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "profile_arn": profile_arn,
        }

    @builtins.property
    def profile_arn(self) -> builtins.str:
        '''The Arn of the Profile resource.'''
        result = self._values.get("profile_arn")
        assert result is not None, "Required property 'profile_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "IProfileEntryRef",
    "IProfileRef",
    "ProfileEntryReference",
    "ProfileReference",
]

publication.publish()

def _typecheckingstub__50a7ab1fed1bd1c1de79d8007f42770516b9624087d3d489a8aff3fc13be0e72(
    *,
    profile_entry_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__38e68218fb9b5b74cb434b379ce80b3b910a8a02d1d58cc577f6dc91321e4678(
    *,
    profile_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IProfileEntryRef, IProfileRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
