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
    jsii_type="aws-cdk-lib.interfaces.aws_credentialbroker.CredentialProviderPoolReference",
    jsii_struct_bases=[],
    name_mapping={"credential_provider_pool_arn": "credentialProviderPoolArn"},
)
class CredentialProviderPoolReference:
    def __init__(self, *, credential_provider_pool_arn: builtins.str) -> None:
        '''A reference to a CredentialProviderPool resource.

        :param credential_provider_pool_arn: The CredentialProviderPoolArn of the CredentialProviderPool resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_credentialbroker as interfaces_credentialbroker
            
            credential_provider_pool_reference = interfaces_credentialbroker.CredentialProviderPoolReference(
                credential_provider_pool_arn="credentialProviderPoolArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f7674781fb996f9eb7dc95e1577b0d10f5b2c94a99ec0341d0bf54e4314e9000)
            check_type(argname="argument credential_provider_pool_arn", value=credential_provider_pool_arn, expected_type=type_hints["credential_provider_pool_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_pool_arn": credential_provider_pool_arn,
        }

    @builtins.property
    def credential_provider_pool_arn(self) -> builtins.str:
        '''The CredentialProviderPoolArn of the CredentialProviderPool resource.'''
        result = self._values.get("credential_provider_pool_arn")
        assert result is not None, "Required property 'credential_provider_pool_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CredentialProviderPoolReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_credentialbroker.CredentialProviderReference",
    jsii_struct_bases=[],
    name_mapping={"credential_provider_arn": "credentialProviderArn"},
)
class CredentialProviderReference:
    def __init__(self, *, credential_provider_arn: builtins.str) -> None:
        '''A reference to a CredentialProvider resource.

        :param credential_provider_arn: The CredentialProviderArn of the CredentialProvider resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_credentialbroker as interfaces_credentialbroker
            
            credential_provider_reference = interfaces_credentialbroker.CredentialProviderReference(
                credential_provider_arn="credentialProviderArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8dccd66fb63de613f49cdca9f126a08b784f079f9b8ae6308f3ce57fb3ca9ae6)
            check_type(argname="argument credential_provider_arn", value=credential_provider_arn, expected_type=type_hints["credential_provider_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "credential_provider_arn": credential_provider_arn,
        }

    @builtins.property
    def credential_provider_arn(self) -> builtins.str:
        '''The CredentialProviderArn of the CredentialProvider resource.'''
        result = self._values.get("credential_provider_arn")
        assert result is not None, "Required property 'credential_provider_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CredentialProviderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_credentialbroker.ICredentialProviderPoolRef"
)
class ICredentialProviderPoolRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CredentialProviderPool.'''

    @builtins.property
    @jsii.member(jsii_name="credentialProviderPoolRef")
    def credential_provider_pool_ref(self) -> "CredentialProviderPoolReference":
        '''A reference to a CredentialProviderPool resource.'''
        ...


class _ICredentialProviderPoolRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CredentialProviderPool.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_credentialbroker.ICredentialProviderPoolRef"

    @builtins.property
    @jsii.member(jsii_name="credentialProviderPoolRef")
    def credential_provider_pool_ref(self) -> "CredentialProviderPoolReference":
        '''A reference to a CredentialProviderPool resource.'''
        return typing.cast("CredentialProviderPoolReference", jsii.get(self, "credentialProviderPoolRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICredentialProviderPoolRef).__jsii_proxy_class__ = lambda : _ICredentialProviderPoolRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_credentialbroker.ICredentialProviderRef"
)
class ICredentialProviderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CredentialProvider.'''

    @builtins.property
    @jsii.member(jsii_name="credentialProviderRef")
    def credential_provider_ref(self) -> "CredentialProviderReference":
        '''A reference to a CredentialProvider resource.'''
        ...


class _ICredentialProviderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CredentialProvider.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_credentialbroker.ICredentialProviderRef"

    @builtins.property
    @jsii.member(jsii_name="credentialProviderRef")
    def credential_provider_ref(self) -> "CredentialProviderReference":
        '''A reference to a CredentialProvider resource.'''
        return typing.cast("CredentialProviderReference", jsii.get(self, "credentialProviderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICredentialProviderRef).__jsii_proxy_class__ = lambda : _ICredentialProviderRefProxy


__all__ = [
    "CredentialProviderPoolReference",
    "CredentialProviderReference",
    "ICredentialProviderPoolRef",
    "ICredentialProviderRef",
]

publication.publish()

def _typecheckingstub__f7674781fb996f9eb7dc95e1577b0d10f5b2c94a99ec0341d0bf54e4314e9000(
    *,
    credential_provider_pool_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8dccd66fb63de613f49cdca9f126a08b784f079f9b8ae6308f3ce57fb3ca9ae6(
    *,
    credential_provider_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [ICredentialProviderPoolRef, ICredentialProviderRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
