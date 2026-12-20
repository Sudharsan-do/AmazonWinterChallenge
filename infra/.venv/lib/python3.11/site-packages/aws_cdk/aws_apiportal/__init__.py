r'''
# AWS::APIPortal Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_apiportal as apiportal
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for APIPortal construct libraries](https://constructs.dev/search?q=apiportal)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::APIPortal resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_APIPortal.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::APIPortal](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_APIPortal.html).

(Read the [CDK Contributing Guide](https://github.com/aws/aws-cdk/blob/main/CONTRIBUTING.md) and submit an RFC if you are interested in contributing to this construct library.)

<!--END CFNONLY DISCLAIMER-->
'''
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


from .._jsii import *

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

    import aws_cdk as _aws_cdk_0cae9daa
    import aws_cdk.interfaces.aws_apiportal as _aws_apiportal_7ab8fb93
    import constructs as _constructs_77d1e7e8
else:

    _aws_apiportal_7ab8fb93 = _LazyImport("aws_cdk.interfaces.aws_apiportal")
    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IDiscoveryConfigurationRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnDiscoveryConfiguration(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnDiscoveryConfiguration",
):
    '''Resource Type definition for AWS::APIPortal::DiscoveryConfiguration.

    Represents an API discovery configuration that controls how APIs are discovered in the account

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html
    :cloudformationResource: AWS::APIPortal::DiscoveryConfiguration
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_discovery_configuration = apiportal.CfnDiscoveryConfiguration(self, "MyCfnDiscoveryConfiguration",
            discovery_sources=["discoverySources"],
        
            # the properties below are optional
            discovery_features=["discoveryFeatures"],
            excluded_resources=["excludedResources"],
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        discovery_sources: typing.Sequence[builtins.str],
        discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
        excluded_resources: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::DiscoveryConfiguration``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param discovery_sources: The AWS services whose resources are scanned to discover APIs.
        :param discovery_features: Optional discovery capabilities to enable.
        :param excluded_resources: ARNs of resources to exclude from discovery.
        :param tags: The tags associated with the discovery configuration.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c06221c72483309841b00d7883acbf4c825f02efd74ef084f5b9efd0ac811ce5)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnDiscoveryConfigurationProps(
            discovery_sources=discovery_sources,
            discovery_features=discovery_features,
            excluded_resources=excluded_resources,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForDiscoveryConfiguration")
    @builtins.classmethod
    def arn_for_discovery_configuration(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IDiscoveryConfigurationRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c5a2ff20971d2c2690a2f44691b76759832f658f9f9d24742b86221f181d11df)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForDiscoveryConfiguration", [resource]))

    @jsii.member(jsii_name="isCfnDiscoveryConfiguration")
    @builtins.classmethod
    def is_cfn_discovery_configuration(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnDiscoveryConfiguration.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c43eaad1f93b276d0cbecc17ad303c23a3b7e1a86edecd996c2fa3d87af6721d)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnDiscoveryConfiguration", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__757ab7564f3df96d442772a04980c49ea32cf84c68ecf18091985e2e32798231)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a61003a8071026baa808e48f32c22506b6dfd99cca3c6642958a17a5f15da65e)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The ARN of the discovery configuration.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The timestamp when the discovery configuration was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrDiscoveryConfigurationStatus")
    def attr_discovery_configuration_status(self) -> builtins.str:
        '''The status of the discovery configuration.

        :cloudformationAttribute: DiscoveryConfigurationStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDiscoveryConfigurationStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the discovery configuration was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="discoveryConfigurationRef")
    def discovery_configuration_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.DiscoveryConfigurationReference":
        '''A reference to a DiscoveryConfiguration resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.DiscoveryConfigurationReference", jsii.get(self, "discoveryConfigurationRef"))

    @builtins.property
    @jsii.member(jsii_name="discoverySources")
    def discovery_sources(self) -> typing.List[builtins.str]:
        '''The AWS services whose resources are scanned to discover APIs.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "discoverySources"))

    @discovery_sources.setter
    def discovery_sources(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6cddfe668e02f16a4b0351c528802691189ea697ee58b9a28c8e49ad01682f34)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "discoverySources", value)

    @builtins.property
    @jsii.member(jsii_name="discoveryFeatures")
    def discovery_features(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Optional discovery capabilities to enable.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "discoveryFeatures"))

    @discovery_features.setter
    def discovery_features(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__98de76db6d36ebc870f98c6ce01404dac295a3f9d53d7d8e1f0e546686c6f2b5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "discoveryFeatures", value)

    @builtins.property
    @jsii.member(jsii_name="excludedResources")
    def excluded_resources(self) -> typing.Optional[typing.List[builtins.str]]:
        '''ARNs of resources to exclude from discovery.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "excludedResources"))

    @excluded_resources.setter
    def excluded_resources(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c6056a6b71370cc59839055a03876d92015b466b0c3e158c9f6d52d734386cd7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "excludedResources", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the discovery configuration.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3b7abeac4b725e915aae2f22546df3a1df1711225c2bb233775653c4a5c0c5db)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnDiscoveryConfigurationProps",
    jsii_struct_bases=[],
    name_mapping={
        "discovery_sources": "discoverySources",
        "discovery_features": "discoveryFeatures",
        "excluded_resources": "excludedResources",
        "tags": "tags",
    },
)
class CfnDiscoveryConfigurationProps:
    def __init__(
        self,
        *,
        discovery_sources: typing.Sequence[builtins.str],
        discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
        excluded_resources: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnDiscoveryConfiguration``.

        :param discovery_sources: The AWS services whose resources are scanned to discover APIs.
        :param discovery_features: Optional discovery capabilities to enable.
        :param excluded_resources: ARNs of resources to exclude from discovery.
        :param tags: The tags associated with the discovery configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_discovery_configuration_props = apiportal.CfnDiscoveryConfigurationProps(
                discovery_sources=["discoverySources"],
            
                # the properties below are optional
                discovery_features=["discoveryFeatures"],
                excluded_resources=["excludedResources"],
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2863f6bb485f3f51f75fa42ad746a038d05fc419846e695f7b7cc38917a516b7)
            check_type(argname="argument discovery_sources", value=discovery_sources, expected_type=type_hints["discovery_sources"])
            check_type(argname="argument discovery_features", value=discovery_features, expected_type=type_hints["discovery_features"])
            check_type(argname="argument excluded_resources", value=excluded_resources, expected_type=type_hints["excluded_resources"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "discovery_sources": discovery_sources,
        }
        if discovery_features is not None:
            self._values["discovery_features"] = discovery_features
        if excluded_resources is not None:
            self._values["excluded_resources"] = excluded_resources
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def discovery_sources(self) -> typing.List[builtins.str]:
        '''The AWS services whose resources are scanned to discover APIs.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html#cfn-apiportal-discoveryconfiguration-discoverysources
        '''
        result = self._values.get("discovery_sources")
        assert result is not None, "Required property 'discovery_sources' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def discovery_features(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Optional discovery capabilities to enable.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html#cfn-apiportal-discoveryconfiguration-discoveryfeatures
        '''
        result = self._values.get("discovery_features")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def excluded_resources(self) -> typing.Optional[typing.List[builtins.str]]:
        '''ARNs of resources to exclude from discovery.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html#cfn-apiportal-discoveryconfiguration-excludedresources
        '''
        result = self._values.get("excluded_resources")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the discovery configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryconfiguration.html#cfn-apiportal-discoveryconfiguration-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnDiscoveryConfigurationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IDiscoveryEnablementRef)
