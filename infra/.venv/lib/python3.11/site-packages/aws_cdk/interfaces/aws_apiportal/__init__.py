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
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.DiscoveryConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"discovery_configuration_arn": "discoveryConfigurationArn"},
)
class DiscoveryConfigurationReference:
    def __init__(self, *, discovery_configuration_arn: builtins.str) -> None:
        '''A reference to a DiscoveryConfiguration resource.

        :param discovery_configuration_arn: The Arn of the DiscoveryConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            discovery_configuration_reference = interfaces_apiportal.DiscoveryConfigurationReference(
                discovery_configuration_arn="discoveryConfigurationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__69376e2370211da53c2fc9f50902f148d87125d1e903c10f0814e5d9fef6eea2)
            check_type(argname="argument discovery_configuration_arn", value=discovery_configuration_arn, expected_type=type_hints["discovery_configuration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "discovery_configuration_arn": discovery_configuration_arn,
        }

    @builtins.property
    def discovery_configuration_arn(self) -> builtins.str:
        '''The Arn of the DiscoveryConfiguration resource.'''
        result = self._values.get("discovery_configuration_arn")
        assert result is not None, "Required property 'discovery_configuration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DiscoveryConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.DiscoveryEnablementReference",
    jsii_struct_bases=[],
    name_mapping={"discovery_enablement_id": "discoveryEnablementId"},
)
class DiscoveryEnablementReference:
    def __init__(self, *, discovery_enablement_id: builtins.str) -> None:
        '''A reference to a DiscoveryEnablement resource.

        :param discovery_enablement_id: The Id of the DiscoveryEnablement resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            discovery_enablement_reference = interfaces_apiportal.DiscoveryEnablementReference(
                discovery_enablement_id="discoveryEnablementId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__55ff3081f9508b05eeffa25d603549fcd1241e0336deb53a3956e0facf708952)
            check_type(argname="argument discovery_enablement_id", value=discovery_enablement_id, expected_type=type_hints["discovery_enablement_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "discovery_enablement_id": discovery_enablement_id,
        }

    @builtins.property
    def discovery_enablement_id(self) -> builtins.str:
        '''The Id of the DiscoveryEnablement resource.'''
        result = self._values.get("discovery_enablement_id")
        assert result is not None, "Required property 'discovery_enablement_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DiscoveryEnablementReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IDiscoveryConfigurationRef"
)
class IDiscoveryConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DiscoveryConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="discoveryConfigurationRef")
    def discovery_configuration_ref(self) -> "DiscoveryConfigurationReference":
        '''A reference to a DiscoveryConfiguration resource.'''
        ...


