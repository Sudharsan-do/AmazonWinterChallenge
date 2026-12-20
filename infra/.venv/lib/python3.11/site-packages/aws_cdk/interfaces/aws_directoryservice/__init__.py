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
    jsii_type="aws-cdk-lib.interfaces.aws_directoryservice.IMicrosoftADRef"
)
class IMicrosoftADRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MicrosoftAD.'''

    @builtins.property
    @jsii.member(jsii_name="microsoftAdRef")
    def microsoft_ad_ref(self) -> "MicrosoftADReference":
        '''A reference to a MicrosoftAD resource.'''
        ...


class _IMicrosoftADRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MicrosoftAD.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directoryservice.IMicrosoftADRef"

    @builtins.property
    @jsii.member(jsii_name="microsoftAdRef")
    def microsoft_ad_ref(self) -> "MicrosoftADReference":
        '''A reference to a MicrosoftAD resource.'''
        return typing.cast("MicrosoftADReference", jsii.get(self, "microsoftAdRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMicrosoftADRef).__jsii_proxy_class__ = lambda : _IMicrosoftADRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_directoryservice.ISimpleADRef")
class ISimpleADRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a SimpleAD.'''

    @builtins.property
    @jsii.member(jsii_name="simpleAdRef")
    def simple_ad_ref(self) -> "SimpleADReference":
        '''A reference to a SimpleAD resource.'''
        ...


class _ISimpleADRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a SimpleAD.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directoryservice.ISimpleADRef"

    @builtins.property
    @jsii.member(jsii_name="simpleAdRef")
    def simple_ad_ref(self) -> "SimpleADReference":
        '''A reference to a SimpleAD resource.'''
        return typing.cast("SimpleADReference", jsii.get(self, "simpleAdRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISimpleADRef).__jsii_proxy_class__ = lambda : _ISimpleADRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directoryservice.MicrosoftADReference",
    jsii_struct_bases=[],
    name_mapping={"directory_id": "directoryId"},
)
class MicrosoftADReference:
    def __init__(self, *, directory_id: builtins.str) -> None:
        '''A reference to a MicrosoftAD resource.

        :param directory_id: The DirectoryId of the MicrosoftAD resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directoryservice as interfaces_directoryservice
            
            microsoft_ad_reference = interfaces_directoryservice.MicrosoftADReference(
                directory_id="directoryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e89a67e404d7f77c2063c54e192002b94a4b20d770557217c128057a6746b79a)
            check_type(argname="argument directory_id", value=directory_id, expected_type=type_hints["directory_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "directory_id": directory_id,
        }

    @builtins.property
    def directory_id(self) -> builtins.str:
        '''The DirectoryId of the MicrosoftAD resource.'''
        result = self._values.get("directory_id")
        assert result is not None, "Required property 'directory_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MicrosoftADReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directoryservice.SimpleADReference",
    jsii_struct_bases=[],
    name_mapping={"directory_id": "directoryId"},
)
class SimpleADReference:
    def __init__(self, *, directory_id: builtins.str) -> None:
        '''A reference to a SimpleAD resource.

        :param directory_id: The DirectoryId of the SimpleAD resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directoryservice as interfaces_directoryservice
            
            simple_ad_reference = interfaces_directoryservice.SimpleADReference(
                directory_id="directoryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ed7c4f6b0a89bc57c8092879a5a4c884781c85adac2c56af06ffe47903f7d596)
            check_type(argname="argument directory_id", value=directory_id, expected_type=type_hints["directory_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "directory_id": directory_id,
        }

    @builtins.property
    def directory_id(self) -> builtins.str:
        '''The DirectoryId of the SimpleAD resource.'''
        result = self._values.get("directory_id")
        assert result is not None, "Required property 'directory_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SimpleADReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "IMicrosoftADRef",
    "ISimpleADRef",
    "MicrosoftADReference",
    "SimpleADReference",
]

publication.publish()

def _typecheckingstub__e89a67e404d7f77c2063c54e192002b94a4b20d770557217c128057a6746b79a(
    *,
    directory_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ed7c4f6b0a89bc57c8092879a5a4c884781c85adac2c56af06ffe47903f7d596(
    *,
    directory_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IMicrosoftADRef, ISimpleADRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