class CfnDiscoveryEnablement(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnDiscoveryEnablement",
):
    '''Resource Type definition for AWS::APIPortal::DiscoveryEnablement.

    Starts API discovery for an AWS::APIPortal::DiscoveryConfiguration or AWS::APIPortal::OrganizationDiscoveryConfiguration while it exists, and stops discovery when it is deleted.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryenablement.html
    :cloudformationResource: AWS::APIPortal::DiscoveryEnablement
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_discovery_enablement = apiportal.CfnDiscoveryEnablement(self, "MyCfnDiscoveryEnablement",
            id="id"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id_: builtins.str,
        *,
        id: builtins.str,
    ) -> None:
        '''Create a new ``AWS::APIPortal::DiscoveryEnablement``.

        :param scope: Scope in which this resource is defined.
        :param id_: Construct identifier for this resource (unique in its scope).
        :param id: The ARN of the account discovery configuration or organization discovery configuration to run discovery for.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e181564a8664a8e578d922fcc5dabdbaa26ac9e39c0241b92df816fd5700117e)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id_", value=id_, expected_type=type_hints["id_"])
        props = CfnDiscoveryEnablementProps(id=id)

        jsii.create(self.__class__, self, [scope, id_, props])

    @jsii.member(jsii_name="isCfnDiscoveryEnablement")
    @builtins.classmethod
    def is_cfn_discovery_enablement(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnDiscoveryEnablement.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c44d077d8100cd3120d2d60964871a7b3a8422a6b0b44fbbf62ecb07c0dd5775)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnDiscoveryEnablement", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2c3c9cf88200c8cce31ccc5fabfc4856d360c41900ed15bb839777ff7b2e3546)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f2bbdd8b95024f7653300c2c924f44c278b16d121e81a1546672d8bd17f66fb4)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="discoveryEnablementRef")
    def discovery_enablement_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.DiscoveryEnablementReference":
        '''A reference to a DiscoveryEnablement resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.DiscoveryEnablementReference", jsii.get(self, "discoveryEnablementRef"))

    @builtins.property
    @jsii.member(jsii_name="id")
    def id(self) -> builtins.str:
        '''The ARN of the account discovery configuration or organization discovery configuration to run discovery for.'''
        return typing.cast(builtins.str, jsii.get(self, "id"))

    @id.setter
    def id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1420be77c348e35e02334764fd69fc6ba24ec5a139ee4d9db0e37239b3758727)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "id", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnDiscoveryEnablementProps",
    jsii_struct_bases=[],
    name_mapping={"id": "id"},
)
class CfnDiscoveryEnablementProps:
    def __init__(self, *, id: builtins.str) -> None:
        '''Properties for defining a ``CfnDiscoveryEnablement``.

        :param id: The ARN of the account discovery configuration or organization discovery configuration to run discovery for.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryenablement.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_discovery_enablement_props = apiportal.CfnDiscoveryEnablementProps(
                id="id"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__093e58b70b3ff61da6a5bc06658b4041020ffbcbad12997d98a1667e185ae1cd)
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "id": id,
        }

    @builtins.property
    def id(self) -> builtins.str:
        '''The ARN of the account discovery configuration or organization discovery configuration to run discovery for.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-discoveryenablement.html#cfn-apiportal-discoveryenablement-id
        '''
        result = self._values.get("id")
        assert result is not None, "Required property 'id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnDiscoveryEnablementProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IManagedApiRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnManagedApi(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnManagedApi",
):
    '''Resource Type definition for AWS::APIPortal::ManagedApi.

    Promotes an API discovered in the API inventory into the managed API list.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-managedapi.html
    :cloudformationResource: AWS::APIPortal::ManagedApi
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_managed_api = apiportal.CfnManagedApi(self, "MyCfnManagedApi",
            api_signature=apiportal.CfnManagedApi.ApiSignatureProperty(
                hostname="hostname",
                method="method",
                path="path",
                port=123,
                resource_arn="resourceArn"
            ),
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        api_signature: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnManagedApi.ApiSignatureProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ManagedApi``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param api_signature: Identifies a discovered API by its source resource, method, hostname, port, and path.
        :param tags: The tags associated with the managed API.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e91270b68703d78e67cadc25ed6a45e87664bb65b6dd5ecc7081f361bd81efc0)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnManagedApiProps(api_signature=api_signature, tags=tags)

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForManagedApi")
    @builtins.classmethod
    def arn_for_managed_api(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IManagedApiRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d3fabe356b5fe198b0f96398072232fbdb8c1b5de78411ec9d355db056bb1484)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForManagedApi", [resource]))

    @jsii.member(jsii_name="isCfnManagedApi")
    @builtins.classmethod
    def is_cfn_managed_api(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnManagedApi.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fd49c06962f190851b1014cdcc056d6d8d9be38861a2a7b8ffc1bd8db1f690f5)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnManagedApi", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0aa21462f89f5b51ca960d4d4e5cba57d1342f8ece280c090dafaf73bf83e7d2)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8e782a281955669e635b6c2bd69556c737faa0f9cd02e72839e953d5b87c8338)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The timestamp when the managed API was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrManagedApiArn")
    def attr_managed_api_arn(self) -> builtins.str:
        '''The ARN of the managed API.

        :cloudformationAttribute: ManagedApiArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrManagedApiArn"))

    @builtins.property
    @jsii.member(jsii_name="attrManagedApiId")
    def attr_managed_api_id(self) -> builtins.str:
        '''The managed API identifier.

        :cloudformationAttribute: ManagedApiId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrManagedApiId"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the managed API was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="managedApiRef")
    def managed_api_ref(self) -> "_aws_apiportal_7ab8fb93.ManagedApiReference":
        '''A reference to a ManagedApi resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ManagedApiReference", jsii.get(self, "managedApiRef"))

    @builtins.property
    @jsii.member(jsii_name="apiSignature")
    def api_signature(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnManagedApi.ApiSignatureProperty"]:
        '''Identifies a discovered API by its source resource, method, hostname, port, and path.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnManagedApi.ApiSignatureProperty"], jsii.get(self, "apiSignature"))

    @api_signature.setter
    def api_signature(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnManagedApi.ApiSignatureProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4e5181ce764f2d585aaab77ca7da64fd3ea2b514674eb17c7ac0c354b897e49a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "apiSignature", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the managed API.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__03f77ee38bc18b30bd0ae1236d253b7a8a9c404a4cc8444e74b76617905b802f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnManagedApi.ApiSignatureProperty",
        jsii_struct_bases=[],
        name_mapping={
            "hostname": "hostname",
            "method": "method",
            "path": "path",
            "port": "port",
            "resource_arn": "resourceArn",
        },
    )
    class ApiSignatureProperty:
        def __init__(
            self,
            *,
            hostname: builtins.str,
            method: builtins.str,
            path: builtins.str,
            port: jsii.Number,
            resource_arn: builtins.str,
        ) -> None:
            '''Identifies a discovered API by its source resource, method, hostname, port, and path.

            :param hostname: The front-door hostname of the API.
            :param method: The HTTP method of the API.
            :param path: The route path of the API.
            :param port: The port the API is served on.
            :param resource_arn: ARN of the source-service resource (API Gateway stage, load balancer, or CloudFront distribution).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                api_signature_property = apiportal.CfnManagedApi.ApiSignatureProperty(
                    hostname="hostname",
                    method="method",
                    path="path",
                    port=123,
                    resource_arn="resourceArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f83b3f54bf67b324ec1d8b4943d03734ea5ef5fdd25478ad6cba9390b7b6c6e4)
                check_type(argname="argument hostname", value=hostname, expected_type=type_hints["hostname"])
                check_type(argname="argument method", value=method, expected_type=type_hints["method"])
                check_type(argname="argument path", value=path, expected_type=type_hints["path"])
                check_type(argname="argument port", value=port, expected_type=type_hints["port"])
                check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "hostname": hostname,
                "method": method,
                "path": path,
                "port": port,
                "resource_arn": resource_arn,
            }

        @builtins.property
        def hostname(self) -> builtins.str:
            '''The front-door hostname of the API.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html#cfn-apiportal-managedapi-apisignature-hostname
            '''
            result = self._values.get("hostname")
            assert result is not None, "Required property 'hostname' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def method(self) -> builtins.str:
            '''The HTTP method of the API.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html#cfn-apiportal-managedapi-apisignature-method
            '''
            result = self._values.get("method")
            assert result is not None, "Required property 'method' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def path(self) -> builtins.str:
            '''The route path of the API.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html#cfn-apiportal-managedapi-apisignature-path
            '''
            result = self._values.get("path")
            assert result is not None, "Required property 'path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def port(self) -> jsii.Number:
            '''The port the API is served on.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html#cfn-apiportal-managedapi-apisignature-port
            '''
            result = self._values.get("port")
            assert result is not None, "Required property 'port' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def resource_arn(self) -> builtins.str:
            '''ARN of the source-service resource (API Gateway stage, load balancer, or CloudFront distribution).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-managedapi-apisignature.html#cfn-apiportal-managedapi-apisignature-resourcearn
            '''
            result = self._values.get("resource_arn")
            assert result is not None, "Required property 'resource_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiSignatureProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnManagedApiProps",
    jsii_struct_bases=[],
    name_mapping={"api_signature": "apiSignature", "tags": "tags"},
)
class CfnManagedApiProps:
    def __init__(
        self,
        *,
        api_signature: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnManagedApi.ApiSignatureProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnManagedApi``.

        :param api_signature: Identifies a discovered API by its source resource, method, hostname, port, and path.
        :param tags: The tags associated with the managed API.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-managedapi.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_managed_api_props = apiportal.CfnManagedApiProps(
                api_signature=apiportal.CfnManagedApi.ApiSignatureProperty(
                    hostname="hostname",
                    method="method",
                    path="path",
                    port=123,
                    resource_arn="resourceArn"
                ),
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__90f2b3e0140c91ec07fb6a9b7cfb67e3789dbb86f459fed792326d6d13169ca7)
            check_type(argname="argument api_signature", value=api_signature, expected_type=type_hints["api_signature"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "api_signature": api_signature,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def api_signature(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnManagedApi.ApiSignatureProperty"]:
        '''Identifies a discovered API by its source resource, method, hostname, port, and path.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-managedapi.html#cfn-apiportal-managedapi-apisignature
        '''
        result = self._values.get("api_signature")
        assert result is not None, "Required property 'api_signature' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnManagedApi.ApiSignatureProperty"], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the managed API.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-managedapi.html#cfn-apiportal-managedapi-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnManagedApiProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IOrganizationDiscoveryConfigurationRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnOrganizationDiscoveryConfiguration(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnOrganizationDiscoveryConfiguration",
):
    '''Resource Type definition for AWS::APIPortal::OrganizationDiscoveryConfiguration.

    Organization-wide singleton that configures API discovery across an organization.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html
    :cloudformationResource: AWS::APIPortal::OrganizationDiscoveryConfiguration
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_organization_discovery_configuration = apiportal.CfnOrganizationDiscoveryConfiguration(self, "MyCfnOrganizationDiscoveryConfiguration",
            discovery_sources=["discoverySources"],
        
            # the properties below are optional
            discovery_features=["discoveryFeatures"],
            discovery_filters=apiportal.CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty(
                exclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty(
                    account_ids=["accountIds"],
                    organizational_unit_ids=["organizationalUnitIds"],
                    resource_arns=["resourceArns"]
                ),
                inclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty(
                    account_ids=["accountIds"],
                    organizational_unit_ids=["organizationalUnitIds"]
                )
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        discovery_sources: typing.Sequence[builtins.str],
        discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
        discovery_filters: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::OrganizationDiscoveryConfiguration``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param discovery_sources: The AWS services whose resources are scanned to discover APIs.
        :param discovery_features: Optional discovery capabilities to enable.
        :param discovery_filters: Scopes organization-wide discovery. Exactly one of ExclusionFilters or InclusionFilters is set.
        :param tags: The tags associated with the organization discovery configuration.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7c3adb8ac6da22dd89ef2aafee685f51b49896a2dbec2a8a23183004039e2b80)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnOrganizationDiscoveryConfigurationProps(
            discovery_sources=discovery_sources,
            discovery_features=discovery_features,
            discovery_filters=discovery_filters,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForOrganizationDiscoveryConfiguration")
    @builtins.classmethod
    def arn_for_organization_discovery_configuration(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IOrganizationDiscoveryConfigurationRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a5fc03c5c5bfba7637ba1f6359a71c5239cc9922e0866ca8d2e409b0364ed30c)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForOrganizationDiscoveryConfiguration", [resource]))

    @jsii.member(jsii_name="isCfnOrganizationDiscoveryConfiguration")
    @builtins.classmethod
    def is_cfn_organization_discovery_configuration(
        cls,
        x: typing.Any,
    ) -> builtins.bool:
        '''Checks whether the given object is a CfnOrganizationDiscoveryConfiguration.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__981b638c9b22ba617536f1bff367408504b88e0e06fc69e508abaa4b6fa96d78)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnOrganizationDiscoveryConfiguration", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e9114c86b54706449e2f75fde7e107bd203a8984e9f0eacb0803726838129ed5)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d412cf3dc76e7f811ceb1d31e64d9f10ae491021ea6d7bac07ccf62aab8069ff)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The ARN of the organization discovery configuration.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The timestamp when the organization discovery configuration was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrDiscoveryConfigurationStatus")
    def attr_discovery_configuration_status(self) -> builtins.str:
        '''The status of the organization discovery configuration.

        :cloudformationAttribute: DiscoveryConfigurationStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDiscoveryConfigurationStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the organization discovery configuration was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="organizationDiscoveryConfigurationRef")
    def organization_discovery_configuration_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.OrganizationDiscoveryConfigurationReference":
        '''A reference to a OrganizationDiscoveryConfiguration resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.OrganizationDiscoveryConfigurationReference", jsii.get(self, "organizationDiscoveryConfigurationRef"))

    @builtins.property
    @jsii.member(jsii_name="discoverySources")
    def discovery_sources(self) -> typing.List[builtins.str]:
        '''The AWS services whose resources are scanned to discover APIs.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "discoverySources"))

    @discovery_sources.setter
    def discovery_sources(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__89422e671d94b7f4284134cf86ad5f62378f060579d39849441773a61dd08f1a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "discoverySources", value)

    @builtins.property
    @jsii.member(jsii_name="discoveryFeatures")
    def discovery_features(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Optional discovery capabilities to enable.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "discoveryFeatures"))

    @discovery_features.setter
    def discovery_features(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__adc4ba8ba1110d3c7da9c325b83c9b77fb2b6ed25bb305f2bb644c15fa9dab3f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "discoveryFeatures", value)

    @builtins.property
    @jsii.member(jsii_name="discoveryFilters")
    def discovery_filters(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty"]]:
        '''Scopes organization-wide discovery.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty"]], jsii.get(self, "discoveryFilters"))

    @discovery_filters.setter
    def discovery_filters(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__795dee5c099075521ab76d1e8842d2676d5c0c9c4ec6232a4358d91f2d3bf62a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "discoveryFilters", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the organization discovery configuration.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__54d1766250b35a88dcc0ef143c55059763332f2aedfe6788049cb15632cf8f7d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty",
        jsii_struct_bases=[],
        name_mapping={
            "exclusion_filters": "exclusionFilters",
            "inclusion_filters": "inclusionFilters",
        },
    )
    class DiscoveryFiltersProperty:
        def __init__(
            self,
            *,
            exclusion_filters: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            inclusion_filters: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Scopes organization-wide discovery.

            Exactly one of ExclusionFilters or InclusionFilters is set.

            :param exclusion_filters: Resources matching any of these filters are excluded from discovery.
            :param inclusion_filters: Only resources matching any of these filters are included in discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-discoveryfilters.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                discovery_filters_property = apiportal.CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty(
                    exclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty(
                        account_ids=["accountIds"],
                        organizational_unit_ids=["organizationalUnitIds"],
                        resource_arns=["resourceArns"]
                    ),
                    inclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty(
                        account_ids=["accountIds"],
                        organizational_unit_ids=["organizationalUnitIds"]
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e998f24c7c72fee3cd7ea2954502a934a8561bec18a8ef8530bd371bc02dab7e)
                check_type(argname="argument exclusion_filters", value=exclusion_filters, expected_type=type_hints["exclusion_filters"])
                check_type(argname="argument inclusion_filters", value=inclusion_filters, expected_type=type_hints["inclusion_filters"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if exclusion_filters is not None:
                self._values["exclusion_filters"] = exclusion_filters
            if inclusion_filters is not None:
                self._values["inclusion_filters"] = inclusion_filters

        @builtins.property
        def exclusion_filters(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty"]]:
            '''Resources matching any of these filters are excluded from discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-discoveryfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-discoveryfilters-exclusionfilters
            '''
            result = self._values.get("exclusion_filters")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty"]], result)

        @builtins.property
        def inclusion_filters(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty"]]:
            '''Only resources matching any of these filters are included in discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-discoveryfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-discoveryfilters-inclusionfilters
            '''
            result = self._values.get("inclusion_filters")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DiscoveryFiltersProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty",
        jsii_struct_bases=[],
        name_mapping={
            "account_ids": "accountIds",
            "organizational_unit_ids": "organizationalUnitIds",
            "resource_arns": "resourceArns",
        },
    )
    class ExclusionFiltersProperty:
        def __init__(
            self,
            *,
            account_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
            organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
            resource_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''Resources matching any of these filters are excluded from discovery.

            :param account_ids: AWS account IDs to exclude from discovery.
            :param organizational_unit_ids: Organizational unit IDs to exclude from discovery.
            :param resource_arns: Resource ARNs to exclude from discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-exclusionfilters.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                exclusion_filters_property = apiportal.CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty(
                    account_ids=["accountIds"],
                    organizational_unit_ids=["organizationalUnitIds"],
                    resource_arns=["resourceArns"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__accd96c80610e1baa47206cae917404271a63110d8d5e05fb93b45034969b2d2)
                check_type(argname="argument account_ids", value=account_ids, expected_type=type_hints["account_ids"])
                check_type(argname="argument organizational_unit_ids", value=organizational_unit_ids, expected_type=type_hints["organizational_unit_ids"])
                check_type(argname="argument resource_arns", value=resource_arns, expected_type=type_hints["resource_arns"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if account_ids is not None:
                self._values["account_ids"] = account_ids
            if organizational_unit_ids is not None:
                self._values["organizational_unit_ids"] = organizational_unit_ids
            if resource_arns is not None:
                self._values["resource_arns"] = resource_arns

        @builtins.property
        def account_ids(self) -> typing.Optional[typing.List[builtins.str]]:
            '''AWS account IDs to exclude from discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-exclusionfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-exclusionfilters-accountids
            '''
            result = self._values.get("account_ids")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def organizational_unit_ids(self) -> typing.Optional[typing.List[builtins.str]]:
            '''Organizational unit IDs to exclude from discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-exclusionfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-exclusionfilters-organizationalunitids
            '''
            result = self._values.get("organizational_unit_ids")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def resource_arns(self) -> typing.Optional[typing.List[builtins.str]]:
            '''Resource ARNs to exclude from discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-exclusionfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-exclusionfilters-resourcearns
            '''
            result = self._values.get("resource_arns")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ExclusionFiltersProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty",
        jsii_struct_bases=[],
        name_mapping={
            "account_ids": "accountIds",
            "organizational_unit_ids": "organizationalUnitIds",
        },
    )
    class InclusionFiltersProperty:
        def __init__(
            self,
            *,
            account_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
            organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''Only resources matching any of these filters are included in discovery.

            :param account_ids: AWS account IDs to include in discovery.
            :param organizational_unit_ids: Organizational unit IDs to include in discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-inclusionfilters.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                inclusion_filters_property = apiportal.CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty(
                    account_ids=["accountIds"],
                    organizational_unit_ids=["organizationalUnitIds"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bec01a369b33cb899c28a724ea6b28a60fa3f51f0437d791a3a41c83205df36b)
                check_type(argname="argument account_ids", value=account_ids, expected_type=type_hints["account_ids"])
                check_type(argname="argument organizational_unit_ids", value=organizational_unit_ids, expected_type=type_hints["organizational_unit_ids"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if account_ids is not None:
                self._values["account_ids"] = account_ids
            if organizational_unit_ids is not None:
                self._values["organizational_unit_ids"] = organizational_unit_ids

        @builtins.property
        def account_ids(self) -> typing.Optional[typing.List[builtins.str]]:
            '''AWS account IDs to include in discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-inclusionfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-inclusionfilters-accountids
            '''
            result = self._values.get("account_ids")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def organizational_unit_ids(self) -> typing.Optional[typing.List[builtins.str]]:
            '''Organizational unit IDs to include in discovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-organizationdiscoveryconfiguration-inclusionfilters.html#cfn-apiportal-organizationdiscoveryconfiguration-inclusionfilters-organizationalunitids
            '''
            result = self._values.get("organizational_unit_ids")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InclusionFiltersProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnOrganizationDiscoveryConfigurationProps",
    jsii_struct_bases=[],
    name_mapping={
        "discovery_sources": "discoverySources",
        "discovery_features": "discoveryFeatures",
        "discovery_filters": "discoveryFilters",
        "tags": "tags",
    },
)
class CfnOrganizationDiscoveryConfigurationProps:
    def __init__(
        self,
        *,
        discovery_sources: typing.Sequence[builtins.str],
        discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
        discovery_filters: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnOrganizationDiscoveryConfiguration``.

        :param discovery_sources: The AWS services whose resources are scanned to discover APIs.
        :param discovery_features: Optional discovery capabilities to enable.
        :param discovery_filters: Scopes organization-wide discovery. Exactly one of ExclusionFilters or InclusionFilters is set.
        :param tags: The tags associated with the organization discovery configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_organization_discovery_configuration_props = apiportal.CfnOrganizationDiscoveryConfigurationProps(
                discovery_sources=["discoverySources"],
            
                # the properties below are optional
                discovery_features=["discoveryFeatures"],
                discovery_filters=apiportal.CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty(
                    exclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty(
                        account_ids=["accountIds"],
                        organizational_unit_ids=["organizationalUnitIds"],
                        resource_arns=["resourceArns"]
                    ),
                    inclusion_filters=apiportal.CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty(
                        account_ids=["accountIds"],
                        organizational_unit_ids=["organizationalUnitIds"]
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3992ed7cec8635fba376fa2ab85ad20a8bacaea6a8943073a48813ec385d8d0e)
            check_type(argname="argument discovery_sources", value=discovery_sources, expected_type=type_hints["discovery_sources"])
            check_type(argname="argument discovery_features", value=discovery_features, expected_type=type_hints["discovery_features"])
            check_type(argname="argument discovery_filters", value=discovery_filters, expected_type=type_hints["discovery_filters"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "discovery_sources": discovery_sources,
        }
        if discovery_features is not None:
            self._values["discovery_features"] = discovery_features
        if discovery_filters is not None:
            self._values["discovery_filters"] = discovery_filters
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def discovery_sources(self) -> typing.List[builtins.str]:
        '''The AWS services whose resources are scanned to discover APIs.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html#cfn-apiportal-organizationdiscoveryconfiguration-discoverysources
        '''
        result = self._values.get("discovery_sources")
        assert result is not None, "Required property 'discovery_sources' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def discovery_features(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Optional discovery capabilities to enable.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html#cfn-apiportal-organizationdiscoveryconfiguration-discoveryfeatures
        '''
        result = self._values.get("discovery_features")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def discovery_filters(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty"]]:
        '''Scopes organization-wide discovery.

        Exactly one of ExclusionFilters or InclusionFilters is set.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html#cfn-apiportal-organizationdiscoveryconfiguration-discoveryfilters
        '''
        result = self._values.get("discovery_filters")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the organization discovery configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-organizationdiscoveryconfiguration.html#cfn-apiportal-organizationdiscoveryconfiguration-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnOrganizationDiscoveryConfigurationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IPortalRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnPortal(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal",
):
    '''Resource Type definition for AWS::APIPortal::Portal.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html
    :cloudformationResource: AWS::APIPortal::Portal
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        # none: Any
        
        cfn_portal = apiportal.CfnPortal(self, "MyCfnPortal",
            authorization=apiportal.CfnPortal.AuthorizationProperty(
                authorization_config=apiportal.CfnPortal.AuthorizationConfigProperty(
                    cognito_config=apiportal.CfnPortal.CognitoConfigProperty(
                        app_client_id="appClientId",
                        user_pool_arn="userPoolArn",
                        user_pool_domain="userPoolDomain"
                    ),
                    none=none
                ),
                fine_grained_access_control="fineGrainedAccessControl"
            ),
            endpoint_configuration=apiportal.CfnPortal.EndpointConfigurationProperty(
                acm_managed=apiportal.CfnPortal.ACMManagedProperty(
                    certificate_arn="certificateArn",
                    domain_name="domainName"
                ),
                certificate_arn="certificateArn",
                domain_name="domainName",
                none=none,
                portal_default_domain_name="portalDefaultDomainName",
                portal_domain_hosted_zone_id="portalDomainHostedZoneId"
            ),
            portal_content=apiportal.CfnPortal.PortalContentProperty(
                display_name="displayName",
                theme=apiportal.CfnPortal.PortalThemeProperty(
                    custom_colors=apiportal.CfnPortal.CustomColorsProperty(
                        accent_color="accentColor",
                        background_color="backgroundColor",
                        error_validation_color="errorValidationColor",
                        header_color="headerColor",
                        navigation_color="navigationColor",
                        text_color="textColor"
                    ),
        
                    # the properties below are optional
                    logo_uploaded_at="logoUploadedAt"
                ),
        
                # the properties below are optional
                description="description"
            ),
        
            # the properties below are optional
            included_product_arns=["includedProductArns"],
            logo_uri="logoUri",
            rum_app_monitor_name="rumAppMonitorName",
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        authorization: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.AuthorizationProperty", typing.Dict[builtins.str, typing.Any]]],
        endpoint_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.EndpointConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        portal_content: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.PortalContentProperty", typing.Dict[builtins.str, typing.Any]]],
        included_product_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
        logo_uri: typing.Optional[builtins.str] = None,
        rum_app_monitor_name: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::Portal``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param authorization: Represents an authorization configuration for a portal.
        :param endpoint_configuration: Represents an endpoint configuration for a portal.
        :param portal_content: Contains the content that is visible to portal consumers including the themes, display names, and description.
        :param included_product_arns: The ARNs of the products included in the portal.
        :param logo_uri: The logo URI.
        :param rum_app_monitor_name: The name of the Amazon CloudWatch RUM app monitor.
        :param tags: The tags associated with a portal.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2f7e2320949b6d2c9b7f5aec54b423f04c60dd57f335b56b4725d6699c0765de)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnPortalProps(
            authorization=authorization,
            endpoint_configuration=endpoint_configuration,
            portal_content=portal_content,
            included_product_arns=included_product_arns,
            logo_uri=logo_uri,
            rum_app_monitor_name=rum_app_monitor_name,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForPortal")
    @builtins.classmethod
    def arn_for_portal(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IPortalRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c2baf0446e81d9a5a72a241d3384cc6ce4a7e0e1bddbd9bc3bc735bcb802d77f)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForPortal", [resource]))

    @jsii.member(jsii_name="isCfnPortal")
    @builtins.classmethod
    def is_cfn_portal(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnPortal.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a83b5864a72b5f7e40d58c2b9a80b207c57ab5eadc0c103d75264d7097c2ee57)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnPortal", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3f756840835d166ad2b6cae28773afee6554b67bdd4d0cd9bd734049a5b25303)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f1c7f8a99b6e7ac9f4c52c2de5b2964a0d02bf569967b34aee1faf2765698437)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrEndpointConfigurationCertificateArn")
    def attr_endpoint_configuration_certificate_arn(self) -> builtins.str:
        '''The ARN of the ACM certificate.

        :cloudformationAttribute: EndpointConfiguration.CertificateArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEndpointConfigurationCertificateArn"))

    @builtins.property
    @jsii.member(jsii_name="attrEndpointConfigurationDomainName")
    def attr_endpoint_configuration_domain_name(self) -> builtins.str:
        '''The domain name.

        :cloudformationAttribute: EndpointConfiguration.DomainName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEndpointConfigurationDomainName"))

    @builtins.property
    @jsii.member(jsii_name="attrEndpointConfigurationPortalDefaultDomainName")
    def attr_endpoint_configuration_portal_default_domain_name(self) -> builtins.str:
        '''The portal default domain name.

        Generated and managed by API Portal.

        :cloudformationAttribute: EndpointConfiguration.PortalDefaultDomainName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEndpointConfigurationPortalDefaultDomainName"))

    @builtins.property
    @jsii.member(jsii_name="attrEndpointConfigurationPortalDomainHostedZoneId")
    def attr_endpoint_configuration_portal_domain_hosted_zone_id(self) -> builtins.str:
        '''The portal domain hosted zone identifier.

        :cloudformationAttribute: EndpointConfiguration.PortalDomainHostedZoneId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEndpointConfigurationPortalDomainHostedZoneId"))

    @builtins.property
    @jsii.member(jsii_name="attrPortalArn")
    def attr_portal_arn(self) -> builtins.str:
        '''The ARN of the portal.

        :cloudformationAttribute: PortalArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPortalArn"))

    @builtins.property
    @jsii.member(jsii_name="attrPortalContentThemeLogoUploadedAt")
    def attr_portal_content_theme_logo_uploaded_at(self) -> builtins.str:
        '''The timestamp when the logo was last uploaded.

        :cloudformationAttribute: PortalContent.Theme.LogoUploadedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPortalContentThemeLogoUploadedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrPortalId")
    def attr_portal_id(self) -> builtins.str:
        '''The portal identifier.

        :cloudformationAttribute: PortalId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPortalId"))

    @builtins.property
    @jsii.member(jsii_name="attrPublishDescription")
    def attr_publish_description(self) -> builtins.str:
        '''A user-written description of the changes made in the last published version of the portal.

        :cloudformationAttribute: PublishDescription
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPublishDescription"))

    @builtins.property
    @jsii.member(jsii_name="attrPublishedAt")
    def attr_published_at(self) -> builtins.str:
        '''The timestamp when the portal was last published.

        :cloudformationAttribute: PublishedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPublishedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrPublishStatus")
    def attr_publish_status(self) -> builtins.str:
        '''The current publishing status of the portal.

        :cloudformationAttribute: PublishStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPublishStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusException")
    def attr_status_exception(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Failure detail for the portal's publish status.

        :cloudformationAttribute: StatusException
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrStatusException"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusExceptionException")
    def attr_status_exception_exception(self) -> builtins.str:
        '''The reason the portal's last publish or disable failed.

        :cloudformationAttribute: StatusException.Exception
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusExceptionException"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusExceptionMessage")
    def attr_status_exception_message(self) -> builtins.str:
        '''
        :cloudformationAttribute: StatusException.Message
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusExceptionMessage"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the portal configuration was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="portalRef")
    def portal_ref(self) -> "_aws_apiportal_7ab8fb93.PortalReference":
        '''A reference to a Portal resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.PortalReference", jsii.get(self, "portalRef"))

    @builtins.property
    @jsii.member(jsii_name="authorization")
    def authorization(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationProperty"]:
        '''Represents an authorization configuration for a portal.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationProperty"], jsii.get(self, "authorization"))

    @authorization.setter
    def authorization(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6ee75db68b451efb64a3909f2888e59c8ef8be0747b422247100158539852b20)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "authorization", value)

    @builtins.property
    @jsii.member(jsii_name="endpointConfiguration")
    def endpoint_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.EndpointConfigurationProperty"]:
        '''Represents an endpoint configuration for a portal.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.EndpointConfigurationProperty"], jsii.get(self, "endpointConfiguration"))

    @endpoint_configuration.setter
    def endpoint_configuration(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.EndpointConfigurationProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d64c00c344778fb0f7d7df175b7a04f08bf465d9fd9fc31f79eddb3a127e441a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "endpointConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="portalContent")
    def portal_content(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalContentProperty"]:
        '''Contains the content that is visible to portal consumers including the themes, display names, and description.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalContentProperty"], jsii.get(self, "portalContent"))

    @portal_content.setter
    def portal_content(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalContentProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__51a44ea5a1c60851c639d54af82482aa2290c527f9ef7f59fd976c26c63cd5ed)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "portalContent", value)

    @builtins.property
    @jsii.member(jsii_name="includedProductArns")
    def included_product_arns(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The ARNs of the products included in the portal.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "includedProductArns"))

    @included_product_arns.setter
    def included_product_arns(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8d8f7a9f52c8de034d844fb23f280361407594a631df0532732bce0f1e02088f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "includedProductArns", value)

    @builtins.property
    @jsii.member(jsii_name="logoUri")
    def logo_uri(self) -> typing.Optional[builtins.str]:
        '''The logo URI.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "logoUri"))

    @logo_uri.setter
    def logo_uri(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__00532c9b9d751fd6f1a334335f60eb4ea7317967e8a3b394fab222037e465055)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "logoUri", value)

    @builtins.property
    @jsii.member(jsii_name="rumAppMonitorName")
    def rum_app_monitor_name(self) -> typing.Optional[builtins.str]:
        '''The name of the Amazon CloudWatch RUM app monitor.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "rumAppMonitorName"))

    @rum_app_monitor_name.setter
    def rum_app_monitor_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__df9ebdbd9160837cd02435d4fc61e83b2157baebc7e609c25704e2f5a06a4ce1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "rumAppMonitorName", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with a portal.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4d9d5b1cb404792b51dd7cdf4bcb4e122f6c3b0a37edfb9eee28faa31c321fde)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.ACMManagedProperty",
        jsii_struct_bases=[],
        name_mapping={
            "certificate_arn": "certificateArn",
            "domain_name": "domainName",
        },
    )
    class ACMManagedProperty:
        def __init__(
            self,
            *,
            certificate_arn: builtins.str,
            domain_name: builtins.str,
        ) -> None:
            '''Represents a domain name and certificate for a portal.

            :param certificate_arn: The certificate ARN.
            :param domain_name: The domain name.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-acmmanaged.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                a_cm_managed_property = apiportal.CfnPortal.ACMManagedProperty(
                    certificate_arn="certificateArn",
                    domain_name="domainName"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ae80749188e3b27fb63836a3dab2810f5b74e0a667cb1661a71097e967c43705)
                check_type(argname="argument certificate_arn", value=certificate_arn, expected_type=type_hints["certificate_arn"])
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "certificate_arn": certificate_arn,
                "domain_name": domain_name,
            }

        @builtins.property
        def certificate_arn(self) -> builtins.str:
            '''The certificate ARN.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-acmmanaged.html#cfn-apiportal-portal-acmmanaged-certificatearn
            '''
            result = self._values.get("certificate_arn")
            assert result is not None, "Required property 'certificate_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def domain_name(self) -> builtins.str:
            '''The domain name.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-acmmanaged.html#cfn-apiportal-portal-acmmanaged-domainname
            '''
            result = self._values.get("domain_name")
            assert result is not None, "Required property 'domain_name' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ACMManagedProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.AuthorizationConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"cognito_config": "cognitoConfig", "none": "none"},
    )
    class AuthorizationConfigProperty:
        def __init__(
            self,
            *,
            cognito_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.CognitoConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            none: typing.Any = None,
        ) -> None:
            '''Exactly one of the members is set: None for no authorization, or CognitoConfig for Amazon Cognito.

            :param cognito_config: The configuration for using Amazon Cognito user pools to control access to your portal.
            :param none: Provide no authorization for your portal. This makes your portal publicly accessible on the web.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorizationconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                # none: Any
                
                authorization_config_property = apiportal.CfnPortal.AuthorizationConfigProperty(
                    cognito_config=apiportal.CfnPortal.CognitoConfigProperty(
                        app_client_id="appClientId",
                        user_pool_arn="userPoolArn",
                        user_pool_domain="userPoolDomain"
                    ),
                    none=none
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__48d805bb5eaadcf13e3d2063ff4ea2e9763ca8592b89232799c53e9bdb6fe73e)
                check_type(argname="argument cognito_config", value=cognito_config, expected_type=type_hints["cognito_config"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cognito_config is not None:
                self._values["cognito_config"] = cognito_config
            if none is not None:
                self._values["none"] = none

        @builtins.property
        def cognito_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.CognitoConfigProperty"]]:
            '''The configuration for using Amazon Cognito user pools to control access to your portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorizationconfig.html#cfn-apiportal-portal-authorizationconfig-cognitoconfig
            '''
            result = self._values.get("cognito_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.CognitoConfigProperty"]], result)

        @builtins.property
        def none(self) -> typing.Any:
            '''Provide no authorization for your portal.

            This makes your portal publicly accessible on the web.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorizationconfig.html#cfn-apiportal-portal-authorizationconfig-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AuthorizationConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.AuthorizationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "authorization_config": "authorizationConfig",
            "fine_grained_access_control": "fineGrainedAccessControl",
        },
    )
    class AuthorizationProperty:
        def __init__(
            self,
            *,
            authorization_config: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.AuthorizationConfigProperty", typing.Dict[builtins.str, typing.Any]]],
            fine_grained_access_control: builtins.str,
        ) -> None:
            '''Represents an authorization configuration for a portal.

            :param authorization_config: Exactly one of the members is set: None for no authorization, or CognitoConfig for Amazon Cognito.
            :param fine_grained_access_control: Whether fine-grained access control is enforced for the portal. No default: the template states the posture explicitly.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorization.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                # none: Any
                
                authorization_property = apiportal.CfnPortal.AuthorizationProperty(
                    authorization_config=apiportal.CfnPortal.AuthorizationConfigProperty(
                        cognito_config=apiportal.CfnPortal.CognitoConfigProperty(
                            app_client_id="appClientId",
                            user_pool_arn="userPoolArn",
                            user_pool_domain="userPoolDomain"
                        ),
                        none=none
                    ),
                    fine_grained_access_control="fineGrainedAccessControl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0555c94fb7dd7519d83156917d1f6270f28bbab0777007ec9241fe80f370f5d1)
                check_type(argname="argument authorization_config", value=authorization_config, expected_type=type_hints["authorization_config"])
                check_type(argname="argument fine_grained_access_control", value=fine_grained_access_control, expected_type=type_hints["fine_grained_access_control"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "authorization_config": authorization_config,
                "fine_grained_access_control": fine_grained_access_control,
            }

        @builtins.property
        def authorization_config(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationConfigProperty"]:
            '''Exactly one of the members is set: None for no authorization, or CognitoConfig for Amazon Cognito.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorization.html#cfn-apiportal-portal-authorization-authorizationconfig
            '''
            result = self._values.get("authorization_config")
            assert result is not None, "Required property 'authorization_config' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationConfigProperty"], result)

        @builtins.property
        def fine_grained_access_control(self) -> builtins.str:
            '''Whether fine-grained access control is enforced for the portal.

            No default: the template states the posture explicitly.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-authorization.html#cfn-apiportal-portal-authorization-finegrainedaccesscontrol
            '''
            result = self._values.get("fine_grained_access_control")
            assert result is not None, "Required property 'fine_grained_access_control' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AuthorizationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.CognitoConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "app_client_id": "appClientId",
            "user_pool_arn": "userPoolArn",
            "user_pool_domain": "userPoolDomain",
        },
    )
    class CognitoConfigProperty:
        def __init__(
            self,
            *,
            app_client_id: builtins.str,
            user_pool_arn: builtins.str,
            user_pool_domain: builtins.str,
        ) -> None:
            '''The configuration for using Amazon Cognito user pools to control access to your portal.

            :param app_client_id: The app client ID.
            :param user_pool_arn: The user pool ARN.
            :param user_pool_domain: The user pool domain.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-cognitoconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                cognito_config_property = apiportal.CfnPortal.CognitoConfigProperty(
                    app_client_id="appClientId",
                    user_pool_arn="userPoolArn",
                    user_pool_domain="userPoolDomain"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__29ec163a10d4ca279c593e312ae99dd3888b5d1631900e715f2ec245d455975f)
                check_type(argname="argument app_client_id", value=app_client_id, expected_type=type_hints["app_client_id"])
                check_type(argname="argument user_pool_arn", value=user_pool_arn, expected_type=type_hints["user_pool_arn"])
                check_type(argname="argument user_pool_domain", value=user_pool_domain, expected_type=type_hints["user_pool_domain"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "app_client_id": app_client_id,
                "user_pool_arn": user_pool_arn,
                "user_pool_domain": user_pool_domain,
            }

        @builtins.property
        def app_client_id(self) -> builtins.str:
            '''The app client ID.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-cognitoconfig.html#cfn-apiportal-portal-cognitoconfig-appclientid
            '''
            result = self._values.get("app_client_id")
            assert result is not None, "Required property 'app_client_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def user_pool_arn(self) -> builtins.str:
            '''The user pool ARN.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-cognitoconfig.html#cfn-apiportal-portal-cognitoconfig-userpoolarn
            '''
            result = self._values.get("user_pool_arn")
            assert result is not None, "Required property 'user_pool_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def user_pool_domain(self) -> builtins.str:
            '''The user pool domain.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-cognitoconfig.html#cfn-apiportal-portal-cognitoconfig-userpooldomain
            '''
            result = self._values.get("user_pool_domain")
            assert result is not None, "Required property 'user_pool_domain' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CognitoConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.CustomColorsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "accent_color": "accentColor",
            "background_color": "backgroundColor",
            "error_validation_color": "errorValidationColor",
            "header_color": "headerColor",
            "navigation_color": "navigationColor",
            "text_color": "textColor",
        },
    )
    class CustomColorsProperty:
        def __init__(
            self,
            *,
            accent_color: builtins.str,
            background_color: builtins.str,
            error_validation_color: builtins.str,
            header_color: builtins.str,
            navigation_color: builtins.str,
            text_color: builtins.str,
        ) -> None:
            '''Represents custom colors for a published portal.

            :param accent_color: 
            :param background_color: 
            :param error_validation_color: 
            :param header_color: 
            :param navigation_color: 
            :param text_color: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                custom_colors_property = apiportal.CfnPortal.CustomColorsProperty(
                    accent_color="accentColor",
                    background_color="backgroundColor",
                    error_validation_color="errorValidationColor",
                    header_color="headerColor",
                    navigation_color="navigationColor",
                    text_color="textColor"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2c517b5293b47211ff07766aa7320b019f8ca5e41cc3a591b0daebc062523cf5)
                check_type(argname="argument accent_color", value=accent_color, expected_type=type_hints["accent_color"])
                check_type(argname="argument background_color", value=background_color, expected_type=type_hints["background_color"])
                check_type(argname="argument error_validation_color", value=error_validation_color, expected_type=type_hints["error_validation_color"])
                check_type(argname="argument header_color", value=header_color, expected_type=type_hints["header_color"])
                check_type(argname="argument navigation_color", value=navigation_color, expected_type=type_hints["navigation_color"])
                check_type(argname="argument text_color", value=text_color, expected_type=type_hints["text_color"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "accent_color": accent_color,
                "background_color": background_color,
                "error_validation_color": error_validation_color,
                "header_color": header_color,
                "navigation_color": navigation_color,
                "text_color": text_color,
            }

        @builtins.property
        def accent_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-accentcolor
            '''
            result = self._values.get("accent_color")
            assert result is not None, "Required property 'accent_color' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def background_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-backgroundcolor
            '''
            result = self._values.get("background_color")
            assert result is not None, "Required property 'background_color' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def error_validation_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-errorvalidationcolor
            '''
            result = self._values.get("error_validation_color")
            assert result is not None, "Required property 'error_validation_color' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def header_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-headercolor
            '''
            result = self._values.get("header_color")
            assert result is not None, "Required property 'header_color' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def navigation_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-navigationcolor
            '''
            result = self._values.get("navigation_color")
            assert result is not None, "Required property 'navigation_color' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def text_color(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-customcolors.html#cfn-apiportal-portal-customcolors-textcolor
            '''
            result = self._values.get("text_color")
            assert result is not None, "Required property 'text_color' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomColorsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.EndpointConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "acm_managed": "acmManaged",
            "certificate_arn": "certificateArn",
            "domain_name": "domainName",
            "none": "none",
            "portal_default_domain_name": "portalDefaultDomainName",
            "portal_domain_hosted_zone_id": "portalDomainHostedZoneId",
        },
    )
    class EndpointConfigurationProperty:
        def __init__(
            self,
            *,
            acm_managed: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.ACMManagedProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            certificate_arn: typing.Optional[builtins.str] = None,
            domain_name: typing.Optional[builtins.str] = None,
            none: typing.Any = None,
            portal_default_domain_name: typing.Optional[builtins.str] = None,
            portal_domain_hosted_zone_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Represents an endpoint configuration for a portal.

            :param acm_managed: Represents a domain name and certificate for a portal.
            :param certificate_arn: The ARN of the ACM certificate.
            :param domain_name: The domain name.
            :param none: Provide no authorization for your portal. This makes your portal publicly accessible on the web.
            :param portal_default_domain_name: The portal default domain name. Generated and managed by API Portal.
            :param portal_domain_hosted_zone_id: The portal domain hosted zone identifier.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                # none: Any
                
                endpoint_configuration_property = apiportal.CfnPortal.EndpointConfigurationProperty(
                    acm_managed=apiportal.CfnPortal.ACMManagedProperty(
                        certificate_arn="certificateArn",
                        domain_name="domainName"
                    ),
                    certificate_arn="certificateArn",
                    domain_name="domainName",
                    none=none,
                    portal_default_domain_name="portalDefaultDomainName",
                    portal_domain_hosted_zone_id="portalDomainHostedZoneId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__192f648793302f656391f86070479d2682c7886c1df4a4d9ba5f827bfe78135d)
                check_type(argname="argument acm_managed", value=acm_managed, expected_type=type_hints["acm_managed"])
                check_type(argname="argument certificate_arn", value=certificate_arn, expected_type=type_hints["certificate_arn"])
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
                check_type(argname="argument portal_default_domain_name", value=portal_default_domain_name, expected_type=type_hints["portal_default_domain_name"])
                check_type(argname="argument portal_domain_hosted_zone_id", value=portal_domain_hosted_zone_id, expected_type=type_hints["portal_domain_hosted_zone_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if acm_managed is not None:
                self._values["acm_managed"] = acm_managed
            if certificate_arn is not None:
                self._values["certificate_arn"] = certificate_arn
            if domain_name is not None:
                self._values["domain_name"] = domain_name
            if none is not None:
                self._values["none"] = none
            if portal_default_domain_name is not None:
                self._values["portal_default_domain_name"] = portal_default_domain_name
            if portal_domain_hosted_zone_id is not None:
                self._values["portal_domain_hosted_zone_id"] = portal_domain_hosted_zone_id

        @builtins.property
        def acm_managed(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.ACMManagedProperty"]]:
            '''Represents a domain name and certificate for a portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-acmmanaged
            '''
            result = self._values.get("acm_managed")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.ACMManagedProperty"]], result)

        @builtins.property
        def certificate_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the ACM certificate.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-certificatearn
            '''
            result = self._values.get("certificate_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def domain_name(self) -> typing.Optional[builtins.str]:
            '''The domain name.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-domainname
            '''
            result = self._values.get("domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def none(self) -> typing.Any:
            '''Provide no authorization for your portal.

            This makes your portal publicly accessible on the web.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Any, result)

        @builtins.property
        def portal_default_domain_name(self) -> typing.Optional[builtins.str]:
            '''The portal default domain name.

            Generated and managed by API Portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-portaldefaultdomainname
            '''
            result = self._values.get("portal_default_domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def portal_domain_hosted_zone_id(self) -> typing.Optional[builtins.str]:
            '''The portal domain hosted zone identifier.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-endpointconfiguration.html#cfn-apiportal-portal-endpointconfiguration-portaldomainhostedzoneid
            '''
            result = self._values.get("portal_domain_hosted_zone_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EndpointConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.PortalContentProperty",
        jsii_struct_bases=[],
        name_mapping={
            "display_name": "displayName",
            "theme": "theme",
            "description": "description",
        },
    )
    class PortalContentProperty:
        def __init__(
            self,
            *,
            display_name: builtins.str,
            theme: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.PortalThemeProperty", typing.Dict[builtins.str, typing.Any]]],
            description: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Contains the content that is visible to portal consumers including the themes, display names, and description.

            :param display_name: The display name for the portal.
            :param theme: Defines the theme for a portal.
            :param description: A description of the portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portalcontent.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                portal_content_property = apiportal.CfnPortal.PortalContentProperty(
                    display_name="displayName",
                    theme=apiportal.CfnPortal.PortalThemeProperty(
                        custom_colors=apiportal.CfnPortal.CustomColorsProperty(
                            accent_color="accentColor",
                            background_color="backgroundColor",
                            error_validation_color="errorValidationColor",
                            header_color="headerColor",
                            navigation_color="navigationColor",
                            text_color="textColor"
                        ),
                
                        # the properties below are optional
                        logo_uploaded_at="logoUploadedAt"
                    ),
                
                    # the properties below are optional
                    description="description"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__19f9feea970f74afa6e591a5ada5d654c1f75751e7d391fba092770824deea42)
                check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
                check_type(argname="argument theme", value=theme, expected_type=type_hints["theme"])
                check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "display_name": display_name,
                "theme": theme,
            }
            if description is not None:
                self._values["description"] = description

        @builtins.property
        def display_name(self) -> builtins.str:
            '''The display name for the portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portalcontent.html#cfn-apiportal-portal-portalcontent-displayname
            '''
            result = self._values.get("display_name")
            assert result is not None, "Required property 'display_name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def theme(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalThemeProperty"]:
            '''Defines the theme for a portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portalcontent.html#cfn-apiportal-portal-portalcontent-theme
            '''
            result = self._values.get("theme")
            assert result is not None, "Required property 'theme' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalThemeProperty"], result)

        @builtins.property
        def description(self) -> typing.Optional[builtins.str]:
            '''A description of the portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portalcontent.html#cfn-apiportal-portal-portalcontent-description
            '''
            result = self._values.get("description")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PortalContentProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.PortalThemeProperty",
        jsii_struct_bases=[],
        name_mapping={
            "custom_colors": "customColors",
            "logo_uploaded_at": "logoUploadedAt",
        },
    )
    class PortalThemeProperty:
        def __init__(
            self,
            *,
            custom_colors: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.CustomColorsProperty", typing.Dict[builtins.str, typing.Any]]],
            logo_uploaded_at: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Defines the theme for a portal.

            :param custom_colors: Represents custom colors for a published portal.
            :param logo_uploaded_at: The timestamp when the logo was last uploaded.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portaltheme.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                portal_theme_property = apiportal.CfnPortal.PortalThemeProperty(
                    custom_colors=apiportal.CfnPortal.CustomColorsProperty(
                        accent_color="accentColor",
                        background_color="backgroundColor",
                        error_validation_color="errorValidationColor",
                        header_color="headerColor",
                        navigation_color="navigationColor",
                        text_color="textColor"
                    ),
                
                    # the properties below are optional
                    logo_uploaded_at="logoUploadedAt"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4f1400780a3e2eeb787d1afcb58fa8e14b6c64479c6ac1ff745fb0f702a1a76c)
                check_type(argname="argument custom_colors", value=custom_colors, expected_type=type_hints["custom_colors"])
                check_type(argname="argument logo_uploaded_at", value=logo_uploaded_at, expected_type=type_hints["logo_uploaded_at"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "custom_colors": custom_colors,
            }
            if logo_uploaded_at is not None:
                self._values["logo_uploaded_at"] = logo_uploaded_at

        @builtins.property
        def custom_colors(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.CustomColorsProperty"]:
            '''Represents custom colors for a published portal.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portaltheme.html#cfn-apiportal-portal-portaltheme-customcolors
            '''
            result = self._values.get("custom_colors")
            assert result is not None, "Required property 'custom_colors' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.CustomColorsProperty"], result)

        @builtins.property
        def logo_uploaded_at(self) -> typing.Optional[builtins.str]:
            '''The timestamp when the logo was last uploaded.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-portaltheme.html#cfn-apiportal-portal-portaltheme-logouploadedat
            '''
            result = self._values.get("logo_uploaded_at")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PortalThemeProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnPortal.StatusExceptionProperty",
        jsii_struct_bases=[],
        name_mapping={"exception": "exception", "message": "message"},
    )
    class StatusExceptionProperty:
        def __init__(
            self,
            *,
            exception: typing.Optional[builtins.str] = None,
            message: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Failure detail for the portal's publish status.

            :param exception: The reason the portal's last publish or disable failed.
            :param message: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-statusexception.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                status_exception_property = apiportal.CfnPortal.StatusExceptionProperty(
                    exception="exception",
                    message="message"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bf7b08253c7badd1e1cd1c6755b8a350ac18c28442863547538f641c6d3f10b8)
                check_type(argname="argument exception", value=exception, expected_type=type_hints["exception"])
                check_type(argname="argument message", value=message, expected_type=type_hints["message"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if exception is not None:
                self._values["exception"] = exception
            if message is not None:
                self._values["message"] = message

        @builtins.property
        def exception(self) -> typing.Optional[builtins.str]:
            '''The reason the portal's last publish or disable failed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-statusexception.html#cfn-apiportal-portal-statusexception-exception
            '''
            result = self._values.get("exception")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def message(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-portal-statusexception.html#cfn-apiportal-portal-statusexception-message
            '''
            result = self._values.get("message")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StatusExceptionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnPortalProps",
    jsii_struct_bases=[],
    name_mapping={
        "authorization": "authorization",
        "endpoint_configuration": "endpointConfiguration",
        "portal_content": "portalContent",
        "included_product_arns": "includedProductArns",
        "logo_uri": "logoUri",
        "rum_app_monitor_name": "rumAppMonitorName",
        "tags": "tags",
    },
)
class CfnPortalProps:
    def __init__(
        self,
        *,
        authorization: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.AuthorizationProperty", typing.Dict[builtins.str, typing.Any]]],
        endpoint_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.EndpointConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        portal_content: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnPortal.PortalContentProperty", typing.Dict[builtins.str, typing.Any]]],
        included_product_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
        logo_uri: typing.Optional[builtins.str] = None,
        rum_app_monitor_name: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnPortal``.

        :param authorization: Represents an authorization configuration for a portal.
        :param endpoint_configuration: Represents an endpoint configuration for a portal.
        :param portal_content: Contains the content that is visible to portal consumers including the themes, display names, and description.
        :param included_product_arns: The ARNs of the products included in the portal.
        :param logo_uri: The logo URI.
        :param rum_app_monitor_name: The name of the Amazon CloudWatch RUM app monitor.
        :param tags: The tags associated with a portal.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            # none: Any
            
            cfn_portal_props = apiportal.CfnPortalProps(
                authorization=apiportal.CfnPortal.AuthorizationProperty(
                    authorization_config=apiportal.CfnPortal.AuthorizationConfigProperty(
                        cognito_config=apiportal.CfnPortal.CognitoConfigProperty(
                            app_client_id="appClientId",
                            user_pool_arn="userPoolArn",
                            user_pool_domain="userPoolDomain"
                        ),
                        none=none
                    ),
                    fine_grained_access_control="fineGrainedAccessControl"
                ),
                endpoint_configuration=apiportal.CfnPortal.EndpointConfigurationProperty(
                    acm_managed=apiportal.CfnPortal.ACMManagedProperty(
                        certificate_arn="certificateArn",
                        domain_name="domainName"
                    ),
                    certificate_arn="certificateArn",
                    domain_name="domainName",
                    none=none,
                    portal_default_domain_name="portalDefaultDomainName",
                    portal_domain_hosted_zone_id="portalDomainHostedZoneId"
                ),
                portal_content=apiportal.CfnPortal.PortalContentProperty(
                    display_name="displayName",
                    theme=apiportal.CfnPortal.PortalThemeProperty(
                        custom_colors=apiportal.CfnPortal.CustomColorsProperty(
                            accent_color="accentColor",
                            background_color="backgroundColor",
                            error_validation_color="errorValidationColor",
                            header_color="headerColor",
                            navigation_color="navigationColor",
                            text_color="textColor"
                        ),
            
                        # the properties below are optional
                        logo_uploaded_at="logoUploadedAt"
                    ),
            
                    # the properties below are optional
                    description="description"
                ),
            
                # the properties below are optional
                included_product_arns=["includedProductArns"],
                logo_uri="logoUri",
                rum_app_monitor_name="rumAppMonitorName",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__661c706bb9b8db3212fca06438c51a1f3f1fa44626b42ed86d2ca6272cc1457c)
            check_type(argname="argument authorization", value=authorization, expected_type=type_hints["authorization"])
            check_type(argname="argument endpoint_configuration", value=endpoint_configuration, expected_type=type_hints["endpoint_configuration"])
            check_type(argname="argument portal_content", value=portal_content, expected_type=type_hints["portal_content"])
            check_type(argname="argument included_product_arns", value=included_product_arns, expected_type=type_hints["included_product_arns"])
            check_type(argname="argument logo_uri", value=logo_uri, expected_type=type_hints["logo_uri"])
            check_type(argname="argument rum_app_monitor_name", value=rum_app_monitor_name, expected_type=type_hints["rum_app_monitor_name"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "authorization": authorization,
            "endpoint_configuration": endpoint_configuration,
            "portal_content": portal_content,
        }
        if included_product_arns is not None:
            self._values["included_product_arns"] = included_product_arns
        if logo_uri is not None:
            self._values["logo_uri"] = logo_uri
        if rum_app_monitor_name is not None:
            self._values["rum_app_monitor_name"] = rum_app_monitor_name
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def authorization(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationProperty"]:
        '''Represents an authorization configuration for a portal.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-authorization
        '''
        result = self._values.get("authorization")
        assert result is not None, "Required property 'authorization' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.AuthorizationProperty"], result)

    @builtins.property
    def endpoint_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.EndpointConfigurationProperty"]:
        '''Represents an endpoint configuration for a portal.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-endpointconfiguration
        '''
        result = self._values.get("endpoint_configuration")
        assert result is not None, "Required property 'endpoint_configuration' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.EndpointConfigurationProperty"], result)

    @builtins.property
    def portal_content(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalContentProperty"]:
        '''Contains the content that is visible to portal consumers including the themes, display names, and description.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-portalcontent
        '''
        result = self._values.get("portal_content")
        assert result is not None, "Required property 'portal_content' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnPortal.PortalContentProperty"], result)

    @builtins.property
    def included_product_arns(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The ARNs of the products included in the portal.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-includedproductarns
        '''
        result = self._values.get("included_product_arns")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def logo_uri(self) -> typing.Optional[builtins.str]:
        '''The logo URI.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-logouri
        '''
        result = self._values.get("logo_uri")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def rum_app_monitor_name(self) -> typing.Optional[builtins.str]:
        '''The name of the Amazon CloudWatch RUM app monitor.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-rumappmonitorname
        '''
        result = self._values.get("rum_app_monitor_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with a portal.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portal.html#cfn-apiportal-portal-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnPortalProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IPortalPublicationRef)
class CfnPortalPublication(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnPortalPublication",
):
    '''Resource Type definition for AWS::APIPortal::PortalPublication.

    Drives the publish/unpublish lifecycle of an AWS::APIPortal::Portal. A separate resource keyed on PortalArn with a customer-controlled ChangeToken as the change-trigger. Customers may set ChangeToken to a literal value, a CFN parameter (manual republish), or a Fn::Sub-composed string referencing dependent resources' UpdatedAt attributes (auto-republish through CFN's dependency graph).

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portalpublication.html
    :cloudformationResource: AWS::APIPortal::PortalPublication
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_portal_publication = apiportal.CfnPortalPublication(self, "MyCfnPortalPublication",
            change_token="changeToken",
            portal_arn="portalArn",
        
            # the properties below are optional
            description="description"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        change_token: builtins.str,
        portal_arn: builtins.str,
        description: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::PortalPublication``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param change_token: Customer-supplied change-trigger string. Any change forces a republish on UpdateHandler. Customers may set this to a literal token, a CFN parameter, or a Fn::Sub-composed string (for example, a concatenation of dependent resources' UpdatedAt attributes) to chain republish through CFN's dependency graph.
        :param portal_arn: The ARN of the parent portal that this PortalPublication targets.
        :param description: A description of the changes made in this published version. Forwarded to PublishPortal.description.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ba130a725e508a701b267827914d857880b7e70f3c0864d7255274fd12b9333a)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnPortalPublicationProps(
            change_token=change_token, portal_arn=portal_arn, description=description
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnPortalPublication")
    @builtins.classmethod
    def is_cfn_portal_publication(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnPortalPublication.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b89f1e4295c362cd5b37dadc4523c70febd897ebf571b4bea0a9d6be4a190171)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnPortalPublication", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b172401a8e56f072bcd3bb856c9682e053aa7552dbab9a7d568ff1aed0a8f64a)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__80c70be1cad155499a9a4074f4fb4e4a38d7e1b35b700ea0c9ca848659fc55f8)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="portalPublicationRef")
    def portal_publication_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.PortalPublicationReference":
        '''A reference to a PortalPublication resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.PortalPublicationReference", jsii.get(self, "portalPublicationRef"))

    @builtins.property
    @jsii.member(jsii_name="changeToken")
    def change_token(self) -> builtins.str:
        '''Customer-supplied change-trigger string.'''
        return typing.cast(builtins.str, jsii.get(self, "changeToken"))

    @change_token.setter
    def change_token(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d71cb8c5ffa65ff7de47852336312abac6b9d810d958d5975b39301cf9d2532b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "changeToken", value)

    @builtins.property
    @jsii.member(jsii_name="portalArn")
    def portal_arn(self) -> builtins.str:
        '''The ARN of the parent portal that this PortalPublication targets.'''
        return typing.cast(builtins.str, jsii.get(self, "portalArn"))

    @portal_arn.setter
    def portal_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4203730bb9bc01dcb376483a2908bfb1809582f1b070a47da910930549e963db)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "portalArn", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the changes made in this published version.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6fdc2f22ec8857e577c010fd313c87a20a941046b5b69ebe0f17b7df2ebfc57b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnPortalPublicationProps",
    jsii_struct_bases=[],
    name_mapping={
        "change_token": "changeToken",
        "portal_arn": "portalArn",
        "description": "description",
    },
)
class CfnPortalPublicationProps:
    def __init__(
        self,
        *,
        change_token: builtins.str,
        portal_arn: builtins.str,
        description: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnPortalPublication``.

        :param change_token: Customer-supplied change-trigger string. Any change forces a republish on UpdateHandler. Customers may set this to a literal token, a CFN parameter, or a Fn::Sub-composed string (for example, a concatenation of dependent resources' UpdatedAt attributes) to chain republish through CFN's dependency graph.
        :param portal_arn: The ARN of the parent portal that this PortalPublication targets.
        :param description: A description of the changes made in this published version. Forwarded to PublishPortal.description.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portalpublication.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_portal_publication_props = apiportal.CfnPortalPublicationProps(
                change_token="changeToken",
                portal_arn="portalArn",
            
                # the properties below are optional
                description="description"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d71959efbfc166de1e7b94505aed631861fcb5d226552e3ea9d694123af48397)
            check_type(argname="argument change_token", value=change_token, expected_type=type_hints["change_token"])
            check_type(argname="argument portal_arn", value=portal_arn, expected_type=type_hints["portal_arn"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "change_token": change_token,
            "portal_arn": portal_arn,
        }
        if description is not None:
            self._values["description"] = description

    @builtins.property
    def change_token(self) -> builtins.str:
        '''Customer-supplied change-trigger string.

        Any change forces a republish on UpdateHandler. Customers may set this to a literal token, a CFN parameter, or a Fn::Sub-composed string (for example, a concatenation of dependent resources' UpdatedAt attributes) to chain republish through CFN's dependency graph.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portalpublication.html#cfn-apiportal-portalpublication-changetoken
        '''
        result = self._values.get("change_token")
        assert result is not None, "Required property 'change_token' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def portal_arn(self) -> builtins.str:
        '''The ARN of the parent portal that this PortalPublication targets.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portalpublication.html#cfn-apiportal-portalpublication-portalarn
        '''
        result = self._values.get("portal_arn")
        assert result is not None, "Required property 'portal_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the changes made in this published version.

        Forwarded to PublishPortal.description.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-portalpublication.html#cfn-apiportal-portalpublication-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnPortalPublicationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProduct(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProduct",
):
    '''Resource Type definition for AWS::APIPortal::Product.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html
    :cloudformationResource: AWS::APIPortal::Product
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_product = apiportal.CfnProduct(self, "MyCfnProduct",
            display_name="displayName",
        
            # the properties below are optional
            api_selection_configuration=apiportal.CfnProduct.ApiSelectionConfigurationProperty(
                api_selection_mode="apiSelectionMode",
        
                # the properties below are optional
                rule_filters=[apiportal.CfnProduct.RuleFilterProperty(
                    key="key",
                    values=["values"]
                )]
            ),
            description="description",
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        display_name: builtins.str,
        api_selection_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProduct.ApiSelectionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        description: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::Product``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param display_name: The display name of the product.
        :param api_selection_configuration: Configuration controlling how APIs are selected for the product.
        :param description: A description of the product.
        :param tags: The tags associated with the product.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__13da94c4c993270d76064ca9b04090ca51e3b72a45841dee2c0b897dd2a6ea83)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductProps(
            display_name=display_name,
            api_selection_configuration=api_selection_configuration,
            description=description,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProduct")
    @builtins.classmethod
    def arn_for_product(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IProductRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__29ac228361e3baae6ee83390157e975cdcb919d95feb0ffaff4527d24bbe7bb6)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProduct", [resource]))

    @jsii.member(jsii_name="isCfnProduct")
    @builtins.classmethod
    def is_cfn_product(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProduct.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__06b4731f8dcfb1d6ad02235eadb96e3d100bbb9c6eaa744ead3cc467e6d8e15f)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProduct", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__85b64aaccaf82fe603acdc9ab7a9a1c2878b66a3a10e5c73b4fcce23d744b86e)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__230010c6b809bcb0bd361452161d9bf5485c220140b850c07731d3c7715faa51)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrProductArn")
    def attr_product_arn(self) -> builtins.str:
        '''The ARN of the product.

        :cloudformationAttribute: ProductArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductId")
    def attr_product_id(self) -> builtins.str:
        '''The product identifier.

        :cloudformationAttribute: ProductId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductId"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the product was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productRef")
    def product_ref(self) -> "_aws_apiportal_7ab8fb93.ProductReference":
        '''A reference to a Product resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductReference", jsii.get(self, "productRef"))

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> builtins.str:
        '''The display name of the product.'''
        return typing.cast(builtins.str, jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__37bc4fde253282e13f0732727dfa9a2eb0d54a4867106fad6460b91b367e84ab)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="apiSelectionConfiguration")
    def api_selection_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.ApiSelectionConfigurationProperty"]]:
        '''Configuration controlling how APIs are selected for the product.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.ApiSelectionConfigurationProperty"]], jsii.get(self, "apiSelectionConfiguration"))

    @api_selection_configuration.setter
    def api_selection_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.ApiSelectionConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c1394f958d49c72ea793e9318e756c7db02b53fa81ed98f7a157bc205398d2a3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "apiSelectionConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the product.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9a5ed643d4cf884bdef9e3cf2174267fb63a961efde824050b10163562542d2f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__27334a6ed129394ee4d2a606508f3848109586b2d42cac9138db4bebadd1ff2b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProduct.ApiSelectionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_selection_mode": "apiSelectionMode",
            "rule_filters": "ruleFilters",
        },
    )
    class ApiSelectionConfigurationProperty:
        def __init__(
            self,
            *,
            api_selection_mode: builtins.str,
            rule_filters: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProduct.RuleFilterProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        ) -> None:
            '''Configuration controlling how APIs are selected for the product.

            :param api_selection_mode: The mode used to select APIs for the product.
            :param rule_filters: The filters that select the product's Managed APIs. Required for RULE_BASED, rejected for CUSTOM. Filters are combined with AND, the values within one filter with OR, and evaluated only over the account's Managed APIs. Replaced as a whole on update, not merged.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-apiselectionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                api_selection_configuration_property = apiportal.CfnProduct.ApiSelectionConfigurationProperty(
                    api_selection_mode="apiSelectionMode",
                
                    # the properties below are optional
                    rule_filters=[apiportal.CfnProduct.RuleFilterProperty(
                        key="key",
                        values=["values"]
                    )]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__573d73e0e998f0734c2a654069a881f18278bbbf8f8d374780b7a77a1f7d9013)
                check_type(argname="argument api_selection_mode", value=api_selection_mode, expected_type=type_hints["api_selection_mode"])
                check_type(argname="argument rule_filters", value=rule_filters, expected_type=type_hints["rule_filters"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "api_selection_mode": api_selection_mode,
            }
            if rule_filters is not None:
                self._values["rule_filters"] = rule_filters

        @builtins.property
        def api_selection_mode(self) -> builtins.str:
            '''The mode used to select APIs for the product.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-apiselectionconfiguration.html#cfn-apiportal-product-apiselectionconfiguration-apiselectionmode
            '''
            result = self._values.get("api_selection_mode")
            assert result is not None, "Required property 'api_selection_mode' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def rule_filters(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.RuleFilterProperty"]]]]:
            '''The filters that select the product's Managed APIs.

            Required for RULE_BASED, rejected for CUSTOM. Filters are combined with AND, the values within one filter with OR, and evaluated only over the account's Managed APIs. Replaced as a whole on update, not merged.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-apiselectionconfiguration.html#cfn-apiportal-product-apiselectionconfiguration-rulefilters
            '''
            result = self._values.get("rule_filters")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.RuleFilterProperty"]]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiSelectionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProduct.RuleFilterProperty",
        jsii_struct_bases=[],
        name_mapping={"key": "key", "values": "values"},
    )
    class RuleFilterProperty:
        def __init__(
            self,
            *,
            key: builtins.str,
            values: typing.Sequence[builtins.str],
        ) -> None:
            '''A filter that selects Managed APIs by one attribute.

            Values are compared to the attribute as literals: exact and case-sensitive, no wildcards.

            :param key: The Managed API attribute to match on.
            :param values: The values to match. The filter matches when the attribute equals any of them.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-rulefilter.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                rule_filter_property = apiportal.CfnProduct.RuleFilterProperty(
                    key="key",
                    values=["values"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a4313600f29f60bad8b31890331de8f0ad89d8bc70375d1b6f90266bb995fbcf)
                check_type(argname="argument key", value=key, expected_type=type_hints["key"])
                check_type(argname="argument values", value=values, expected_type=type_hints["values"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "key": key,
                "values": values,
            }

        @builtins.property
        def key(self) -> builtins.str:
            '''The Managed API attribute to match on.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-rulefilter.html#cfn-apiportal-product-rulefilter-key
            '''
            result = self._values.get("key")
            assert result is not None, "Required property 'key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def values(self) -> typing.List[builtins.str]:
            '''The values to match.

            The filter matches when the attribute equals any of them.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-product-rulefilter.html#cfn-apiportal-product-rulefilter-values
            '''
            result = self._values.get("values")
            assert result is not None, "Required property 'values' is missing"
            return typing.cast(typing.List[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "RuleFilterProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductApiPageRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProductApiPage(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage",
):
    '''Resource Type definition for AWS::APIPortal::ProductApiPage.

    Per-API documentation page attached to an AWS::APIPortal::Product.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html
    :cloudformationResource: AWS::APIPortal::ProductApiPage
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        # none: Any
        
        cfn_product_api_page = apiportal.CfnProductApiPage(self, "MyCfnProductApiPage",
            product_id="productId",
        
            # the properties below are optional
            display_content=apiportal.CfnProductApiPage.DisplayContentProperty(
                api_url="apiUrl",
                body="body",
                none=none,
                operation_name="operationName",
                overrides=apiportal.CfnProductApiPage.DisplayContentOverridesProperty(
                    api_url="apiUrl",
                    body="body",
                    operation_name="operationName"
                )
            ),
            managed_api_id="managedApiId",
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            try_it_state="tryItState"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        product_id: builtins.str,
        display_content: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductApiPage.DisplayContentProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        managed_api_id: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        try_it_state: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ProductApiPage``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param product_id: The identifier of the parent Product.
        :param display_content: Three-mode content: write with either Overrides or None; the service populates ApiUrl, OperationName and Body on Read.
        :param managed_api_id: Identifier of the Managed API this page documents.
        :param tags: The tags associated with the product API page.
        :param try_it_state: Whether the interactive TryIt UI is enabled for this API.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f001220cceab3105cc1e09e13a4cd468cf1f5244de6a5a2c95dcd030590ce143)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductApiPageProps(
            product_id=product_id,
            display_content=display_content,
            managed_api_id=managed_api_id,
            tags=tags,
            try_it_state=try_it_state,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProductApiPage")
    @builtins.classmethod
    def arn_for_product_api_page(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IProductApiPageRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ef6d38ae8a1862acae9a7dc6fd953770d0222c6915adfb6db6194cd3363667ca)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProductApiPage", [resource]))

    @jsii.member(jsii_name="isCfnProductApiPage")
    @builtins.classmethod
    def is_cfn_product_api_page(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProductApiPage.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6d382c6a7f1676320525f12decd469371c6b8c25d4a00cac986edd29d07f5f9f)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProductApiPage", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a7f26b33fc7b2154fa92831f1f82f314d83faaa0453dd0a31fd868e055089d61)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__106155b13364d4e94ed87041fca15a6cc640cb02e7c05936819d596581cd1808)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrApiId")
    def attr_api_id(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The route (Path + Method) on the source-service resource, resolved from the Managed API's signature.

        One ResourceArn covers API Gateway, ALB, and CloudFront.

        :cloudformationAttribute: ApiId
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrApiId"))

    @builtins.property
    @jsii.member(jsii_name="attrDisplayContentApiUrl")
    def attr_display_content_api_url(self) -> builtins.str:
        '''Service-rendered API URL.

        Read-only.

        :cloudformationAttribute: DisplayContent.ApiUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDisplayContentApiUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrDisplayContentBody")
    def attr_display_content_body(self) -> builtins.str:
        '''Service-rendered documentation body.

        Read-only.

        :cloudformationAttribute: DisplayContent.Body
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDisplayContentBody"))

    @builtins.property
    @jsii.member(jsii_name="attrDisplayContentOperationName")
    def attr_display_content_operation_name(self) -> builtins.str:
        '''Service-rendered operation name.

        Read-only.

        :cloudformationAttribute: DisplayContent.OperationName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDisplayContentOperationName"))

    @builtins.property
    @jsii.member(jsii_name="attrProductApiPageArn")
    def attr_product_api_page_arn(self) -> builtins.str:
        '''The ARN of the product API page.

        :cloudformationAttribute: ProductApiPageArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductApiPageArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductApiPageId")
    def attr_product_api_page_id(self) -> builtins.str:
        '''The product API page identifier.

        :cloudformationAttribute: ProductApiPageId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductApiPageId"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''Provisioning status of the API documentation.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusException")
    def attr_status_exception(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Reported when Status is FAILED.

        :cloudformationAttribute: StatusException
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrStatusException"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusExceptionException")
    def attr_status_exception_exception(self) -> builtins.str:
        '''
        :cloudformationAttribute: StatusException.Exception
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusExceptionException"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusExceptionMessage")
    def attr_status_exception_message(self) -> builtins.str:
        '''
        :cloudformationAttribute: StatusException.Message
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusExceptionMessage"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the product API page was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productApiPageRef")
    def product_api_page_ref(self) -> "_aws_apiportal_7ab8fb93.ProductApiPageReference":
        '''A reference to a ProductApiPage resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductApiPageReference", jsii.get(self, "productApiPageRef"))

    @builtins.property
    @jsii.member(jsii_name="productId")
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.'''
        return typing.cast(builtins.str, jsii.get(self, "productId"))

    @product_id.setter
    def product_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__94713a165b27129fd64f6619c82a186d4d4cff6ed1fd06bfb010b7aeb2699483)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productId", value)

    @builtins.property
    @jsii.member(jsii_name="displayContent")
    def display_content(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentProperty"]]:
        '''Three-mode content: write with either Overrides or None;'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentProperty"]], jsii.get(self, "displayContent"))

    @display_content.setter
    def display_content(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__675c34dbccd7675eb6a974fdbcf26cdf342b2ef564e53ca87a30804eab08abac)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayContent", value)

    @builtins.property
    @jsii.member(jsii_name="managedApiId")
    def managed_api_id(self) -> typing.Optional[builtins.str]:
        '''Identifier of the Managed API this page documents.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "managedApiId"))

    @managed_api_id.setter
    def managed_api_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bcce57ed97a40164af4d34075492a2bd5b33ce83cc3ae70d93b139aae4da0b8e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "managedApiId", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product API page.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d4fe7fcd0bc10de680bc84effb2d16b887a73a74ebde42956d0d2a839e03291e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="tryItState")
    def try_it_state(self) -> typing.Optional[builtins.str]:
        '''Whether the interactive TryIt UI is enabled for this API.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "tryItState"))

    @try_it_state.setter
    def try_it_state(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cef8814abf0d2941c469eff3be8486fdf45a892acf2315b0b49ad9d3e1bae92b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tryItState", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage.ApiIdProperty",
        jsii_struct_bases=[],
        name_mapping={"identifier_parts": "identifierParts"},
    )
    class ApiIdProperty:
        def __init__(
            self,
            *,
            identifier_parts: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductApiPage.IdentifierPartsProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''The route (Path + Method) on the source-service resource, resolved from the Managed API's signature.

            One ResourceArn covers API Gateway, ALB, and CloudFront.

            :param identifier_parts: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-apiid.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                api_id_property = apiportal.CfnProductApiPage.ApiIdProperty(
                    identifier_parts=apiportal.CfnProductApiPage.IdentifierPartsProperty(
                        method="method",
                        path="path",
                        resource_arn="resourceArn"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__02bcb8736dd8590db5f45f94878e3306b603d3383e5375e78cedfa7844b57bf2)
                check_type(argname="argument identifier_parts", value=identifier_parts, expected_type=type_hints["identifier_parts"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "identifier_parts": identifier_parts,
            }

        @builtins.property
        def identifier_parts(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.IdentifierPartsProperty"]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-apiid.html#cfn-apiportal-productapipage-apiid-identifierparts
            '''
            result = self._values.get("identifier_parts")
            assert result is not None, "Required property 'identifier_parts' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.IdentifierPartsProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ApiIdProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage.DisplayContentOverridesProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_url": "apiUrl",
            "body": "body",
            "operation_name": "operationName",
        },
    )
    class DisplayContentOverridesProperty:
        def __init__(
            self,
            *,
            api_url: typing.Optional[builtins.str] = None,
            body: typing.Optional[builtins.str] = None,
            operation_name: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Customer-supplied overrides for the service-rendered API documentation.

            :param api_url: Override for the API URL.
            :param body: Override for the documentation body.
            :param operation_name: Override for the operation name.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontentoverrides.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                display_content_overrides_property = apiportal.CfnProductApiPage.DisplayContentOverridesProperty(
                    api_url="apiUrl",
                    body="body",
                    operation_name="operationName"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__200ed10722e63d68f99520823515714f7ee6d32ab1dc52ab174d46149dacb10e)
                check_type(argname="argument api_url", value=api_url, expected_type=type_hints["api_url"])
                check_type(argname="argument body", value=body, expected_type=type_hints["body"])
                check_type(argname="argument operation_name", value=operation_name, expected_type=type_hints["operation_name"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_url is not None:
                self._values["api_url"] = api_url
            if body is not None:
                self._values["body"] = body
            if operation_name is not None:
                self._values["operation_name"] = operation_name

        @builtins.property
        def api_url(self) -> typing.Optional[builtins.str]:
            '''Override for the API URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontentoverrides.html#cfn-apiportal-productapipage-displaycontentoverrides-apiurl
            '''
            result = self._values.get("api_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def body(self) -> typing.Optional[builtins.str]:
            '''Override for the documentation body.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontentoverrides.html#cfn-apiportal-productapipage-displaycontentoverrides-body
            '''
            result = self._values.get("body")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def operation_name(self) -> typing.Optional[builtins.str]:
            '''Override for the operation name.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontentoverrides.html#cfn-apiportal-productapipage-displaycontentoverrides-operationname
            '''
            result = self._values.get("operation_name")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DisplayContentOverridesProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage.DisplayContentProperty",
        jsii_struct_bases=[],
        name_mapping={
            "api_url": "apiUrl",
            "body": "body",
            "none": "none",
            "operation_name": "operationName",
            "overrides": "overrides",
        },
    )
    class DisplayContentProperty:
        def __init__(
            self,
            *,
            api_url: typing.Optional[builtins.str] = None,
            body: typing.Optional[builtins.str] = None,
            none: typing.Any = None,
            operation_name: typing.Optional[builtins.str] = None,
            overrides: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductApiPage.DisplayContentOverridesProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Three-mode content: write with either Overrides or None;

            the service populates ApiUrl, OperationName and Body on Read.

            :param api_url: Service-rendered API URL. Read-only.
            :param body: Service-rendered documentation body. Read-only.
            :param none: Marker selecting the default service-rendered content with no overrides.
            :param operation_name: Service-rendered operation name. Read-only.
            :param overrides: Customer-supplied overrides for the service-rendered API documentation.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                # none: Any
                
                display_content_property = apiportal.CfnProductApiPage.DisplayContentProperty(
                    api_url="apiUrl",
                    body="body",
                    none=none,
                    operation_name="operationName",
                    overrides=apiportal.CfnProductApiPage.DisplayContentOverridesProperty(
                        api_url="apiUrl",
                        body="body",
                        operation_name="operationName"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__40d788cf977464e8d603450c3cbf4deca9c2907d355493601c4e8e73b52d655e)
                check_type(argname="argument api_url", value=api_url, expected_type=type_hints["api_url"])
                check_type(argname="argument body", value=body, expected_type=type_hints["body"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
                check_type(argname="argument operation_name", value=operation_name, expected_type=type_hints["operation_name"])
                check_type(argname="argument overrides", value=overrides, expected_type=type_hints["overrides"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if api_url is not None:
                self._values["api_url"] = api_url
            if body is not None:
                self._values["body"] = body
            if none is not None:
                self._values["none"] = none
            if operation_name is not None:
                self._values["operation_name"] = operation_name
            if overrides is not None:
                self._values["overrides"] = overrides

        @builtins.property
        def api_url(self) -> typing.Optional[builtins.str]:
            '''Service-rendered API URL.

            Read-only.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html#cfn-apiportal-productapipage-displaycontent-apiurl
            '''
            result = self._values.get("api_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def body(self) -> typing.Optional[builtins.str]:
            '''Service-rendered documentation body.

            Read-only.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html#cfn-apiportal-productapipage-displaycontent-body
            '''
            result = self._values.get("body")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def none(self) -> typing.Any:
            '''Marker selecting the default service-rendered content with no overrides.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html#cfn-apiportal-productapipage-displaycontent-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Any, result)

        @builtins.property
        def operation_name(self) -> typing.Optional[builtins.str]:
            '''Service-rendered operation name.

            Read-only.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html#cfn-apiportal-productapipage-displaycontent-operationname
            '''
            result = self._values.get("operation_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def overrides(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentOverridesProperty"]]:
            '''Customer-supplied overrides for the service-rendered API documentation.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-displaycontent.html#cfn-apiportal-productapipage-displaycontent-overrides
            '''
            result = self._values.get("overrides")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentOverridesProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DisplayContentProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage.IdentifierPartsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "method": "method",
            "path": "path",
            "resource_arn": "resourceArn",
        },
    )
    class IdentifierPartsProperty:
        def __init__(
            self,
            *,
            method: builtins.str,
            path: builtins.str,
            resource_arn: builtins.str,
        ) -> None:
            '''
            :param method: The HTTP method of the route.
            :param path: The route path within the source-service resource.
            :param resource_arn: ARN of the source-service resource (API Gateway RestApi+Stage, ALB, or CloudFront distribution).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-identifierparts.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                identifier_parts_property = apiportal.CfnProductApiPage.IdentifierPartsProperty(
                    method="method",
                    path="path",
                    resource_arn="resourceArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7d9229af3e73d622a8d524bbed7e1a5b37d00cb149c0ebef5d35082b4a91855f)
                check_type(argname="argument method", value=method, expected_type=type_hints["method"])
                check_type(argname="argument path", value=path, expected_type=type_hints["path"])
                check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "method": method,
                "path": path,
                "resource_arn": resource_arn,
            }

        @builtins.property
        def method(self) -> builtins.str:
            '''The HTTP method of the route.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-identifierparts.html#cfn-apiportal-productapipage-identifierparts-method
            '''
            result = self._values.get("method")
            assert result is not None, "Required property 'method' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def path(self) -> builtins.str:
            '''The route path within the source-service resource.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-identifierparts.html#cfn-apiportal-productapipage-identifierparts-path
            '''
            result = self._values.get("path")
            assert result is not None, "Required property 'path' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def resource_arn(self) -> builtins.str:
            '''ARN of the source-service resource (API Gateway RestApi+Stage, ALB, or CloudFront distribution).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-identifierparts.html#cfn-apiportal-productapipage-identifierparts-resourcearn
            '''
            result = self._values.get("resource_arn")
            assert result is not None, "Required property 'resource_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IdentifierPartsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPage.StatusExceptionProperty",
        jsii_struct_bases=[],
        name_mapping={"exception": "exception", "message": "message"},
    )
    class StatusExceptionProperty:
        def __init__(
            self,
            *,
            exception: typing.Optional[builtins.str] = None,
            message: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Reported when Status is FAILED.

            :param exception: 
            :param message: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-statusexception.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                status_exception_property = apiportal.CfnProductApiPage.StatusExceptionProperty(
                    exception="exception",
                    message="message"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3cccfb70cc9e3ad200867bae8442c9da77a8ac5c785a4d36e85b1461c7284e2c)
                check_type(argname="argument exception", value=exception, expected_type=type_hints["exception"])
                check_type(argname="argument message", value=message, expected_type=type_hints["message"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if exception is not None:
                self._values["exception"] = exception
            if message is not None:
                self._values["message"] = message

        @builtins.property
        def exception(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-statusexception.html#cfn-apiportal-productapipage-statusexception-exception
            '''
            result = self._values.get("exception")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def message(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productapipage-statusexception.html#cfn-apiportal-productapipage-statusexception-message
            '''
            result = self._values.get("message")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StatusExceptionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductApiPageProps",
    jsii_struct_bases=[],
    name_mapping={
        "product_id": "productId",
        "display_content": "displayContent",
        "managed_api_id": "managedApiId",
        "tags": "tags",
        "try_it_state": "tryItState",
    },
)
class CfnProductApiPageProps:
    def __init__(
        self,
        *,
        product_id: builtins.str,
        display_content: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductApiPage.DisplayContentProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        managed_api_id: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        try_it_state: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnProductApiPage``.

        :param product_id: The identifier of the parent Product.
        :param display_content: Three-mode content: write with either Overrides or None; the service populates ApiUrl, OperationName and Body on Read.
        :param managed_api_id: Identifier of the Managed API this page documents.
        :param tags: The tags associated with the product API page.
        :param try_it_state: Whether the interactive TryIt UI is enabled for this API.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            # none: Any
            
            cfn_product_api_page_props = apiportal.CfnProductApiPageProps(
                product_id="productId",
            
                # the properties below are optional
                display_content=apiportal.CfnProductApiPage.DisplayContentProperty(
                    api_url="apiUrl",
                    body="body",
                    none=none,
                    operation_name="operationName",
                    overrides=apiportal.CfnProductApiPage.DisplayContentOverridesProperty(
                        api_url="apiUrl",
                        body="body",
                        operation_name="operationName"
                    )
                ),
                managed_api_id="managedApiId",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                try_it_state="tryItState"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__162bf1403a6a7ea88ef934762504e379aca6feaf9a2878c2f75af478953bbbcc)
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
            check_type(argname="argument display_content", value=display_content, expected_type=type_hints["display_content"])
            check_type(argname="argument managed_api_id", value=managed_api_id, expected_type=type_hints["managed_api_id"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument try_it_state", value=try_it_state, expected_type=type_hints["try_it_state"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_id": product_id,
        }
        if display_content is not None:
            self._values["display_content"] = display_content
        if managed_api_id is not None:
            self._values["managed_api_id"] = managed_api_id
        if tags is not None:
            self._values["tags"] = tags
        if try_it_state is not None:
            self._values["try_it_state"] = try_it_state

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html#cfn-apiportal-productapipage-productid
        '''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def display_content(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentProperty"]]:
        '''Three-mode content: write with either Overrides or None;

        the service populates ApiUrl, OperationName and Body on Read.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html#cfn-apiportal-productapipage-displaycontent
        '''
        result = self._values.get("display_content")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductApiPage.DisplayContentProperty"]], result)

    @builtins.property
    def managed_api_id(self) -> typing.Optional[builtins.str]:
        '''Identifier of the Managed API this page documents.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html#cfn-apiportal-productapipage-managedapiid
        '''
        result = self._values.get("managed_api_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product API page.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html#cfn-apiportal-productapipage-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def try_it_state(self) -> typing.Optional[builtins.str]:
        '''Whether the interactive TryIt UI is enabled for this API.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productapipage.html#cfn-apiportal-productapipage-tryitstate
        '''
        result = self._values.get("try_it_state")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductApiPageProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductDisplayOrderRef)
class CfnProductDisplayOrder(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductDisplayOrder",
):
    '''Resource Type definition for AWS::APIPortal::ProductDisplayOrder.

    Singleton sub-property of an AWS::APIPortal::Product capturing its display layout (overview page, top-level ProductPage ordering, and sectioned ProductApiPage arrangement).

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html
    :cloudformationResource: AWS::APIPortal::ProductDisplayOrder
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_product_display_order = apiportal.CfnProductDisplayOrder(self, "MyCfnProductDisplayOrder",
            product_id="productId",
        
            # the properties below are optional
            contents=[apiportal.CfnProductDisplayOrder.SectionProperty(
                product_api_page_arns=["productApiPageArns"],
                section_name="sectionName"
            )],
            overview_page_arn="overviewPageArn",
            product_page_arns=["productPageArns"]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        product_id: builtins.str,
        contents: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductDisplayOrder.SectionProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        overview_page_arn: typing.Optional[builtins.str] = None,
        product_page_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ProductDisplayOrder``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param product_id: The identifier of the parent Product. Singleton key for this CFN type.
        :param contents: Sectioned arrangement of ProductApiPage ARNs.
        :param overview_page_arn: ARN of the ProductPage rendered as the overview/landing page.
        :param product_page_arns: Top-level ProductPage ARNs in display order.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fe71a684cf63f73f4533a6d318a53190395383dd461fadaeea2dfb1db0223c8e)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductDisplayOrderProps(
            product_id=product_id,
            contents=contents,
            overview_page_arn=overview_page_arn,
            product_page_arns=product_page_arns,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnProductDisplayOrder")
    @builtins.classmethod
    def is_cfn_product_display_order(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProductDisplayOrder.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__58d0941b6b2318d81aa6227e04d5953e89562354d8f70c8a075b71e3b5a7565e)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProductDisplayOrder", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b5ccf951dee4473af8aee887ccf266afce0182a42ce26f60729576e12f7d16ab)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__514823579e07a81607105e8b32a2603d755e9b0b9eaf79117d7339063458832e)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productDisplayOrderRef")
    def product_display_order_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.ProductDisplayOrderReference":
        '''A reference to a ProductDisplayOrder resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductDisplayOrderReference", jsii.get(self, "productDisplayOrderRef"))

    @builtins.property
    @jsii.member(jsii_name="productId")
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.'''
        return typing.cast(builtins.str, jsii.get(self, "productId"))

    @product_id.setter
    def product_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ca085bc5239ab95ef840186bd6ef4c70e0692b0bffbfcf1dbb3984c6c89780c6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productId", value)

    @builtins.property
    @jsii.member(jsii_name="contents")
    def contents(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductDisplayOrder.SectionProperty"]]]]:
        '''Sectioned arrangement of ProductApiPage ARNs.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductDisplayOrder.SectionProperty"]]]], jsii.get(self, "contents"))

    @contents.setter
    def contents(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductDisplayOrder.SectionProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__01d754957cc96b28b73e6e45ea24128fd78a73d4343f0bfe74221f790ea11c92)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "contents", value)

    @builtins.property
    @jsii.member(jsii_name="overviewPageArn")
    def overview_page_arn(self) -> typing.Optional[builtins.str]:
        '''ARN of the ProductPage rendered as the overview/landing page.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "overviewPageArn"))

    @overview_page_arn.setter
    def overview_page_arn(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8c424300706f074a72525f5592954de0482451b1a1df29c3f45fa8de70ae1cd2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "overviewPageArn", value)

    @builtins.property
    @jsii.member(jsii_name="productPageArns")
    def product_page_arns(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Top-level ProductPage ARNs in display order.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "productPageArns"))

    @product_page_arns.setter
    def product_page_arns(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__63550320074370315622fb46d77d9f88f114a0ba0fb8457b323ae3bf26cbdef6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productPageArns", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductDisplayOrder.SectionProperty",
        jsii_struct_bases=[],
        name_mapping={
            "product_api_page_arns": "productApiPageArns",
            "section_name": "sectionName",
        },
    )
    class SectionProperty:
        def __init__(
            self,
            *,
            product_api_page_arns: typing.Sequence[builtins.str],
            section_name: builtins.str,
        ) -> None:
            '''A named grouping of ProductApiPage ARNs inside DisplayOrder.Contents. To represent a labeled placeholder section without endpoints, supply an empty ProductApiPageArns list.

            :param product_api_page_arns: Ordered ProductApiPage ARNs shown under this section. Required; use an empty list for a placeholder section.
            :param section_name: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productdisplayorder-section.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                section_property = apiportal.CfnProductDisplayOrder.SectionProperty(
                    product_api_page_arns=["productApiPageArns"],
                    section_name="sectionName"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a31b34de6f797b671f744332941eeb8b751e367671698e8262b134f767e4f8ca)
                check_type(argname="argument product_api_page_arns", value=product_api_page_arns, expected_type=type_hints["product_api_page_arns"])
                check_type(argname="argument section_name", value=section_name, expected_type=type_hints["section_name"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "product_api_page_arns": product_api_page_arns,
                "section_name": section_name,
            }

        @builtins.property
        def product_api_page_arns(self) -> typing.List[builtins.str]:
            '''Ordered ProductApiPage ARNs shown under this section.

            Required; use an empty list for a placeholder section.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productdisplayorder-section.html#cfn-apiportal-productdisplayorder-section-productapipagearns
            '''
            result = self._values.get("product_api_page_arns")
            assert result is not None, "Required property 'product_api_page_arns' is missing"
            return typing.cast(typing.List[builtins.str], result)

        @builtins.property
        def section_name(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productdisplayorder-section.html#cfn-apiportal-productdisplayorder-section-sectionname
            '''
            result = self._values.get("section_name")
            assert result is not None, "Required property 'section_name' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SectionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductDisplayOrderProps",
    jsii_struct_bases=[],
    name_mapping={
        "product_id": "productId",
        "contents": "contents",
        "overview_page_arn": "overviewPageArn",
        "product_page_arns": "productPageArns",
    },
)
class CfnProductDisplayOrderProps:
    def __init__(
        self,
        *,
        product_id: builtins.str,
        contents: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductDisplayOrder.SectionProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        overview_page_arn: typing.Optional[builtins.str] = None,
        product_page_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProductDisplayOrder``.

        :param product_id: The identifier of the parent Product. Singleton key for this CFN type.
        :param contents: Sectioned arrangement of ProductApiPage ARNs.
        :param overview_page_arn: ARN of the ProductPage rendered as the overview/landing page.
        :param product_page_arns: Top-level ProductPage ARNs in display order.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_product_display_order_props = apiportal.CfnProductDisplayOrderProps(
                product_id="productId",
            
                # the properties below are optional
                contents=[apiportal.CfnProductDisplayOrder.SectionProperty(
                    product_api_page_arns=["productApiPageArns"],
                    section_name="sectionName"
                )],
                overview_page_arn="overviewPageArn",
                product_page_arns=["productPageArns"]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__99f4943b67ecfe9a51bd780d796538b00bd7eef44af5219465dc74556df49a5e)
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
            check_type(argname="argument contents", value=contents, expected_type=type_hints["contents"])
            check_type(argname="argument overview_page_arn", value=overview_page_arn, expected_type=type_hints["overview_page_arn"])
            check_type(argname="argument product_page_arns", value=product_page_arns, expected_type=type_hints["product_page_arns"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "product_id": product_id,
        }
        if contents is not None:
            self._values["contents"] = contents
        if overview_page_arn is not None:
            self._values["overview_page_arn"] = overview_page_arn
        if product_page_arns is not None:
            self._values["product_page_arns"] = product_page_arns

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.

        Singleton key for this CFN type.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html#cfn-apiportal-productdisplayorder-productid
        '''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def contents(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductDisplayOrder.SectionProperty"]]]]:
        '''Sectioned arrangement of ProductApiPage ARNs.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html#cfn-apiportal-productdisplayorder-contents
        '''
        result = self._values.get("contents")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductDisplayOrder.SectionProperty"]]]], result)

    @builtins.property
    def overview_page_arn(self) -> typing.Optional[builtins.str]:
        '''ARN of the ProductPage rendered as the overview/landing page.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html#cfn-apiportal-productdisplayorder-overviewpagearn
        '''
        result = self._values.get("overview_page_arn")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def product_page_arns(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Top-level ProductPage ARNs in display order.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productdisplayorder.html#cfn-apiportal-productdisplayorder-productpagearns
        '''
        result = self._values.get("product_page_arns")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductDisplayOrderProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductManagedApiAssociationRef)
class CfnProductManagedApiAssociation(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductManagedApiAssociation",
):
    '''Resource Type definition for AWS::APIPortal::ProductManagedApiAssociation.

    Associates a set of AWS::APIPortal::ManagedApi resources with an AWS::APIPortal::Product. The resource owns all of the product's Managed API associations.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productmanagedapiassociation.html
    :cloudformationResource: AWS::APIPortal::ProductManagedApiAssociation
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_product_managed_api_association = apiportal.CfnProductManagedApiAssociation(self, "MyCfnProductManagedApiAssociation",
            managed_api_ids=["managedApiIds"],
            product_id="productId"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        managed_api_ids: typing.Sequence[builtins.str],
        product_id: builtins.str,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ProductManagedApiAssociation``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param managed_api_ids: The identifiers of the Managed APIs to associate with the product.
        :param product_id: The identifier of the product. The product must use CUSTOM API selection.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2f90ca05a9f0895bb6fc17dbf973332fd1927d123f6c054be5973a9559ed6069)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductManagedApiAssociationProps(
            managed_api_ids=managed_api_ids, product_id=product_id
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnProductManagedApiAssociation")
    @builtins.classmethod
    def is_cfn_product_managed_api_association(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProductManagedApiAssociation.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__477ce7b2eb1e8aebe20cb9dd8f3fb406570d04d8a4aa50c6b9b6fcdbcc81efb6)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProductManagedApiAssociation", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bbdfc30be664a2f15dc1089da2c28da9286778ffb533c0902221ae0fc6c94a55)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f30ae5546a7e6e221ed79de2093a076650ec91d1e26c6526fbc9f8e851c052c6)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productManagedApiAssociationRef")
    def product_managed_api_association_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.ProductManagedApiAssociationReference":
        '''A reference to a ProductManagedApiAssociation resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductManagedApiAssociationReference", jsii.get(self, "productManagedApiAssociationRef"))

    @builtins.property
    @jsii.member(jsii_name="managedApiIds")
    def managed_api_ids(self) -> typing.List[builtins.str]:
        '''The identifiers of the Managed APIs to associate with the product.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "managedApiIds"))

    @managed_api_ids.setter
    def managed_api_ids(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9086be567e2c2b2cf68d342a786e324d2ec47059439462e6f6826c508a53ea60)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "managedApiIds", value)

    @builtins.property
    @jsii.member(jsii_name="productId")
    def product_id(self) -> builtins.str:
        '''The identifier of the product.'''
        return typing.cast(builtins.str, jsii.get(self, "productId"))

    @product_id.setter
    def product_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ed56f493df80ac4e827eb4f1698957ab4ceb5f53621b880b1b052656d6b644b0)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productId", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductManagedApiAssociationProps",
    jsii_struct_bases=[],
    name_mapping={"managed_api_ids": "managedApiIds", "product_id": "productId"},
)
class CfnProductManagedApiAssociationProps:
    def __init__(
        self,
        *,
        managed_api_ids: typing.Sequence[builtins.str],
        product_id: builtins.str,
    ) -> None:
        '''Properties for defining a ``CfnProductManagedApiAssociation``.

        :param managed_api_ids: The identifiers of the Managed APIs to associate with the product.
        :param product_id: The identifier of the product. The product must use CUSTOM API selection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productmanagedapiassociation.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_product_managed_api_association_props = apiportal.CfnProductManagedApiAssociationProps(
                managed_api_ids=["managedApiIds"],
                product_id="productId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d5804c9000f7326eb39b85bf54791bc59255af69ddfe95601e073fd4688d1bd9)
            check_type(argname="argument managed_api_ids", value=managed_api_ids, expected_type=type_hints["managed_api_ids"])
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "managed_api_ids": managed_api_ids,
            "product_id": product_id,
        }

    @builtins.property
    def managed_api_ids(self) -> typing.List[builtins.str]:
        '''The identifiers of the Managed APIs to associate with the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productmanagedapiassociation.html#cfn-apiportal-productmanagedapiassociation-managedapiids
        '''
        result = self._values.get("managed_api_ids")
        assert result is not None, "Required property 'managed_api_ids' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The identifier of the product.

        The product must use CUSTOM API selection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productmanagedapiassociation.html#cfn-apiportal-productmanagedapiassociation-productid
        '''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductManagedApiAssociationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductPageRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProductPage(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductPage",
):
    '''Resource Type definition for AWS::APIPortal::ProductPage.

    A free-form documentation page within an AWS::APIPortal::Product.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productpage.html
    :cloudformationResource: AWS::APIPortal::ProductPage
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_product_page = apiportal.CfnProductPage(self, "MyCfnProductPage",
            display_content=apiportal.CfnProductPage.DisplayContentProperty(
                body="body",
                title="title"
            ),
            product_id="productId",
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        display_content: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductPage.DisplayContentProperty", typing.Dict[builtins.str, typing.Any]]],
        product_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ProductPage``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param display_content: The displayed content of the product page.
        :param product_id: The identifier of the parent Product.
        :param tags: The tags associated with the product page.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d12127e537817549ed0ce5c305731d7c7db4aa7af73ff7c8ace2b40ce1af509b)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductPageProps(
            display_content=display_content, product_id=product_id, tags=tags
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProductPage")
    @builtins.classmethod
    def arn_for_product_page(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IProductPageRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b50d9db8adaa4abbda0e4beeca70740eb1fe49385f70e9d668d5d28abd89d1ec)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProductPage", [resource]))

    @jsii.member(jsii_name="isCfnProductPage")
    @builtins.classmethod
    def is_cfn_product_page(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProductPage.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4ac2da6afc964d061a45ce9481f1ea2dfdc681e95eea62072a76fc3d1548a87a)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProductPage", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__26390969869181cd8af1d98b05348ad98b2ed06c6080170ef03ab46b0cf44fb6)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0cefd04af5734fbbfd0392b94ee2a1f148026868afc7f3a6f01eeffe5c8389bb)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrProductPageArn")
    def attr_product_page_arn(self) -> builtins.str:
        '''The ARN of the product page.

        :cloudformationAttribute: ProductPageArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductPageArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductPageId")
    def attr_product_page_id(self) -> builtins.str:
        '''The product page identifier.

        :cloudformationAttribute: ProductPageId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductPageId"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the product page was last modified.

        :cloudformationAttribute: UpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productPageRef")
    def product_page_ref(self) -> "_aws_apiportal_7ab8fb93.ProductPageReference":
        '''A reference to a ProductPage resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductPageReference", jsii.get(self, "productPageRef"))

    @builtins.property
    @jsii.member(jsii_name="displayContent")
    def display_content(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductPage.DisplayContentProperty"]:
        '''The displayed content of the product page.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductPage.DisplayContentProperty"], jsii.get(self, "displayContent"))

    @display_content.setter
    def display_content(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductPage.DisplayContentProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__77f786e1a6e2cc1781308855062d9b989cc9aecfa26031328e0226ebec067feb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayContent", value)

    @builtins.property
    @jsii.member(jsii_name="productId")
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.'''
        return typing.cast(builtins.str, jsii.get(self, "productId"))

    @product_id.setter
    def product_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b6dd3f78a6c8aa05f6e0d6ec08ad79936839c0186ec4c673e7c7fb85e1d46736)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productId", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product page.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8e66eb892cee0c8c54dd641561070af7f23c82416021f6fb07739c80ef3f90af)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_apiportal.CfnProductPage.DisplayContentProperty",
        jsii_struct_bases=[],
        name_mapping={"body": "body", "title": "title"},
    )
    class DisplayContentProperty:
        def __init__(self, *, body: builtins.str, title: builtins.str) -> None:
            '''The displayed content of the product page.

            :param body: Markdown-formatted body of the product page.
            :param title: The title of the product page.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productpage-displaycontent.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_apiportal as apiportal
                
                display_content_property = apiportal.CfnProductPage.DisplayContentProperty(
                    body="body",
                    title="title"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__56c9dfd2493b31886588f0ef2a5fcad509fcd3587d7aa90d207ceb051a45ad89)
                check_type(argname="argument body", value=body, expected_type=type_hints["body"])
                check_type(argname="argument title", value=title, expected_type=type_hints["title"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "body": body,
                "title": title,
            }

        @builtins.property
        def body(self) -> builtins.str:
            '''Markdown-formatted body of the product page.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productpage-displaycontent.html#cfn-apiportal-productpage-displaycontent-body
            '''
            result = self._values.get("body")
            assert result is not None, "Required property 'body' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def title(self) -> builtins.str:
            '''The title of the product page.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apiportal-productpage-displaycontent.html#cfn-apiportal-productpage-displaycontent-title
            '''
            result = self._values.get("title")
            assert result is not None, "Required property 'title' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DisplayContentProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductPageProps",
    jsii_struct_bases=[],
    name_mapping={
        "display_content": "displayContent",
        "product_id": "productId",
        "tags": "tags",
    },
)
class CfnProductPageProps:
    def __init__(
        self,
        *,
        display_content: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProductPage.DisplayContentProperty", typing.Dict[builtins.str, typing.Any]]],
        product_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProductPage``.

        :param display_content: The displayed content of the product page.
        :param product_id: The identifier of the parent Product.
        :param tags: The tags associated with the product page.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productpage.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_product_page_props = apiportal.CfnProductPageProps(
                display_content=apiportal.CfnProductPage.DisplayContentProperty(
                    body="body",
                    title="title"
                ),
                product_id="productId",
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a0a6dcbbfebbe35de886e81217153bdcb0f3b70dc0d88c0ecf95709f7db76e3f)
            check_type(argname="argument display_content", value=display_content, expected_type=type_hints["display_content"])
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "display_content": display_content,
            "product_id": product_id,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def display_content(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductPage.DisplayContentProperty"]:
        '''The displayed content of the product page.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productpage.html#cfn-apiportal-productpage-displaycontent
        '''
        result = self._values.get("display_content")
        assert result is not None, "Required property 'display_content' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProductPage.DisplayContentProperty"], result)

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productpage.html#cfn-apiportal-productpage-productid
        '''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product page.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productpage.html#cfn-apiportal-productpage-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductPageProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductProps",
    jsii_struct_bases=[],
    name_mapping={
        "display_name": "displayName",
        "api_selection_configuration": "apiSelectionConfiguration",
        "description": "description",
        "tags": "tags",
    },
)
class CfnProductProps:
    def __init__(
        self,
        *,
        display_name: builtins.str,
        api_selection_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProduct.ApiSelectionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        description: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProduct``.

        :param display_name: The display name of the product.
        :param api_selection_configuration: Configuration controlling how APIs are selected for the product.
        :param description: A description of the product.
        :param tags: The tags associated with the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_product_props = apiportal.CfnProductProps(
                display_name="displayName",
            
                # the properties below are optional
                api_selection_configuration=apiportal.CfnProduct.ApiSelectionConfigurationProperty(
                    api_selection_mode="apiSelectionMode",
            
                    # the properties below are optional
                    rule_filters=[apiportal.CfnProduct.RuleFilterProperty(
                        key="key",
                        values=["values"]
                    )]
                ),
                description="description",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e842bd003e399f37a39d24d7a186077fe85c601dbc88660cff7c162d72f01343)
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument api_selection_configuration", value=api_selection_configuration, expected_type=type_hints["api_selection_configuration"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "display_name": display_name,
        }
        if api_selection_configuration is not None:
            self._values["api_selection_configuration"] = api_selection_configuration
        if description is not None:
            self._values["description"] = description
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def display_name(self) -> builtins.str:
        '''The display name of the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html#cfn-apiportal-product-displayname
        '''
        result = self._values.get("display_name")
        assert result is not None, "Required property 'display_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def api_selection_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.ApiSelectionConfigurationProperty"]]:
        '''Configuration controlling how APIs are selected for the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html#cfn-apiportal-product-apiselectionconfiguration
        '''
        result = self._values.get("api_selection_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProduct.ApiSelectionConfigurationProperty"]], result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html#cfn-apiportal-product-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-product.html#cfn-apiportal-product-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_apiportal_7ab8fb93.IProductSharingPolicyRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProductSharingPolicy(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductSharingPolicy",
):
    '''Resource Type definition for AWS::APIPortal::ProductSharingPolicy.

    Singleton sub-property of an AWS::APIPortal::Product capturing the resource-based sharing policy attached via RAM.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productsharingpolicy.html
    :cloudformationResource: AWS::APIPortal::ProductSharingPolicy
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_apiportal as apiportal
        
        cfn_product_sharing_policy = apiportal.CfnProductSharingPolicy(self, "MyCfnProductSharingPolicy",
            policy_document="policyDocument",
            product_id="productId",
        
            # the properties below are optional
            tags=[CfnTag(
                key="key",
                value="value"
            )]
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        policy_document: builtins.str,
        product_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::APIPortal::ProductSharingPolicy``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param policy_document: JSON IAM-style resource-based policy document. Size limit raised to 409,600 chars per RAM's recommended public-policy onboarding guidance.
        :param product_id: The identifier of the parent Product. Singleton key for this CFN type.
        :param tags: The tags associated with the product sharing policy.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6fbd1f49780d7527ce6b2a94bce9555d19aca6383fa625d5ec9a4f353ee481aa)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProductSharingPolicyProps(
            policy_document=policy_document, product_id=product_id, tags=tags
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProductSharingPolicy")
    @builtins.classmethod
    def arn_for_product_sharing_policy(
        cls,
        resource: "_aws_apiportal_7ab8fb93.IProductSharingPolicyRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c9508e76e6170600229ecdbbd36a14b6dfbc4e079c2f905c77f0dee95d2a2d7a)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProductSharingPolicy", [resource]))

    @jsii.member(jsii_name="fromProductId")
    @builtins.classmethod
    def from_product_id(
        cls,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        product_id: builtins.str,
    ) -> "_aws_apiportal_7ab8fb93.IProductSharingPolicyRef":
        '''Creates a new IProductSharingPolicyRef from a productId.

        :param scope: -
        :param id: -
        :param product_id: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__12b8bff7cace461d13710da13ffba592e979b95b9d5fab29a47eb057d45bda86)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
        return typing.cast("_aws_apiportal_7ab8fb93.IProductSharingPolicyRef", jsii.sinvoke(cls, "fromProductId", [scope, id, product_id]))

    @jsii.member(jsii_name="isCfnProductSharingPolicy")
    @builtins.classmethod
    def is_cfn_product_sharing_policy(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProductSharingPolicy.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cefa3fe5808e8d44012691d65959ffec44345a3fbb06603143f89db6462423ff)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProductSharingPolicy", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d325784a3738ea4dfdd06d95d40b4705cd6949cdd7443cbb77f3265068eceb90)
            check_type(argname="argument inspector", value=inspector, expected_type=type_hints["inspector"])
        return typing.cast(None, jsii.invoke(self, "inspect", [inspector]))

    @jsii.member(jsii_name="renderProperties")
    def _render_properties(
        self,
        props: typing.Mapping[builtins.str, typing.Any],
    ) -> typing.Mapping[builtins.str, typing.Any]:
        '''
        :param props: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__82939d1ccda7a2506ed2375022a53baefd5fb3c1e9ac2e4c2352ff79067d0d4d)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="cdkTagManager")
    def cdk_tag_manager(self) -> "_aws_cdk_0cae9daa.TagManager":
        '''Tag Manager which manages the tags for this resource.'''
        return typing.cast("_aws_cdk_0cae9daa.TagManager", jsii.get(self, "cdkTagManager"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="productSharingPolicyRef")
    def product_sharing_policy_ref(
        self,
    ) -> "_aws_apiportal_7ab8fb93.ProductSharingPolicyReference":
        '''A reference to a ProductSharingPolicy resource.'''
        return typing.cast("_aws_apiportal_7ab8fb93.ProductSharingPolicyReference", jsii.get(self, "productSharingPolicyRef"))

    @builtins.property
    @jsii.member(jsii_name="policyDocument")
    def policy_document(self) -> builtins.str:
        '''JSON IAM-style resource-based policy document.'''
        return typing.cast(builtins.str, jsii.get(self, "policyDocument"))

    @policy_document.setter
    def policy_document(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0dafd27ee09c3ed0c74aeaa6cfe782ac28fcdfb3e32b5fc3fdd477b756303683)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "policyDocument", value)

    @builtins.property
    @jsii.member(jsii_name="productId")
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.'''
        return typing.cast(builtins.str, jsii.get(self, "productId"))

    @product_id.setter
    def product_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__29846bc97c85ce184ce96763c3eb720608cc39b5fdc03a8d8f5c57ec2dca272c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productId", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product sharing policy.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0602ec07edb9217bc3e65ebe516f45ee5f3bdcd727366f32c397df142df9051e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_apiportal.CfnProductSharingPolicyProps",
    jsii_struct_bases=[],
    name_mapping={
        "policy_document": "policyDocument",
        "product_id": "productId",
        "tags": "tags",
    },
)
class CfnProductSharingPolicyProps:
    def __init__(
        self,
        *,
        policy_document: builtins.str,
        product_id: builtins.str,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProductSharingPolicy``.

        :param policy_document: JSON IAM-style resource-based policy document. Size limit raised to 409,600 chars per RAM's recommended public-policy onboarding guidance.
        :param product_id: The identifier of the parent Product. Singleton key for this CFN type.
        :param tags: The tags associated with the product sharing policy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productsharingpolicy.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_apiportal as apiportal
            
            cfn_product_sharing_policy_props = apiportal.CfnProductSharingPolicyProps(
                policy_document="policyDocument",
                product_id="productId",
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5df6a51ed6ae66b6db0cb2e901fe454823242a7d613123aa2264419c3946d8ce)
            check_type(argname="argument policy_document", value=policy_document, expected_type=type_hints["policy_document"])
            check_type(argname="argument product_id", value=product_id, expected_type=type_hints["product_id"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "policy_document": policy_document,
            "product_id": product_id,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def policy_document(self) -> builtins.str:
        '''JSON IAM-style resource-based policy document.

        Size limit raised to 409,600 chars per RAM's recommended public-policy onboarding guidance.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productsharingpolicy.html#cfn-apiportal-productsharingpolicy-policydocument
        '''
        result = self._values.get("policy_document")
        assert result is not None, "Required property 'policy_document' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def product_id(self) -> builtins.str:
        '''The identifier of the parent Product.

        Singleton key for this CFN type.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productsharingpolicy.html#cfn-apiportal-productsharingpolicy-productid
        '''
        result = self._values.get("product_id")
        assert result is not None, "Required property 'product_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the product sharing policy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apiportal-productsharingpolicy.html#cfn-apiportal-productsharingpolicy-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProductSharingPolicyProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnDiscoveryConfiguration",
    "CfnDiscoveryConfigurationProps",
    "CfnDiscoveryEnablement",
    "CfnDiscoveryEnablementProps",
    "CfnManagedApi",
    "CfnManagedApiProps",
    "CfnOrganizationDiscoveryConfiguration",
    "CfnOrganizationDiscoveryConfigurationProps",
    "CfnPortal",
    "CfnPortalProps",
    "CfnPortalPublication",
    "CfnPortalPublicationProps",
    "CfnProduct",
    "CfnProductApiPage",
    "CfnProductApiPageProps",
    "CfnProductDisplayOrder",
    "CfnProductDisplayOrderProps",
    "CfnProductManagedApiAssociation",
    "CfnProductManagedApiAssociationProps",
    "CfnProductPage",
    "CfnProductPageProps",
    "CfnProductProps",
    "CfnProductSharingPolicy",
    "CfnProductSharingPolicyProps",
]

publication.publish()

def _typecheckingstub__c06221c72483309841b00d7883acbf4c825f02efd74ef084f5b9efd0ac811ce5(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    discovery_sources: typing.Sequence[builtins.str],
    discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
    excluded_resources: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c5a2ff20971d2c2690a2f44691b76759832f658f9f9d24742b86221f181d11df(
    resource: _aws_apiportal_7ab8fb93.IDiscoveryConfigurationRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c43eaad1f93b276d0cbecc17ad303c23a3b7e1a86edecd996c2fa3d87af6721d(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__757ab7564f3df96d442772a04980c49ea32cf84c68ecf18091985e2e32798231(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a61003a8071026baa808e48f32c22506b6dfd99cca3c6642958a17a5f15da65e(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6cddfe668e02f16a4b0351c528802691189ea697ee58b9a28c8e49ad01682f34(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__98de76db6d36ebc870f98c6ce01404dac295a3f9d53d7d8e1f0e546686c6f2b5(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c6056a6b71370cc59839055a03876d92015b466b0c3e158c9f6d52d734386cd7(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3b7abeac4b725e915aae2f22546df3a1df1711225c2bb233775653c4a5c0c5db(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2863f6bb485f3f51f75fa42ad746a038d05fc419846e695f7b7cc38917a516b7(
    *,
    discovery_sources: typing.Sequence[builtins.str],
    discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
    excluded_resources: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e181564a8664a8e578d922fcc5dabdbaa26ac9e39c0241b92df816fd5700117e(
    scope: _constructs_77d1e7e8.Construct,
    id_: builtins.str,
    *,
    id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c44d077d8100cd3120d2d60964871a7b3a8422a6b0b44fbbf62ecb07c0dd5775(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c3c9cf88200c8cce31ccc5fabfc4856d360c41900ed15bb839777ff7b2e3546(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f2bbdd8b95024f7653300c2c924f44c278b16d121e81a1546672d8bd17f66fb4(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1420be77c348e35e02334764fd69fc6ba24ec5a139ee4d9db0e37239b3758727(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__093e58b70b3ff61da6a5bc06658b4041020ffbcbad12997d98a1667e185ae1cd(
    *,
    id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e91270b68703d78e67cadc25ed6a45e87664bb65b6dd5ecc7081f361bd81efc0(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    api_signature: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnManagedApi.ApiSignatureProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d3fabe356b5fe198b0f96398072232fbdb8c1b5de78411ec9d355db056bb1484(
    resource: _aws_apiportal_7ab8fb93.IManagedApiRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fd49c06962f190851b1014cdcc056d6d8d9be38861a2a7b8ffc1bd8db1f690f5(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0aa21462f89f5b51ca960d4d4e5cba57d1342f8ece280c090dafaf73bf83e7d2(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8e782a281955669e635b6c2bd69556c737faa0f9cd02e72839e953d5b87c8338(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4e5181ce764f2d585aaab77ca7da64fd3ea2b514674eb17c7ac0c354b897e49a(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnManagedApi.ApiSignatureProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__03f77ee38bc18b30bd0ae1236d253b7a8a9c404a4cc8444e74b76617905b802f(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f83b3f54bf67b324ec1d8b4943d03734ea5ef5fdd25478ad6cba9390b7b6c6e4(
    *,
    hostname: builtins.str,
    method: builtins.str,
    path: builtins.str,
    port: jsii.Number,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__90f2b3e0140c91ec07fb6a9b7cfb67e3789dbb86f459fed792326d6d13169ca7(
    *,
    api_signature: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnManagedApi.ApiSignatureProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7c3adb8ac6da22dd89ef2aafee685f51b49896a2dbec2a8a23183004039e2b80(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    discovery_sources: typing.Sequence[builtins.str],
    discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
    discovery_filters: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a5fc03c5c5bfba7637ba1f6359a71c5239cc9922e0866ca8d2e409b0364ed30c(
    resource: _aws_apiportal_7ab8fb93.IOrganizationDiscoveryConfigurationRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__981b638c9b22ba617536f1bff367408504b88e0e06fc69e508abaa4b6fa96d78(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e9114c86b54706449e2f75fde7e107bd203a8984e9f0eacb0803726838129ed5(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d412cf3dc76e7f811ceb1d31e64d9f10ae491021ea6d7bac07ccf62aab8069ff(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__89422e671d94b7f4284134cf86ad5f62378f060579d39849441773a61dd08f1a(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__adc4ba8ba1110d3c7da9c325b83c9b77fb2b6ed25bb305f2bb644c15fa9dab3f(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__795dee5c099075521ab76d1e8842d2676d5c0c9c4ec6232a4358d91f2d3bf62a(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__54d1766250b35a88dcc0ef143c55059763332f2aedfe6788049cb15632cf8f7d(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e998f24c7c72fee3cd7ea2954502a934a8561bec18a8ef8530bd371bc02dab7e(
    *,
    exclusion_filters: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOrganizationDiscoveryConfiguration.ExclusionFiltersProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    inclusion_filters: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOrganizationDiscoveryConfiguration.InclusionFiltersProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__accd96c80610e1baa47206cae917404271a63110d8d5e05fb93b45034969b2d2(
    *,
    account_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    resource_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bec01a369b33cb899c28a724ea6b28a60fa3f51f0437d791a3a41c83205df36b(
    *,
    account_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3992ed7cec8635fba376fa2ab85ad20a8bacaea6a8943073a48813ec385d8d0e(
    *,
    discovery_sources: typing.Sequence[builtins.str],
    discovery_features: typing.Optional[typing.Sequence[builtins.str]] = None,
    discovery_filters: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOrganizationDiscoveryConfiguration.DiscoveryFiltersProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2f7e2320949b6d2c9b7f5aec54b423f04c60dd57f335b56b4725d6699c0765de(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    authorization: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.AuthorizationProperty, typing.Dict[builtins.str, typing.Any]]],
    endpoint_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.EndpointConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    portal_content: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.PortalContentProperty, typing.Dict[builtins.str, typing.Any]]],
    included_product_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
    logo_uri: typing.Optional[builtins.str] = None,
    rum_app_monitor_name: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c2baf0446e81d9a5a72a241d3384cc6ce4a7e0e1bddbd9bc3bc735bcb802d77f(
    resource: _aws_apiportal_7ab8fb93.IPortalRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a83b5864a72b5f7e40d58c2b9a80b207c57ab5eadc0c103d75264d7097c2ee57(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3f756840835d166ad2b6cae28773afee6554b67bdd4d0cd9bd734049a5b25303(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f1c7f8a99b6e7ac9f4c52c2de5b2964a0d02bf569967b34aee1faf2765698437(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6ee75db68b451efb64a3909f2888e59c8ef8be0747b422247100158539852b20(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnPortal.AuthorizationProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d64c00c344778fb0f7d7df175b7a04f08bf465d9fd9fc31f79eddb3a127e441a(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnPortal.EndpointConfigurationProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__51a44ea5a1c60851c639d54af82482aa2290c527f9ef7f59fd976c26c63cd5ed(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnPortal.PortalContentProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8d8f7a9f52c8de034d844fb23f280361407594a631df0532732bce0f1e02088f(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__00532c9b9d751fd6f1a334335f60eb4ea7317967e8a3b394fab222037e465055(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__df9ebdbd9160837cd02435d4fc61e83b2157baebc7e609c25704e2f5a06a4ce1(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4d9d5b1cb404792b51dd7cdf4bcb4e122f6c3b0a37edfb9eee28faa31c321fde(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ae80749188e3b27fb63836a3dab2810f5b74e0a667cb1661a71097e967c43705(
    *,
    certificate_arn: builtins.str,
    domain_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__48d805bb5eaadcf13e3d2063ff4ea2e9763ca8592b89232799c53e9bdb6fe73e(
    *,
    cognito_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.CognitoConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    none: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0555c94fb7dd7519d83156917d1f6270f28bbab0777007ec9241fe80f370f5d1(
    *,
    authorization_config: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.AuthorizationConfigProperty, typing.Dict[builtins.str, typing.Any]]],
    fine_grained_access_control: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__29ec163a10d4ca279c593e312ae99dd3888b5d1631900e715f2ec245d455975f(
    *,
    app_client_id: builtins.str,
    user_pool_arn: builtins.str,
    user_pool_domain: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c517b5293b47211ff07766aa7320b019f8ca5e41cc3a591b0daebc062523cf5(
    *,
    accent_color: builtins.str,
    background_color: builtins.str,
    error_validation_color: builtins.str,
    header_color: builtins.str,
    navigation_color: builtins.str,
    text_color: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__192f648793302f656391f86070479d2682c7886c1df4a4d9ba5f827bfe78135d(
    *,
    acm_managed: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.ACMManagedProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    certificate_arn: typing.Optional[builtins.str] = None,
    domain_name: typing.Optional[builtins.str] = None,
    none: typing.Any = None,
    portal_default_domain_name: typing.Optional[builtins.str] = None,
    portal_domain_hosted_zone_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__19f9feea970f74afa6e591a5ada5d654c1f75751e7d391fba092770824deea42(
    *,
    display_name: builtins.str,
    theme: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.PortalThemeProperty, typing.Dict[builtins.str, typing.Any]]],
    description: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4f1400780a3e2eeb787d1afcb58fa8e14b6c64479c6ac1ff745fb0f702a1a76c(
    *,
    custom_colors: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.CustomColorsProperty, typing.Dict[builtins.str, typing.Any]]],
    logo_uploaded_at: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bf7b08253c7badd1e1cd1c6755b8a350ac18c28442863547538f641c6d3f10b8(
    *,
    exception: typing.Optional[builtins.str] = None,
    message: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__661c706bb9b8db3212fca06438c51a1f3f1fa44626b42ed86d2ca6272cc1457c(
    *,
    authorization: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.AuthorizationProperty, typing.Dict[builtins.str, typing.Any]]],
    endpoint_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.EndpointConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    portal_content: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnPortal.PortalContentProperty, typing.Dict[builtins.str, typing.Any]]],
    included_product_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
    logo_uri: typing.Optional[builtins.str] = None,
    rum_app_monitor_name: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ba130a725e508a701b267827914d857880b7e70f3c0864d7255274fd12b9333a(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    change_token: builtins.str,
    portal_arn: builtins.str,
    description: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b89f1e4295c362cd5b37dadc4523c70febd897ebf571b4bea0a9d6be4a190171(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b172401a8e56f072bcd3bb856c9682e053aa7552dbab9a7d568ff1aed0a8f64a(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__80c70be1cad155499a9a4074f4fb4e4a38d7e1b35b700ea0c9ca848659fc55f8(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d71cb8c5ffa65ff7de47852336312abac6b9d810d958d5975b39301cf9d2532b(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4203730bb9bc01dcb376483a2908bfb1809582f1b070a47da910930549e963db(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6fdc2f22ec8857e577c010fd313c87a20a941046b5b69ebe0f17b7df2ebfc57b(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d71959efbfc166de1e7b94505aed631861fcb5d226552e3ea9d694123af48397(
    *,
    change_token: builtins.str,
    portal_arn: builtins.str,
    description: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__13da94c4c993270d76064ca9b04090ca51e3b72a45841dee2c0b897dd2a6ea83(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    display_name: builtins.str,
    api_selection_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProduct.ApiSelectionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    description: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__29ac228361e3baae6ee83390157e975cdcb919d95feb0ffaff4527d24bbe7bb6(
    resource: _aws_apiportal_7ab8fb93.IProductRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__06b4731f8dcfb1d6ad02235eadb96e3d100bbb9c6eaa744ead3cc467e6d8e15f(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__85b64aaccaf82fe603acdc9ab7a9a1c2878b66a3a10e5c73b4fcce23d744b86e(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__230010c6b809bcb0bd361452161d9bf5485c220140b850c07731d3c7715faa51(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__37bc4fde253282e13f0732727dfa9a2eb0d54a4867106fad6460b91b367e84ab(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c1394f958d49c72ea793e9318e756c7db02b53fa81ed98f7a157bc205398d2a3(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProduct.ApiSelectionConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9a5ed643d4cf884bdef9e3cf2174267fb63a961efde824050b10163562542d2f(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__27334a6ed129394ee4d2a606508f3848109586b2d42cac9138db4bebadd1ff2b(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__573d73e0e998f0734c2a654069a881f18278bbbf8f8d374780b7a77a1f7d9013(
    *,
    api_selection_mode: builtins.str,
    rule_filters: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProduct.RuleFilterProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a4313600f29f60bad8b31890331de8f0ad89d8bc70375d1b6f90266bb995fbcf(
    *,
    key: builtins.str,
    values: typing.Sequence[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f001220cceab3105cc1e09e13a4cd468cf1f5244de6a5a2c95dcd030590ce143(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    product_id: builtins.str,
    display_content: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductApiPage.DisplayContentProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    managed_api_id: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    try_it_state: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ef6d38ae8a1862acae9a7dc6fd953770d0222c6915adfb6db6194cd3363667ca(
    resource: _aws_apiportal_7ab8fb93.IProductApiPageRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6d382c6a7f1676320525f12decd469371c6b8c25d4a00cac986edd29d07f5f9f(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a7f26b33fc7b2154fa92831f1f82f314d83faaa0453dd0a31fd868e055089d61(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__106155b13364d4e94ed87041fca15a6cc640cb02e7c05936819d596581cd1808(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__94713a165b27129fd64f6619c82a186d4d4cff6ed1fd06bfb010b7aeb2699483(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__675c34dbccd7675eb6a974fdbcf26cdf342b2ef564e53ca87a30804eab08abac(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProductApiPage.DisplayContentProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bcce57ed97a40164af4d34075492a2bd5b33ce83cc3ae70d93b139aae4da0b8e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d4fe7fcd0bc10de680bc84effb2d16b887a73a74ebde42956d0d2a839e03291e(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cef8814abf0d2941c469eff3be8486fdf45a892acf2315b0b49ad9d3e1bae92b(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__02bcb8736dd8590db5f45f94878e3306b603d3383e5375e78cedfa7844b57bf2(
    *,
    identifier_parts: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductApiPage.IdentifierPartsProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__200ed10722e63d68f99520823515714f7ee6d32ab1dc52ab174d46149dacb10e(
    *,
    api_url: typing.Optional[builtins.str] = None,
    body: typing.Optional[builtins.str] = None,
    operation_name: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__40d788cf977464e8d603450c3cbf4deca9c2907d355493601c4e8e73b52d655e(
    *,
    api_url: typing.Optional[builtins.str] = None,
    body: typing.Optional[builtins.str] = None,
    none: typing.Any = None,
    operation_name: typing.Optional[builtins.str] = None,
    overrides: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductApiPage.DisplayContentOverridesProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d9229af3e73d622a8d524bbed7e1a5b37d00cb149c0ebef5d35082b4a91855f(
    *,
    method: builtins.str,
    path: builtins.str,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3cccfb70cc9e3ad200867bae8442c9da77a8ac5c785a4d36e85b1461c7284e2c(
    *,
    exception: typing.Optional[builtins.str] = None,
    message: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__162bf1403a6a7ea88ef934762504e379aca6feaf9a2878c2f75af478953bbbcc(
    *,
    product_id: builtins.str,
    display_content: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductApiPage.DisplayContentProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    managed_api_id: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    try_it_state: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fe71a684cf63f73f4533a6d318a53190395383dd461fadaeea2dfb1db0223c8e(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    product_id: builtins.str,
    contents: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductDisplayOrder.SectionProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    overview_page_arn: typing.Optional[builtins.str] = None,
    product_page_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__58d0941b6b2318d81aa6227e04d5953e89562354d8f70c8a075b71e3b5a7565e(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b5ccf951dee4473af8aee887ccf266afce0182a42ce26f60729576e12f7d16ab(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__514823579e07a81607105e8b32a2603d755e9b0b9eaf79117d7339063458832e(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ca085bc5239ab95ef840186bd6ef4c70e0692b0bffbfcf1dbb3984c6c89780c6(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__01d754957cc96b28b73e6e45ea24128fd78a73d4343f0bfe74221f790ea11c92(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProductDisplayOrder.SectionProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8c424300706f074a72525f5592954de0482451b1a1df29c3f45fa8de70ae1cd2(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__63550320074370315622fb46d77d9f88f114a0ba0fb8457b323ae3bf26cbdef6(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a31b34de6f797b671f744332941eeb8b751e367671698e8262b134f767e4f8ca(
    *,
    product_api_page_arns: typing.Sequence[builtins.str],
    section_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__99f4943b67ecfe9a51bd780d796538b00bd7eef44af5219465dc74556df49a5e(
    *,
    product_id: builtins.str,
    contents: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductDisplayOrder.SectionProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    overview_page_arn: typing.Optional[builtins.str] = None,
    product_page_arns: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2f90ca05a9f0895bb6fc17dbf973332fd1927d123f6c054be5973a9559ed6069(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    managed_api_ids: typing.Sequence[builtins.str],
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__477ce7b2eb1e8aebe20cb9dd8f3fb406570d04d8a4aa50c6b9b6fcdbcc81efb6(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bbdfc30be664a2f15dc1089da2c28da9286778ffb533c0902221ae0fc6c94a55(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f30ae5546a7e6e221ed79de2093a076650ec91d1e26c6526fbc9f8e851c052c6(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9086be567e2c2b2cf68d342a786e324d2ec47059439462e6f6826c508a53ea60(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ed56f493df80ac4e827eb4f1698957ab4ceb5f53621b880b1b052656d6b644b0(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d5804c9000f7326eb39b85bf54791bc59255af69ddfe95601e073fd4688d1bd9(
    *,
    managed_api_ids: typing.Sequence[builtins.str],
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d12127e537817549ed0ce5c305731d7c7db4aa7af73ff7c8ace2b40ce1af509b(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    display_content: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductPage.DisplayContentProperty, typing.Dict[builtins.str, typing.Any]]],
    product_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b50d9db8adaa4abbda0e4beeca70740eb1fe49385f70e9d668d5d28abd89d1ec(
    resource: _aws_apiportal_7ab8fb93.IProductPageRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4ac2da6afc964d061a45ce9481f1ea2dfdc681e95eea62072a76fc3d1548a87a(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__26390969869181cd8af1d98b05348ad98b2ed06c6080170ef03ab46b0cf44fb6(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0cefd04af5734fbbfd0392b94ee2a1f148026868afc7f3a6f01eeffe5c8389bb(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__77f786e1a6e2cc1781308855062d9b989cc9aecfa26031328e0226ebec067feb(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProductPage.DisplayContentProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b6dd3f78a6c8aa05f6e0d6ec08ad79936839c0186ec4c673e7c7fb85e1d46736(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8e66eb892cee0c8c54dd641561070af7f23c82416021f6fb07739c80ef3f90af(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__56c9dfd2493b31886588f0ef2a5fcad509fcd3587d7aa90d207ceb051a45ad89(
    *,
    body: builtins.str,
    title: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a0a6dcbbfebbe35de886e81217153bdcb0f3b70dc0d88c0ecf95709f7db76e3f(
    *,
    display_content: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProductPage.DisplayContentProperty, typing.Dict[builtins.str, typing.Any]]],
    product_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e842bd003e399f37a39d24d7a186077fe85c601dbc88660cff7c162d72f01343(
    *,
    display_name: builtins.str,
    api_selection_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProduct.ApiSelectionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    description: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6fbd1f49780d7527ce6b2a94bce9555d19aca6383fa625d5ec9a4f353ee481aa(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    policy_document: builtins.str,
    product_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c9508e76e6170600229ecdbbd36a14b6dfbc4e079c2f905c77f0dee95d2a2d7a(
    resource: _aws_apiportal_7ab8fb93.IProductSharingPolicyRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__12b8bff7cace461d13710da13ffba592e979b95b9d5fab29a47eb057d45bda86(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    product_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cefa3fe5808e8d44012691d65959ffec44345a3fbb06603143f89db6462423ff(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d325784a3738ea4dfdd06d95d40b4705cd6949cdd7443cbb77f3265068eceb90(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__82939d1ccda7a2506ed2375022a53baefd5fb3c1e9ac2e4c2352ff79067d0d4d(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0dafd27ee09c3ed0c74aeaa6cfe782ac28fcdfb3e32b5fc3fdd477b756303683(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__29846bc97c85ce184ce96763c3eb720608cc39b5fdc03a8d8f5c57ec2dca272c(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0602ec07edb9217bc3e65ebe516f45ee5f3bdcd727366f32c397df142df9051e(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5df6a51ed6ae66b6db0cb2e901fe454823242a7d613123aa2264419c3946d8ce(
    *,
    policy_document: builtins.str,
    product_id: builtins.str,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
