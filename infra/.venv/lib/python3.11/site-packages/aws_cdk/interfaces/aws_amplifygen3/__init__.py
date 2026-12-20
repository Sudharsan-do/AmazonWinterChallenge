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
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.AppReference",
    jsii_struct_bases=[],
    name_mapping={"app_arn": "appArn"},
)
class AppReference:
    def __init__(self, *, app_arn: builtins.str) -> None:
        '''A reference to a App resource.

        :param app_arn: The AppArn of the App resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            app_reference = interfaces_amplifygen3.AppReference(
                app_arn="appArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8289dcc2d24b4b2d3558b1d69b688f399bcc5bf5b2aae3635c8b0a31693af5b9)
            check_type(argname="argument app_arn", value=app_arn, expected_type=type_hints["app_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_arn": app_arn,
        }

    @builtins.property
    def app_arn(self) -> builtins.str:
        '''The AppArn of the App resource.'''
        result = self._values.get("app_arn")
        assert result is not None, "Required property 'app_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AppReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.DomainAssociationReference",
    jsii_struct_bases=[],
    name_mapping={"domain_association_arn": "domainAssociationArn"},
)
class DomainAssociationReference:
    def __init__(self, *, domain_association_arn: builtins.str) -> None:
        '''A reference to a DomainAssociation resource.

        :param domain_association_arn: The DomainAssociationArn of the DomainAssociation resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            domain_association_reference = interfaces_amplifygen3.DomainAssociationReference(
                domain_association_arn="domainAssociationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__46142ce85ab6b095306d0f0b1386d92174e638048e560dfc5a1232d30769d726)
            check_type(argname="argument domain_association_arn", value=domain_association_arn, expected_type=type_hints["domain_association_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_association_arn": domain_association_arn,
        }

    @builtins.property
    def domain_association_arn(self) -> builtins.str:
        '''The DomainAssociationArn of the DomainAssociation resource.'''
        result = self._values.get("domain_association_arn")
        assert result is not None, "Required property 'domain_association_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainAssociationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.EnvironmentReference",
    jsii_struct_bases=[],
    name_mapping={"environment_arn": "environmentArn"},
)
class EnvironmentReference:
    def __init__(self, *, environment_arn: builtins.str) -> None:
        '''A reference to a Environment resource.

        :param environment_arn: The EnvironmentArn of the Environment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            environment_reference = interfaces_amplifygen3.EnvironmentReference(
                environment_arn="environmentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3a110c2cb217e73df94eb227fb616e57e821d49ad7247ed06c4d7d51a457dc8e)
            check_type(argname="argument environment_arn", value=environment_arn, expected_type=type_hints["environment_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "environment_arn": environment_arn,
        }

    @builtins.property
    def environment_arn(self) -> builtins.str:
        '''The EnvironmentArn of the Environment resource.'''
        result = self._values.get("environment_arn")
        assert result is not None, "Required property 'environment_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EnvironmentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IAppRef")
class IAppRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a App.'''

    @builtins.property
    @jsii.member(jsii_name="appRef")
    def app_ref(self) -> "AppReference":
        '''A reference to a App resource.'''
        ...


class _IAppRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a App.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.IAppRef"

    @builtins.property
    @jsii.member(jsii_name="appRef")
    def app_ref(self) -> "AppReference":
        '''A reference to a App resource.'''
        return typing.cast("AppReference", jsii.get(self, "appRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAppRef).__jsii_proxy_class__ = lambda : _IAppRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IDomainAssociationRef"
)
class IDomainAssociationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DomainAssociation.'''

    @builtins.property
    @jsii.member(jsii_name="domainAssociationRef")
    def domain_association_ref(self) -> "DomainAssociationReference":
        '''A reference to a DomainAssociation resource.'''
        ...


class _IDomainAssociationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DomainAssociation.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.IDomainAssociationRef"

    @builtins.property
    @jsii.member(jsii_name="domainAssociationRef")
    def domain_association_ref(self) -> "DomainAssociationReference":
        '''A reference to a DomainAssociation resource.'''
        return typing.cast("DomainAssociationReference", jsii.get(self, "domainAssociationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainAssociationRef).__jsii_proxy_class__ = lambda : _IDomainAssociationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IEnvironmentRef")
class IEnvironmentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Environment.'''

    @builtins.property
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "EnvironmentReference":
        '''A reference to a Environment resource.'''
        ...


class _IEnvironmentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Environment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.IEnvironmentRef"

    @builtins.property
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "EnvironmentReference":
        '''A reference to a Environment resource.'''
        return typing.cast("EnvironmentReference", jsii.get(self, "environmentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEnvironmentRef).__jsii_proxy_class__ = lambda : _IEnvironmentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IIntegrationConfigurationRef"
)
class IIntegrationConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a IntegrationConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="integrationConfigurationRef")
    def integration_configuration_ref(self) -> "IntegrationConfigurationReference":
        '''A reference to a IntegrationConfiguration resource.'''
        ...


class _IIntegrationConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a IntegrationConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.IIntegrationConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="integrationConfigurationRef")
    def integration_configuration_ref(self) -> "IntegrationConfigurationReference":
        '''A reference to a IntegrationConfiguration resource.'''
        return typing.cast("IntegrationConfigurationReference", jsii.get(self, "integrationConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IIntegrationConfigurationRef).__jsii_proxy_class__ = lambda : _IIntegrationConfigurationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IIntegrationConnectionRef"
)
class IIntegrationConnectionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a IntegrationConnection.'''

    @builtins.property
    @jsii.member(jsii_name="integrationConnectionRef")
    def integration_connection_ref(self) -> "IntegrationConnectionReference":
        '''A reference to a IntegrationConnection resource.'''
        ...


class _IIntegrationConnectionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a IntegrationConnection.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.IIntegrationConnectionRef"

    @builtins.property
    @jsii.member(jsii_name="integrationConnectionRef")
    def integration_connection_ref(self) -> "IntegrationConnectionReference":
        '''A reference to a IntegrationConnection resource.'''
        return typing.cast("IntegrationConnectionReference", jsii.get(self, "integrationConnectionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IIntegrationConnectionRef).__jsii_proxy_class__ = lambda : _IIntegrationConnectionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.INetworkConnectorRef"
)
class INetworkConnectorRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a NetworkConnector.'''

    @builtins.property
    @jsii.member(jsii_name="networkConnectorRef")
    def network_connector_ref(self) -> "NetworkConnectorReference":
        '''A reference to a NetworkConnector resource.'''
        ...


class _INetworkConnectorRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a NetworkConnector.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_amplifygen3.INetworkConnectorRef"

    @builtins.property
    @jsii.member(jsii_name="networkConnectorRef")
    def network_connector_ref(self) -> "NetworkConnectorReference":
        '''A reference to a NetworkConnector resource.'''
        return typing.cast("NetworkConnectorReference", jsii.get(self, "networkConnectorRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INetworkConnectorRef).__jsii_proxy_class__ = lambda : _INetworkConnectorRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IntegrationConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={
        "integration_arn": "integrationArn",
        "integration_name": "integrationName",
    },
)
class IntegrationConfigurationReference:
    def __init__(
        self,
        *,
        integration_arn: builtins.str,
        integration_name: builtins.str,
    ) -> None:
        '''A reference to a IntegrationConfiguration resource.

        :param integration_arn: The IntegrationArn of the IntegrationConfiguration resource.
        :param integration_name: The IntegrationName of the IntegrationConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            integration_configuration_reference = interfaces_amplifygen3.IntegrationConfigurationReference(
                integration_arn="integrationArn",
                integration_name="integrationName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b58ec103df88c3d4eac39153f2d7ea64dc35d53eba49e608a3ff01e9457245d3)
            check_type(argname="argument integration_arn", value=integration_arn, expected_type=type_hints["integration_arn"])
            check_type(argname="argument integration_name", value=integration_name, expected_type=type_hints["integration_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "integration_arn": integration_arn,
            "integration_name": integration_name,
        }

    @builtins.property
    def integration_arn(self) -> builtins.str:
        '''The IntegrationArn of the IntegrationConfiguration resource.'''
        result = self._values.get("integration_arn")
        assert result is not None, "Required property 'integration_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def integration_name(self) -> builtins.str:
        '''The IntegrationName of the IntegrationConfiguration resource.'''
        result = self._values.get("integration_name")
        assert result is not None, "Required property 'integration_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "IntegrationConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.IntegrationConnectionReference",
    jsii_struct_bases=[],
    name_mapping={"connection_id": "connectionId"},
)
class IntegrationConnectionReference:
    def __init__(self, *, connection_id: builtins.str) -> None:
        '''A reference to a IntegrationConnection resource.

        :param connection_id: The ConnectionId of the IntegrationConnection resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            integration_connection_reference = interfaces_amplifygen3.IntegrationConnectionReference(
                connection_id="connectionId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ccac329a34b2a377963b9bfbb7765f13f12ff76712d201ba131ad8081ce39b77)
            check_type(argname="argument connection_id", value=connection_id, expected_type=type_hints["connection_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "connection_id": connection_id,
        }

    @builtins.property
    def connection_id(self) -> builtins.str:
        '''The ConnectionId of the IntegrationConnection resource.'''
        result = self._values.get("connection_id")
        assert result is not None, "Required property 'connection_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "IntegrationConnectionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_amplifygen3.NetworkConnectorReference",
    jsii_struct_bases=[],
    name_mapping={"network_connector_arn": "networkConnectorArn"},
)
class NetworkConnectorReference:
    def __init__(self, *, network_connector_arn: builtins.str) -> None:
        '''A reference to a NetworkConnector resource.

        :param network_connector_arn: The NetworkConnectorArn of the NetworkConnector resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_amplifygen3 as interfaces_amplifygen3
            
            network_connector_reference = interfaces_amplifygen3.NetworkConnectorReference(
                network_connector_arn="networkConnectorArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2140d0233c310ea18f4bbf736184d8e06198dcdeaf12ee91cd264dffca96c849)
            check_type(argname="argument network_connector_arn", value=network_connector_arn, expected_type=type_hints["network_connector_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "network_connector_arn": network_connector_arn,
        }

    @builtins.property
    def network_connector_arn(self) -> builtins.str:
        '''The NetworkConnectorArn of the NetworkConnector resource.'''
        result = self._values.get("network_connector_arn")
        assert result is not None, "Required property 'network_connector_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NetworkConnectorReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AppReference",
    "DomainAssociationReference",
    "EnvironmentReference",
    "IAppRef",
    "IDomainAssociationRef",
    "IEnvironmentRef",
    "IIntegrationConfigurationRef",
    "IIntegrationConnectionRef",
    "INetworkConnectorRef",
    "IntegrationConfigurationReference",
    "IntegrationConnectionReference",
    "NetworkConnectorReference",
]

publication.publish()

def _typecheckingstub__8289dcc2d24b4b2d3558b1d69b688f399bcc5bf5b2aae3635c8b0a31693af5b9(
    *,
    app_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__46142ce85ab6b095306d0f0b1386d92174e638048e560dfc5a1232d30769d726(
    *,
    domain_association_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3a110c2cb217e73df94eb227fb616e57e821d49ad7247ed06c4d7d51a457dc8e(
    *,
    environment_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b58ec103df88c3d4eac39153f2d7ea64dc35d53eba49e608a3ff01e9457245d3(
    *,
    integration_arn: builtins.str,
    integration_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ccac329a34b2a377963b9bfbb7765f13f12ff76712d201ba131ad8081ce39b77(
    *,
    connection_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2140d0233c310ea18f4bbf736184d8e06198dcdeaf12ee91cd264dffca96c849(
    *,
    network_connector_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAppRef, IDomainAssociationRef, IEnvironmentRef, IIntegrationConfigurationRef, IIntegrationConnectionRef, INetworkConnectorRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
