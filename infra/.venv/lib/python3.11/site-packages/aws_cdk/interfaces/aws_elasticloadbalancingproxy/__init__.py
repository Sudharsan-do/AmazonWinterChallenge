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
    jsii_type="aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.CertificateAssociationReference",
    jsii_struct_bases=[],
    name_mapping={"certificate_association_arn": "certificateAssociationArn"},
)
class CertificateAssociationReference:
    def __init__(self, *, certificate_association_arn: builtins.str) -> None:
        '''A reference to a CertificateAssociation resource.

        :param certificate_association_arn: The Arn of the CertificateAssociation resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_elasticloadbalancingproxy as interfaces_elasticloadbalancingproxy
            
            certificate_association_reference = interfaces_elasticloadbalancingproxy.CertificateAssociationReference(
                certificate_association_arn="certificateAssociationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8fd2c10e84cafc2fbdb524a53c7c505ab71788f9f87dd0e3c22f7ba733cff35a)
            check_type(argname="argument certificate_association_arn", value=certificate_association_arn, expected_type=type_hints["certificate_association_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "certificate_association_arn": certificate_association_arn,
        }

    @builtins.property
    def certificate_association_arn(self) -> builtins.str:
        '''The Arn of the CertificateAssociation resource.'''
        result = self._values.get("certificate_association_arn")
        assert result is not None, "Required property 'certificate_association_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CertificateAssociationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.ICertificateAssociationRef"
)
class ICertificateAssociationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CertificateAssociation.'''

    @builtins.property
    @jsii.member(jsii_name="certificateAssociationRef")
    def certificate_association_ref(self) -> "CertificateAssociationReference":
        '''A reference to a CertificateAssociation resource.'''
        ...


class _ICertificateAssociationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CertificateAssociation.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.ICertificateAssociationRef"

    @builtins.property
    @jsii.member(jsii_name="certificateAssociationRef")
    def certificate_association_ref(self) -> "CertificateAssociationReference":
        '''A reference to a CertificateAssociation resource.'''
        return typing.cast("CertificateAssociationReference", jsii.get(self, "certificateAssociationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICertificateAssociationRef).__jsii_proxy_class__ = lambda : _ICertificateAssociationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.IProxyRef"
)
class IProxyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Proxy.'''

    @builtins.property
    @jsii.member(jsii_name="proxyRef")
    def proxy_ref(self) -> "ProxyReference":
        '''A reference to a Proxy resource.'''
        ...


class _IProxyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Proxy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.IProxyRef"

    @builtins.property
    @jsii.member(jsii_name="proxyRef")
    def proxy_ref(self) -> "ProxyReference":
        '''A reference to a Proxy resource.'''
        return typing.cast("ProxyReference", jsii.get(self, "proxyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProxyRef).__jsii_proxy_class__ = lambda : _IProxyRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_elasticloadbalancingproxy.ProxyReference",
    jsii_struct_bases=[],
    name_mapping={"proxy_arn": "proxyArn"},
)
class ProxyReference:
    def __init__(self, *, proxy_arn: builtins.str) -> None:
        '''A reference to a Proxy resource.

        :param proxy_arn: The Arn of the Proxy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_elasticloadbalancingproxy as interfaces_elasticloadbalancingproxy
            
            proxy_reference = interfaces_elasticloadbalancingproxy.ProxyReference(
                proxy_arn="proxyArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5a89457da42f3c288592cf2a7aeeaf86f98bb63d07527979af47160efb7093fe)
            check_type(argname="argument proxy_arn", value=proxy_arn, expected_type=type_hints["proxy_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "proxy_arn": proxy_arn,
        }

    @builtins.property
    def proxy_arn(self) -> builtins.str:
        '''The Arn of the Proxy resource.'''
        result = self._values.get("proxy_arn")
        assert result is not None, "Required property 'proxy_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProxyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CertificateAssociationReference",
    "ICertificateAssociationRef",
    "IProxyRef",
    "ProxyReference",
]

publication.publish()

def _typecheckingstub__8fd2c10e84cafc2fbdb524a53c7c505ab71788f9f87dd0e3c22f7ba733cff35a(
    *,
    certificate_association_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5a89457da42f3c288592cf2a7aeeaf86f98bb63d07527979af47160efb7093fe(
    *,
    proxy_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [ICertificateAssociationRef, IProxyRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
