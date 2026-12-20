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
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.ConnectionReference",
    jsii_struct_bases=[],
    name_mapping={"connection_arn": "connectionArn"},
)
class ConnectionReference:
    def __init__(self, *, connection_arn: builtins.str) -> None:
        '''A reference to a Connection resource.

        :param connection_arn: The ConnectionArn of the Connection resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            connection_reference = interfaces_directconnect.ConnectionReference(
                connection_arn="connectionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ecc1baa45366df795416273ab50a10d994aba4b4bd3eaea1aad1724372ad7c0d)
            check_type(argname="argument connection_arn", value=connection_arn, expected_type=type_hints["connection_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "connection_arn": connection_arn,
        }

    @builtins.property
    def connection_arn(self) -> builtins.str:
        '''The ConnectionArn of the Connection resource.'''
        result = self._values.get("connection_arn")
        assert result is not None, "Required property 'connection_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConnectionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.DirectConnectGatewayAssociationReference",
    jsii_struct_bases=[],
    name_mapping={"association_id": "associationId"},
)
class DirectConnectGatewayAssociationReference:
    def __init__(self, *, association_id: builtins.str) -> None:
        '''A reference to a DirectConnectGatewayAssociation resource.

        :param association_id: The AssociationId of the DirectConnectGatewayAssociation resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            direct_connect_gateway_association_reference = interfaces_directconnect.DirectConnectGatewayAssociationReference(
                association_id="associationId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5f3e59a2b0118d3f066d12696601397ea35c407bdf689d829eaad636f9e6defc)
            check_type(argname="argument association_id", value=association_id, expected_type=type_hints["association_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "association_id": association_id,
        }

    @builtins.property
    def association_id(self) -> builtins.str:
        '''The AssociationId of the DirectConnectGatewayAssociation resource.'''
        result = self._values.get("association_id")
        assert result is not None, "Required property 'association_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DirectConnectGatewayAssociationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.DirectConnectGatewayReference",
    jsii_struct_bases=[],
    name_mapping={"direct_connect_gateway_arn": "directConnectGatewayArn"},
)
class DirectConnectGatewayReference:
    def __init__(self, *, direct_connect_gateway_arn: builtins.str) -> None:
        '''A reference to a DirectConnectGateway resource.

        :param direct_connect_gateway_arn: The DirectConnectGatewayArn of the DirectConnectGateway resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            direct_connect_gateway_reference = interfaces_directconnect.DirectConnectGatewayReference(
                direct_connect_gateway_arn="directConnectGatewayArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c20f5c45ba60148433cd3c2e5af50999fe635c2e2e52eb9663f1741bd2a2b423)
            check_type(argname="argument direct_connect_gateway_arn", value=direct_connect_gateway_arn, expected_type=type_hints["direct_connect_gateway_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "direct_connect_gateway_arn": direct_connect_gateway_arn,
        }

    @builtins.property
    def direct_connect_gateway_arn(self) -> builtins.str:
        '''The DirectConnectGatewayArn of the DirectConnectGateway resource.'''
        result = self._values.get("direct_connect_gateway_arn")
        assert result is not None, "Required property 'direct_connect_gateway_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DirectConnectGatewayReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IConnectionRef")
class IConnectionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Connection.'''

    @builtins.property
    @jsii.member(jsii_name="connectionRef")
    def connection_ref(self) -> "ConnectionReference":
        '''A reference to a Connection resource.'''
        ...


class _IConnectionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Connection.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IConnectionRef"

    @builtins.property
    @jsii.member(jsii_name="connectionRef")
    def connection_ref(self) -> "ConnectionReference":
        '''A reference to a Connection resource.'''
        return typing.cast("ConnectionReference", jsii.get(self, "connectionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConnectionRef).__jsii_proxy_class__ = lambda : _IConnectionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IDirectConnectGatewayAssociationRef"
)
class IDirectConnectGatewayAssociationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DirectConnectGatewayAssociation.'''

    @builtins.property
    @jsii.member(jsii_name="directConnectGatewayAssociationRef")
    def direct_connect_gateway_association_ref(
        self,
    ) -> "DirectConnectGatewayAssociationReference":
        '''A reference to a DirectConnectGatewayAssociation resource.'''
        ...


class _IDirectConnectGatewayAssociationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DirectConnectGatewayAssociation.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IDirectConnectGatewayAssociationRef"

    @builtins.property
    @jsii.member(jsii_name="directConnectGatewayAssociationRef")
    def direct_connect_gateway_association_ref(
        self,
    ) -> "DirectConnectGatewayAssociationReference":
        '''A reference to a DirectConnectGatewayAssociation resource.'''
        return typing.cast("DirectConnectGatewayAssociationReference", jsii.get(self, "directConnectGatewayAssociationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDirectConnectGatewayAssociationRef).__jsii_proxy_class__ = lambda : _IDirectConnectGatewayAssociationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IDirectConnectGatewayRef"
)
class IDirectConnectGatewayRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DirectConnectGateway.'''

    @builtins.property
    @jsii.member(jsii_name="directConnectGatewayRef")
    def direct_connect_gateway_ref(self) -> "DirectConnectGatewayReference":
        '''A reference to a DirectConnectGateway resource.'''
        ...


class _IDirectConnectGatewayRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DirectConnectGateway.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IDirectConnectGatewayRef"

    @builtins.property
    @jsii.member(jsii_name="directConnectGatewayRef")
    def direct_connect_gateway_ref(self) -> "DirectConnectGatewayReference":
        '''A reference to a DirectConnectGateway resource.'''
        return typing.cast("DirectConnectGatewayReference", jsii.get(self, "directConnectGatewayRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDirectConnectGatewayRef).__jsii_proxy_class__ = lambda : _IDirectConnectGatewayRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_directconnect.ILagRef")
class ILagRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Lag.'''

    @builtins.property
    @jsii.member(jsii_name="lagRef")
    def lag_ref(self) -> "LagReference":
        '''A reference to a Lag resource.'''
        ...


class _ILagRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Lag.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.ILagRef"

    @builtins.property
    @jsii.member(jsii_name="lagRef")
    def lag_ref(self) -> "LagReference":
        '''A reference to a Lag resource.'''
        return typing.cast("LagReference", jsii.get(self, "lagRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILagRef).__jsii_proxy_class__ = lambda : _ILagRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IPrivateVirtualInterfaceRef"
)
class IPrivateVirtualInterfaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PrivateVirtualInterface.'''

    @builtins.property
    @jsii.member(jsii_name="privateVirtualInterfaceRef")
    def private_virtual_interface_ref(self) -> "PrivateVirtualInterfaceReference":
        '''A reference to a PrivateVirtualInterface resource.'''
        ...


class _IPrivateVirtualInterfaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PrivateVirtualInterface.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IPrivateVirtualInterfaceRef"

    @builtins.property
    @jsii.member(jsii_name="privateVirtualInterfaceRef")
    def private_virtual_interface_ref(self) -> "PrivateVirtualInterfaceReference":
        '''A reference to a PrivateVirtualInterface resource.'''
        return typing.cast("PrivateVirtualInterfaceReference", jsii.get(self, "privateVirtualInterfaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPrivateVirtualInterfaceRef).__jsii_proxy_class__ = lambda : _IPrivateVirtualInterfaceRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IPublicVirtualInterfaceRef"
)
class IPublicVirtualInterfaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PublicVirtualInterface.'''

    @builtins.property
    @jsii.member(jsii_name="publicVirtualInterfaceRef")
    def public_virtual_interface_ref(self) -> "PublicVirtualInterfaceReference":
        '''A reference to a PublicVirtualInterface resource.'''
        ...


class _IPublicVirtualInterfaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PublicVirtualInterface.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IPublicVirtualInterfaceRef"

    @builtins.property
    @jsii.member(jsii_name="publicVirtualInterfaceRef")
    def public_virtual_interface_ref(self) -> "PublicVirtualInterfaceReference":
        '''A reference to a PublicVirtualInterface resource.'''
        return typing.cast("PublicVirtualInterfaceReference", jsii.get(self, "publicVirtualInterfaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPublicVirtualInterfaceRef).__jsii_proxy_class__ = lambda : _IPublicVirtualInterfaceRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.IResiliencyGroupRef"
)
class IResiliencyGroupRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResiliencyGroup.'''

    @builtins.property
    @jsii.member(jsii_name="resiliencyGroupRef")
    def resiliency_group_ref(self) -> "ResiliencyGroupReference":
        '''A reference to a ResiliencyGroup resource.'''
        ...


class _IResiliencyGroupRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResiliencyGroup.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.IResiliencyGroupRef"

    @builtins.property
    @jsii.member(jsii_name="resiliencyGroupRef")
    def resiliency_group_ref(self) -> "ResiliencyGroupReference":
        '''A reference to a ResiliencyGroup resource.'''
        return typing.cast("ResiliencyGroupReference", jsii.get(self, "resiliencyGroupRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResiliencyGroupRef).__jsii_proxy_class__ = lambda : _IResiliencyGroupRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.ITransitVirtualInterfaceRef"
)
class ITransitVirtualInterfaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a TransitVirtualInterface.'''

    @builtins.property
    @jsii.member(jsii_name="transitVirtualInterfaceRef")
    def transit_virtual_interface_ref(self) -> "TransitVirtualInterfaceReference":
        '''A reference to a TransitVirtualInterface resource.'''
        ...


class _ITransitVirtualInterfaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a TransitVirtualInterface.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_directconnect.ITransitVirtualInterfaceRef"

    @builtins.property
    @jsii.member(jsii_name="transitVirtualInterfaceRef")
    def transit_virtual_interface_ref(self) -> "TransitVirtualInterfaceReference":
        '''A reference to a TransitVirtualInterface resource.'''
        return typing.cast("TransitVirtualInterfaceReference", jsii.get(self, "transitVirtualInterfaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITransitVirtualInterfaceRef).__jsii_proxy_class__ = lambda : _ITransitVirtualInterfaceRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.LagReference",
    jsii_struct_bases=[],
    name_mapping={"lag_arn": "lagArn"},
)
class LagReference:
    def __init__(self, *, lag_arn: builtins.str) -> None:
        '''A reference to a Lag resource.

        :param lag_arn: The LagArn of the Lag resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            lag_reference = interfaces_directconnect.LagReference(
                lag_arn="lagArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c3bd2fbb85a32e0d60c41201599e82cea45179c54b82c95d72bfb2343ee49e91)
            check_type(argname="argument lag_arn", value=lag_arn, expected_type=type_hints["lag_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "lag_arn": lag_arn,
        }

    @builtins.property
    def lag_arn(self) -> builtins.str:
        '''The LagArn of the Lag resource.'''
        result = self._values.get("lag_arn")
        assert result is not None, "Required property 'lag_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LagReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.PrivateVirtualInterfaceReference",
    jsii_struct_bases=[],
    name_mapping={
        "virtual_interface_arn": "virtualInterfaceArn",
        "virtual_interface_id": "virtualInterfaceId",
    },
)
class PrivateVirtualInterfaceReference:
    def __init__(
        self,
        *,
        virtual_interface_arn: builtins.str,
        virtual_interface_id: builtins.str,
    ) -> None:
        '''A reference to a PrivateVirtualInterface resource.

        :param virtual_interface_arn: The VirtualInterfaceArn of the PrivateVirtualInterface resource.
        :param virtual_interface_id: The VirtualInterfaceId of the PrivateVirtualInterface resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            private_virtual_interface_reference = interfaces_directconnect.PrivateVirtualInterfaceReference(
                virtual_interface_arn="virtualInterfaceArn",
                virtual_interface_id="virtualInterfaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__be51fcf63a03cda0880ab055396fd4350c986ed29b67b2fe9ccbe13bd7eef635)
            check_type(argname="argument virtual_interface_arn", value=virtual_interface_arn, expected_type=type_hints["virtual_interface_arn"])
            check_type(argname="argument virtual_interface_id", value=virtual_interface_id, expected_type=type_hints["virtual_interface_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "virtual_interface_arn": virtual_interface_arn,
            "virtual_interface_id": virtual_interface_id,
        }

    @builtins.property
    def virtual_interface_arn(self) -> builtins.str:
        '''The VirtualInterfaceArn of the PrivateVirtualInterface resource.'''
        result = self._values.get("virtual_interface_arn")
        assert result is not None, "Required property 'virtual_interface_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def virtual_interface_id(self) -> builtins.str:
        '''The VirtualInterfaceId of the PrivateVirtualInterface resource.'''
        result = self._values.get("virtual_interface_id")
        assert result is not None, "Required property 'virtual_interface_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PrivateVirtualInterfaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.PublicVirtualInterfaceReference",
    jsii_struct_bases=[],
    name_mapping={
        "virtual_interface_arn": "virtualInterfaceArn",
        "virtual_interface_id": "virtualInterfaceId",
    },
)
class PublicVirtualInterfaceReference:
    def __init__(
        self,
        *,
        virtual_interface_arn: builtins.str,
        virtual_interface_id: builtins.str,
    ) -> None:
        '''A reference to a PublicVirtualInterface resource.

        :param virtual_interface_arn: The VirtualInterfaceArn of the PublicVirtualInterface resource.
        :param virtual_interface_id: The VirtualInterfaceId of the PublicVirtualInterface resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            public_virtual_interface_reference = interfaces_directconnect.PublicVirtualInterfaceReference(
                virtual_interface_arn="virtualInterfaceArn",
                virtual_interface_id="virtualInterfaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__931652cc8f8bd991d36eef258ac37b8e6d4b98d35ddec1b4412f379d31da0806)
            check_type(argname="argument virtual_interface_arn", value=virtual_interface_arn, expected_type=type_hints["virtual_interface_arn"])
            check_type(argname="argument virtual_interface_id", value=virtual_interface_id, expected_type=type_hints["virtual_interface_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "virtual_interface_arn": virtual_interface_arn,
            "virtual_interface_id": virtual_interface_id,
        }

    @builtins.property
    def virtual_interface_arn(self) -> builtins.str:
        '''The VirtualInterfaceArn of the PublicVirtualInterface resource.'''
        result = self._values.get("virtual_interface_arn")
        assert result is not None, "Required property 'virtual_interface_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def virtual_interface_id(self) -> builtins.str:
        '''The VirtualInterfaceId of the PublicVirtualInterface resource.'''
        result = self._values.get("virtual_interface_id")
        assert result is not None, "Required property 'virtual_interface_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PublicVirtualInterfaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.ResiliencyGroupReference",
    jsii_struct_bases=[],
    name_mapping={"resiliency_group_arn": "resiliencyGroupArn"},
)
class ResiliencyGroupReference:
    def __init__(self, *, resiliency_group_arn: builtins.str) -> None:
        '''A reference to a ResiliencyGroup resource.

        :param resiliency_group_arn: The ResiliencyGroupArn of the ResiliencyGroup resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            resiliency_group_reference = interfaces_directconnect.ResiliencyGroupReference(
                resiliency_group_arn="resiliencyGroupArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0b108aa72e73ef9dec298188bfcedae19b18ed9a8f9701ccf1cd14ea3c27b901)
            check_type(argname="argument resiliency_group_arn", value=resiliency_group_arn, expected_type=type_hints["resiliency_group_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resiliency_group_arn": resiliency_group_arn,
        }

    @builtins.property
    def resiliency_group_arn(self) -> builtins.str:
        '''The ResiliencyGroupArn of the ResiliencyGroup resource.'''
        result = self._values.get("resiliency_group_arn")
        assert result is not None, "Required property 'resiliency_group_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResiliencyGroupReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_directconnect.TransitVirtualInterfaceReference",
    jsii_struct_bases=[],
    name_mapping={
        "virtual_interface_arn": "virtualInterfaceArn",
        "virtual_interface_id": "virtualInterfaceId",
    },
)
class TransitVirtualInterfaceReference:
    def __init__(
        self,
        *,
        virtual_interface_arn: builtins.str,
        virtual_interface_id: builtins.str,
    ) -> None:
        '''A reference to a TransitVirtualInterface resource.

        :param virtual_interface_arn: The VirtualInterfaceArn of the TransitVirtualInterface resource.
        :param virtual_interface_id: The VirtualInterfaceId of the TransitVirtualInterface resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_directconnect as interfaces_directconnect
            
            transit_virtual_interface_reference = interfaces_directconnect.TransitVirtualInterfaceReference(
                virtual_interface_arn="virtualInterfaceArn",
                virtual_interface_id="virtualInterfaceId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0705d8064ea639011f2ee10d0baa0493bf0fc5c5bc6553bf778c002e716eaaa9)
            check_type(argname="argument virtual_interface_arn", value=virtual_interface_arn, expected_type=type_hints["virtual_interface_arn"])
            check_type(argname="argument virtual_interface_id", value=virtual_interface_id, expected_type=type_hints["virtual_interface_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "virtual_interface_arn": virtual_interface_arn,
            "virtual_interface_id": virtual_interface_id,
        }

    @builtins.property
    def virtual_interface_arn(self) -> builtins.str:
        '''The VirtualInterfaceArn of the TransitVirtualInterface resource.'''
        result = self._values.get("virtual_interface_arn")
        assert result is not None, "Required property 'virtual_interface_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def virtual_interface_id(self) -> builtins.str:
        '''The VirtualInterfaceId of the TransitVirtualInterface resource.'''
        result = self._values.get("virtual_interface_id")
        assert result is not None, "Required property 'virtual_interface_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TransitVirtualInterfaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ConnectionReference",
    "DirectConnectGatewayAssociationReference",
    "DirectConnectGatewayReference",
    "IConnectionRef",
    "IDirectConnectGatewayAssociationRef",
    "IDirectConnectGatewayRef",
    "ILagRef",
    "IPrivateVirtualInterfaceRef",
    "IPublicVirtualInterfaceRef",
    "IResiliencyGroupRef",
    "ITransitVirtualInterfaceRef",
    "LagReference",
    "PrivateVirtualInterfaceReference",
    "PublicVirtualInterfaceReference",
    "ResiliencyGroupReference",
    "TransitVirtualInterfaceReference",
]

publication.publish()

def _typecheckingstub__ecc1baa45366df795416273ab50a10d994aba4b4bd3eaea1aad1724372ad7c0d(
    *,
    connection_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5f3e59a2b0118d3f066d12696601397ea35c407bdf689d829eaad636f9e6defc(
    *,
    association_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c20f5c45ba60148433cd3c2e5af50999fe635c2e2e52eb9663f1741bd2a2b423(
    *,
    direct_connect_gateway_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c3bd2fbb85a32e0d60c41201599e82cea45179c54b82c95d72bfb2343ee49e91(
    *,
    lag_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__be51fcf63a03cda0880ab055396fd4350c986ed29b67b2fe9ccbe13bd7eef635(
    *,
    virtual_interface_arn: builtins.str,
    virtual_interface_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__931652cc8f8bd991d36eef258ac37b8e6d4b98d35ddec1b4412f379d31da0806(
    *,
    virtual_interface_arn: builtins.str,
    virtual_interface_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0b108aa72e73ef9dec298188bfcedae19b18ed9a8f9701ccf1cd14ea3c27b901(
    *,
    resiliency_group_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0705d8064ea639011f2ee10d0baa0493bf0fc5c5bc6553bf778c002e716eaaa9(
    *,
    virtual_interface_arn: builtins.str,
    virtual_interface_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IConnectionRef, IDirectConnectGatewayAssociationRef, IDirectConnectGatewayRef, ILagRef, IPrivateVirtualInterfaceRef, IPublicVirtualInterfaceRef, IResiliencyGroupRef, ITransitVirtualInterfaceRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