class _IDiscoveryConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DiscoveryConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IDiscoveryConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="discoveryConfigurationRef")
    def discovery_configuration_ref(self) -> "DiscoveryConfigurationReference":
        '''A reference to a DiscoveryConfiguration resource.'''
        return typing.cast("DiscoveryConfigurationReference", jsii.get(self, "discoveryConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDiscoveryConfigurationRef).__jsii_proxy_class__ = lambda : _IDiscoveryConfigurationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IDiscoveryEnablementRef"
)
class IDiscoveryEnablementRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DiscoveryEnablement.'''

    @builtins.property
    @jsii.member(jsii_name="discoveryEnablementRef")
    def discovery_enablement_ref(self) -> "DiscoveryEnablementReference":
        '''A reference to a DiscoveryEnablement resource.'''
        ...


class _IDiscoveryEnablementRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DiscoveryEnablement.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IDiscoveryEnablementRef"

    @builtins.property
    @jsii.member(jsii_name="discoveryEnablementRef")
    def discovery_enablement_ref(self) -> "DiscoveryEnablementReference":
        '''A reference to a DiscoveryEnablement resource.'''
        return typing.cast("DiscoveryEnablementReference", jsii.get(self, "discoveryEnablementRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDiscoveryEnablementRef).__jsii_proxy_class__ = lambda : _IDiscoveryEnablementRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IManagedApiRef")
class IManagedApiRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ManagedApi.'''

    @builtins.property
    @jsii.member(jsii_name="managedApiRef")
    def managed_api_ref(self) -> "ManagedApiReference":
        '''A reference to a ManagedApi resource.'''
        ...


class _IManagedApiRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ManagedApi.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IManagedApiRef"

    @builtins.property
    @jsii.member(jsii_name="managedApiRef")
    def managed_api_ref(self) -> "ManagedApiReference":
        '''A reference to a ManagedApi resource.'''
        return typing.cast("ManagedApiReference", jsii.get(self, "managedApiRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IManagedApiRef).__jsii_proxy_class__ = lambda : _IManagedApiRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IOrganizationDiscoveryConfigurationRef"
)
class IOrganizationDiscoveryConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OrganizationDiscoveryConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="organizationDiscoveryConfigurationRef")
    def organization_discovery_configuration_ref(
        self,
    ) -> "OrganizationDiscoveryConfigurationReference":
        '''A reference to a OrganizationDiscoveryConfiguration resource.'''
        ...


class _IOrganizationDiscoveryConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OrganizationDiscoveryConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IOrganizationDiscoveryConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="organizationDiscoveryConfigurationRef")
    def organization_discovery_configuration_ref(
        self,
    ) -> "OrganizationDiscoveryConfigurationReference":
        '''A reference to a OrganizationDiscoveryConfiguration resource.'''
        return typing.cast("OrganizationDiscoveryConfigurationReference", jsii.get(self, "organizationDiscoveryConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOrganizationDiscoveryConfigurationRef).__jsii_proxy_class__ = lambda : _IOrganizationDiscoveryConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IPortalPublicationRef")
class IPortalPublicationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PortalPublication.'''

    @builtins.property
    @jsii.member(jsii_name="portalPublicationRef")
    def portal_publication_ref(self) -> "PortalPublicationReference":
        '''A reference to a PortalPublication resource.'''
        ...


class _IPortalPublicationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PortalPublication.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IPortalPublicationRef"

    @builtins.property
    @jsii.member(jsii_name="portalPublicationRef")
    def portal_publication_ref(self) -> "PortalPublicationReference":
        '''A reference to a PortalPublication resource.'''
        return typing.cast("PortalPublicationReference", jsii.get(self, "portalPublicationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPortalPublicationRef).__jsii_proxy_class__ = lambda : _IPortalPublicationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IPortalRef")
class IPortalRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Portal.'''

    @builtins.property
    @jsii.member(jsii_name="portalRef")
    def portal_ref(self) -> "PortalReference":
        '''A reference to a Portal resource.'''
        ...


class _IPortalRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Portal.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IPortalRef"

    @builtins.property
    @jsii.member(jsii_name="portalRef")
    def portal_ref(self) -> "PortalReference":
        '''A reference to a Portal resource.'''
        return typing.cast("PortalReference", jsii.get(self, "portalRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPortalRef).__jsii_proxy_class__ = lambda : _IPortalRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductApiPageRef")
class IProductApiPageRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProductApiPage.'''

    @builtins.property
    @jsii.member(jsii_name="productApiPageRef")
    def product_api_page_ref(self) -> "ProductApiPageReference":
        '''A reference to a ProductApiPage resource.'''
        ...


class _IProductApiPageRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProductApiPage.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductApiPageRef"

    @builtins.property
    @jsii.member(jsii_name="productApiPageRef")
    def product_api_page_ref(self) -> "ProductApiPageReference":
        '''A reference to a ProductApiPage resource.'''
        return typing.cast("ProductApiPageReference", jsii.get(self, "productApiPageRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductApiPageRef).__jsii_proxy_class__ = lambda : _IProductApiPageRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductDisplayOrderRef"
)
class IProductDisplayOrderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProductDisplayOrder.'''

    @builtins.property
    @jsii.member(jsii_name="productDisplayOrderRef")
    def product_display_order_ref(self) -> "ProductDisplayOrderReference":
        '''A reference to a ProductDisplayOrder resource.'''
        ...


class _IProductDisplayOrderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProductDisplayOrder.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductDisplayOrderRef"

    @builtins.property
    @jsii.member(jsii_name="productDisplayOrderRef")
    def product_display_order_ref(self) -> "ProductDisplayOrderReference":
        '''A reference to a ProductDisplayOrder resource.'''
        return typing.cast("ProductDisplayOrderReference", jsii.get(self, "productDisplayOrderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductDisplayOrderRef).__jsii_proxy_class__ = lambda : _IProductDisplayOrderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductManagedApiAssociationRef"
)
class IProductManagedApiAssociationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProductManagedApiAssociation.'''

    @builtins.property
    @jsii.member(jsii_name="productManagedApiAssociationRef")
    def product_managed_api_association_ref(
        self,
    ) -> "ProductManagedApiAssociationReference":
        '''A reference to a ProductManagedApiAssociation resource.'''
        ...


class _IProductManagedApiAssociationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProductManagedApiAssociation.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductManagedApiAssociationRef"

    @builtins.property
    @jsii.member(jsii_name="productManagedApiAssociationRef")
    def product_managed_api_association_ref(
        self,
    ) -> "ProductManagedApiAssociationReference":
        '''A reference to a ProductManagedApiAssociation resource.'''
        return typing.cast("ProductManagedApiAssociationReference", jsii.get(self, "productManagedApiAssociationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductManagedApiAssociationRef).__jsii_proxy_class__ = lambda : _IProductManagedApiAssociationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductPageRef")
class IProductPageRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProductPage.'''

    @builtins.property
    @jsii.member(jsii_name="productPageRef")
    def product_page_ref(self) -> "ProductPageReference":
        '''A reference to a ProductPage resource.'''
        ...


class _IProductPageRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProductPage.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductPageRef"

    @builtins.property
    @jsii.member(jsii_name="productPageRef")
    def product_page_ref(self) -> "ProductPageReference":
        '''A reference to a ProductPage resource.'''
        return typing.cast("ProductPageReference", jsii.get(self, "productPageRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductPageRef).__jsii_proxy_class__ = lambda : _IProductPageRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductRef")
class IProductRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Product.'''

    @builtins.property
    @jsii.member(jsii_name="productRef")
    def product_ref(self) -> "ProductReference":
        '''A reference to a Product resource.'''
        ...


class _IProductRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Product.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductRef"

    @builtins.property
    @jsii.member(jsii_name="productRef")
    def product_ref(self) -> "ProductReference":
        '''A reference to a Product resource.'''
        return typing.cast("ProductReference", jsii.get(self, "productRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductRef).__jsii_proxy_class__ = lambda : _IProductRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.IProductSharingPolicyRef"
)
class IProductSharingPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProductSharingPolicy.'''

    @builtins.property
    @jsii.member(jsii_name="productSharingPolicyRef")
    def product_sharing_policy_ref(self) -> "ProductSharingPolicyReference":
        '''A reference to a ProductSharingPolicy resource.'''
        ...


class _IProductSharingPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProductSharingPolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_apiportal.IProductSharingPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="productSharingPolicyRef")
    def product_sharing_policy_ref(self) -> "ProductSharingPolicyReference":
        '''A reference to a ProductSharingPolicy resource.'''
        return typing.cast("ProductSharingPolicyReference", jsii.get(self, "productSharingPolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProductSharingPolicyRef).__jsii_proxy_class__ = lambda : _IProductSharingPolicyRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ManagedApiReference",
    jsii_struct_bases=[],
    name_mapping={"managed_api_arn": "managedApiArn"},
)
class ManagedApiReference:
    def __init__(self, *, managed_api_arn: builtins.str) -> None:
        '''A reference to a ManagedApi resource.

        :param managed_api_arn: The ManagedApiArn of the ManagedApi resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            managed_api_reference = interfaces_apiportal.ManagedApiReference(
                managed_api_arn="managedApiArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__59224ded10798e4fb01b37918a66b28d9708c4577c2cbd51b45d8406b40d4178)
            check_type(argname="argument managed_api_arn", value=managed_api_arn, expected_type=type_hints["managed_api_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "managed_api_arn": managed_api_arn,
        }

    @builtins.property
    def managed_api_arn(self) -> builtins.str:
        '''The ManagedApiArn of the ManagedApi resource.'''
        result = self._values.get("managed_api_arn")
        assert result is not None, "Required property 'managed_api_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ManagedApiReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.OrganizationDiscoveryConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={
        "organization_discovery_configuration_arn": "organizationDiscoveryConfigurationArn",
    },
)
class OrganizationDiscoveryConfigurationReference:
    def __init__(
        self,
        *,
        organization_discovery_configuration_arn: builtins.str,
    ) -> None:
        '''A reference to a OrganizationDiscoveryConfiguration resource.

        :param organization_discovery_configuration_arn: The Arn of the OrganizationDiscoveryConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            organization_discovery_configuration_reference = interfaces_apiportal.OrganizationDiscoveryConfigurationReference(
                organization_discovery_configuration_arn="organizationDiscoveryConfigurationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7e1551fa22610e20b2c64caa8cd07d7507cd033288892c89bd1a9e2876a366b2)
            check_type(argname="argument organization_discovery_configuration_arn", value=organization_discovery_configuration_arn, expected_type=type_hints["organization_discovery_configuration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "organization_discovery_configuration_arn": organization_discovery_configuration_arn,
        }

    @builtins.property
    def organization_discovery_configuration_arn(self) -> builtins.str:
        '''The Arn of the OrganizationDiscoveryConfiguration resource.'''
        result = self._values.get("organization_discovery_configuration_arn")
        assert result is not None, "Required property 'organization_discovery_configuration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OrganizationDiscoveryConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.PortalPublicationReference",
    jsii_struct_bases=[],
    name_mapping={"portal_arn": "portalArn"},
)
class PortalPublicationReference:
    def __init__(self, *, portal_arn: builtins.str) -> None:
        '''A reference to a PortalPublication resource.

        :param portal_arn: The PortalArn of the PortalPublication resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            portal_publication_reference = interfaces_apiportal.PortalPublicationReference(
                portal_arn="portalArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1eb67526bc4c2107aa1cee7cbc0353fccd7cb51f299f0862b4852fb856f7a55b)
            check_type(argname="argument portal_arn", value=portal_arn, expected_type=type_hints["portal_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "portal_arn": portal_arn,
        }

    @builtins.property
    def portal_arn(self) -> builtins.str:
        '''The PortalArn of the PortalPublication resource.'''
        result = self._values.get("portal_arn")
        assert result is not None, "Required property 'portal_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PortalPublicationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.PortalReference",
    jsii_struct_bases=[],
    name_mapping={"portal_arn": "portalArn"},
)
class PortalReference:
    def __init__(self, *, portal_arn: builtins.str) -> None:
        '''A reference to a Portal resource.

        :param portal_arn: The PortalArn of the Portal resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            portal_reference = interfaces_apiportal.PortalReference(
                portal_arn="portalArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4a925a66091cb0a4a639863934516eae530b07c23ea87f409f93093af05bd162)
            check_type(argname="argument portal_arn", value=portal_arn, expected_type=type_hints["portal_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "portal_arn": portal_arn,
        }

    @builtins.property
    def portal_arn(self) -> builtins.str:
        '''The PortalArn of the Portal resource.'''
        result = self._values.get("portal_arn")
        assert result is not None, "Required property 'portal_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PortalReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductApiPageReference",
    jsii_struct_bases=[],
    name_mapping={"product_api_page_arn": "productApiPageArn"},
)
class ProductApiPageReference:
    def __init__(self, *, product_api_page_arn: builtins.str) -> None:
        '''A reference to a ProductApiPage resource.

        :param product_api_page_arn: The ProductApiPageArn of the ProductApiPage resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_api_page_reference = interfaces_apiportal.ProductApiPageReference(
                product_api_page_arn="productApiPageArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aaf4f63a57fa7c0a1bacd1aeccfa38943c4631e2056d07bd14b8173a61e244f2)
            check_type(argname="argument product_api_page_arn", value=product_api_page_arn, expected_type=type_hints["product_api_page_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_api_page_arn": product_api_page_arn,
        }

    @builtins.property
    def product_api_page_arn(self) -> builtins.str:
        '''The ProductApiPageArn of the ProductApiPage resource.'''
        result = self._values.get("product_api_page_arn")
        assert result is not None, "Required property 'product_api_page_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductApiPageReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductDisplayOrderReference",
    jsii_struct_bases=[],
    name_mapping={"product_id": "productId"},
)
class ProductDisplayOrderReference:
    def __init__(self, *, product_id: builtins.str) -> None:
        '''A reference to a ProductDisplayOrder resource.

        :param product_id: The ProductId of the ProductDisplayOrder resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_display_order_reference = interfaces_apiportal.ProductDisplayOrderReference(
                product_id="productId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f67b03422bba1c729ade809678f1df6df3114e7bfbfcd7779e0cc2796b293e7e)
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_id": product_id,
        }

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The ProductId of the ProductDisplayOrder resource.'''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductDisplayOrderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductManagedApiAssociationReference",
    jsii_struct_bases=[],
    name_mapping={"product_id": "productId"},
)
class ProductManagedApiAssociationReference:
    def __init__(self, *, product_id: builtins.str) -> None:
        '''A reference to a ProductManagedApiAssociation resource.

        :param product_id: The ProductId of the ProductManagedApiAssociation resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_managed_api_association_reference = interfaces_apiportal.ProductManagedApiAssociationReference(
                product_id="productId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__53abce822eb1def0aa691639ef9b4169191132f596cdd7e8b8dea65308a4d0c0)
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_id": product_id,
        }

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The ProductId of the ProductManagedApiAssociation resource.'''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductManagedApiAssociationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductPageReference",
    jsii_struct_bases=[],
    name_mapping={"product_page_arn": "productPageArn"},
)
class ProductPageReference:
    def __init__(self, *, product_page_arn: builtins.str) -> None:
        '''A reference to a ProductPage resource.

        :param product_page_arn: The ProductPageArn of the ProductPage resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_page_reference = interfaces_apiportal.ProductPageReference(
                product_page_arn="productPageArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__25c1446775655d671285e914aa7079f83af7fa4f668e8068f2852e5fa9d820cf)
            check_type(argname="argument product_page_arn", value=product_page_arn, expected_type=type_hints["product_page_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_page_arn": product_page_arn,
        }

    @builtins.property
    def product_page_arn(self) -> builtins.str:
        '''The ProductPageArn of the ProductPage resource.'''
        result = self._values.get("product_page_arn")
        assert result is not None, "Required property 'product_page_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductPageReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductReference",
    jsii_struct_bases=[],
    name_mapping={"product_arn": "productArn"},
)
class ProductReference:
    def __init__(self, *, product_arn: builtins.str) -> None:
        '''A reference to a Product resource.

        :param product_arn: The ProductArn of the Product resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_reference = interfaces_apiportal.ProductReference(
                product_arn="productArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__540dc8c54e0edb217a67992ed152694e356256b9feb118aea3d884a9a89c0c52)
            check_type(argname="argument product_arn", value=product_arn, expected_type=type_hints["product_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_arn": product_arn,
        }

    @builtins.property
    def product_arn(self) -> builtins.str:
        '''The ProductArn of the Product resource.'''
        result = self._values.get("product_arn")
        assert result is not None, "Required property 'product_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_apiportal.ProductSharingPolicyReference",
    jsii_struct_bases=[],
    name_mapping={"product_id": "productId"},
)
class ProductSharingPolicyReference:
    def __init__(self, *, product_id: builtins.str) -> None:
        '''A reference to a ProductSharingPolicy resource.

        :param product_id: The ProductId of the ProductSharingPolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_apiportal as interfaces_apiportal
            
            product_sharing_policy_reference = interfaces_apiportal.ProductSharingPolicyReference(
                product_id="productId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__318a9ce84a2136303712705823b2ce108271e0f634ed07f1232d60106dffe771)
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_id": product_id,
        }

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The ProductId of the ProductSharingPolicy resource.'''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProductSharingPolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "DiscoveryConfigurationReference",
    "DiscoveryEnablementReference",
    "IDiscoveryConfigurationRef",
    "IDiscoveryEnablementRef",
    "IManagedApiRef",
    "IOrganizationDiscoveryConfigurationRef",
    "IPortalPublicationRef",
    "IPortalRef",
    "IProductApiPageRef",
    "IProductDisplayOrderRef",
    "IProductManagedApiAssociationRef",
    "IProductPageRef",
    "IProductRef",
    "IProductSharingPolicyRef",
    "ManagedApiReference",
    "OrganizationDiscoveryConfigurationReference",
    "PortalPublicationReference",
    "PortalReference",
    "ProductApiPageReference",
    "ProductDisplayOrderReference",
    "ProductManagedApiAssociationReference",
    "ProductPageReference",
    "ProductReference",
    "ProductSharingPolicyReference",
]

publication.publish()

def _typecheckingstub__69376e2370211da53c2fc9f50902f148d87125d1e903c10f0814e5d9fef6eea2(
    *,
    discovery_configuration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__55ff3081f9508b05eeffa25d603549fcd1241e0336deb53a3956e0facf708952(
    *,
    discovery_enablement_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__59224ded10798e4fb01b37918a66b28d9708c4577c2cbd51b45d8406b40d4178(
    *,
    managed_api_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7e1551fa22610e20b2c64caa8cd07d7507cd033288892c89bd1a9e2876a366b2(
    *,
    organization_discovery_configuration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1eb67526bc4c2107aa1cee7cbc0353fccd7cb51f299f0862b4852fb856f7a55b(
    *,
    portal_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4a925a66091cb0a4a639863934516eae530b07c23ea87f409f93093af05bd162(
    *,
    portal_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aaf4f63a57fa7c0a1bacd1aeccfa38943c4631e2056d07bd14b8173a61e244f2(
    *,
    product_api_page_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f67b03422bba1c729ade809678f1df6df3114e7bfbfcd7779e0cc2796b293e7e(
    *,
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__53abce822eb1def0aa691639ef9b4169191132f596cdd7e8b8dea65308a4d0c0(
    *,
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__25c1446775655d671285e914aa7079f83af7fa4f668e8068f2852e5fa9d820cf(
    *,
    product_page_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__540dc8c54e0edb217a67992ed152694e356256b9feb118aea3d884a9a89c0c52(
    *,
    product_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__318a9ce84a2136303712705823b2ce108271e0f634ed07f1232d60106dffe771(
    *,
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IDiscoveryConfigurationRef, IDiscoveryEnablementRef, IManagedApiRef, IOrganizationDiscoveryConfigurationRef, IPortalPublicationRef, IPortalRef, IProductApiPageRef, IProductDisplayOrderRef, IProductManagedApiAssociationRef, IProductPageRef, IProductRef, IProductSharingPolicyRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
