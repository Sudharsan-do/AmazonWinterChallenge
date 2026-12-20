r'''
# AWS::CloudExtensions Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_cloudextensions as cloudextensions
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for CloudExtensions construct libraries](https://constructs.dev/search?q=cloudextensions)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::CloudExtensions resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_CloudExtensions.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::CloudExtensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_CloudExtensions.html).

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
    import aws_cdk.interfaces.aws_cloudextensions as _aws_cloudextensions_7884a39d
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_cloudextensions_7884a39d = _LazyImport("aws_cdk.interfaces.aws_cloudextensions")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_cloudextensions_7884a39d.IProfileRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProfile(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile",
):
    '''Resource Type definition for AWS::CloudExtensions::Profile.

    A Cloud Extensions profile that supplies defaults for the extensions entered in it.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html
    :cloudformationResource: AWS::CloudExtensions::Profile
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_cloudextensions as cloudextensions
        
        # runtime_credentials: Any
        
        cfn_profile = cloudextensions.CfnProfile(self, "MyCfnProfile",
            name="name",
        
            # the properties below are optional
            description="description",
            extension_defaults=cloudextensions.CfnProfile.ExtensionDefaultsProperty(
                execution_role="executionRole",
                interface_defaults=cloudextensions.CfnProfile.InterfaceDefaultsProperty(
                    http=cloudextensions.CfnProfile.HttpProperty(
                        authentication=cloudextensions.CfnProfile.AuthenticationProperty(
                            extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                                access_key_id="accessKeyId",
                                secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                                    literal="literal",
                                    reference="reference"
                                )
                            ),
                            none=False,
                            runtime_credentials=runtime_credentials
                        )
                    )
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
        name: builtins.str,
        description: typing.Optional[builtins.str] = None,
        extension_defaults: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.ExtensionDefaultsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::CloudExtensions::Profile``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param name: The profile name, unique in the account and Region.
        :param description: A human-readable description of the profile's purpose or target environment.
        :param extension_defaults: Defaults for the entries in this profile. An entry inherits each default it does not set.
        :param tags: Tags to assign to the profile.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ebeb550edff43ff41023f00192e462d4ef1ddf707ad84e77e40a595f6abe682c)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProfileProps(
            name=name,
            description=description,
            extension_defaults=extension_defaults,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProfile")
    @builtins.classmethod
    def arn_for_profile(
        cls,
        resource: "_aws_cloudextensions_7884a39d.IProfileRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__68bd412fa767aa9ab0ac69fc2e7d8d5d0c6b6fef29497788251307efe1b8bcd6)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProfile", [resource]))

    @jsii.member(jsii_name="isCfnProfile")
    @builtins.classmethod
    def is_cfn_profile(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProfile.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__62072a68238b62a8eb21031f2041158133fb01093ba5d8772ee37aeca371b6b9)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProfile", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cf8d82b4132ddde2a9de580891105b024d57e470989bbbc25b4c933c2f6e52b2)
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
            type_hints = cached_type_hints(_typecheckingstub__3df778b2c2540190adbe9ef0c03c446c1a69f6452c8ee21d5ffe60a6a9cb2044)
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
        '''The Amazon Resource Name (ARN) of the profile.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrEntryCount")
    def attr_entry_count(self) -> jsii.Number:
        '''The number of entries in the profile.

        :cloudformationAttribute: EntryCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrEntryCount"))

    @builtins.property
    @jsii.member(jsii_name="attrExtensionDefaultsInterfaceDefaultsHttpAuthenticationExtensionKeyAccessKeyId")
    def attr_extension_defaults_interface_defaults_http_authentication_extension_key_access_key_id(
        self,
    ) -> builtins.str:
        '''The service-generated access key id.

        :cloudformationAttribute: ExtensionDefaults.InterfaceDefaults.Http.Authentication.ExtensionKey.AccessKeyId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrExtensionDefaultsInterfaceDefaultsHttpAuthenticationExtensionKeyAccessKeyId"))

    @builtins.property
    @jsii.member(jsii_name="attrId")
    def attr_id(self) -> builtins.str:
        '''The service-generated profile identifier.

        :cloudformationAttribute: Id
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrId"))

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
    @jsii.member(jsii_name="profileRef")
    def profile_ref(self) -> "_aws_cloudextensions_7884a39d.ProfileReference":
        '''A reference to a Profile resource.'''
        return typing.cast("_aws_cloudextensions_7884a39d.ProfileReference", jsii.get(self, "profileRef"))

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> builtins.str:
        '''The profile name, unique in the account and Region.'''
        return typing.cast(builtins.str, jsii.get(self, "name"))

    @name.setter
    def name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7d02021b34258173aa34e1004b0d9316a3a59c55959005a05bde7d87abe3ce1e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''A human-readable description of the profile's purpose or target environment.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8f7c48d950e0da91eb29c7be13fd3a555dfdd48ec0c436e64b75b2276e807d15)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)

    @builtins.property
    @jsii.member(jsii_name="extensionDefaults")
    def extension_defaults(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionDefaultsProperty"]]:
        '''Defaults for the entries in this profile.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionDefaultsProperty"]], jsii.get(self, "extensionDefaults"))

    @extension_defaults.setter
    def extension_defaults(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionDefaultsProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__db059a46863db4284f784f3253a867d246c261f25cce6c6119af3583a83c55bc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "extensionDefaults", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the profile.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__84faee788fe3f408fc6f5dbca9b52cc14b30d619ef5b6636139a689819fe5fc6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.AuthenticationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "extension_key": "extensionKey",
            "none": "none",
            "runtime_credentials": "runtimeCredentials",
        },
    )
    class AuthenticationProperty:
        def __init__(
            self,
            *,
            extension_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.ExtensionKeyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            none: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            runtime_credentials: typing.Any = None,
        ) -> None:
            '''Controls how clients identify themselves when interacting with an extension interface.

            Exactly one member is set.

            :param extension_key: Clients sign their requests with SigV4 using a key the service issues for the interface.
            :param none: Whether clients may interact with the extension interface without authenticating.
            :param runtime_credentials: Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-authentication.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                authentication_property = cloudextensions.CfnProfile.AuthenticationProperty(
                    extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                        access_key_id="accessKeyId",
                        secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                            literal="literal",
                            reference="reference"
                        )
                    ),
                    none=False,
                    runtime_credentials=runtime_credentials
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a607eec341106016356ca75f5ef4d646c4b354769f4699f876eeb6f4a914dc27)
                check_type(argname="argument extension_key", value=extension_key, expected_type=type_hints["extension_key"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
                check_type(argname="argument runtime_credentials", value=runtime_credentials, expected_type=type_hints["runtime_credentials"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if extension_key is not None:
                self._values["extension_key"] = extension_key
            if none is not None:
                self._values["none"] = none
            if runtime_credentials is not None:
                self._values["runtime_credentials"] = runtime_credentials

        @builtins.property
        def extension_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionKeyProperty"]]:
            '''Clients sign their requests with SigV4 using a key the service issues for the interface.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-authentication.html#cfn-cloudextensions-profile-authentication-extensionkey
            '''
            result = self._values.get("extension_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionKeyProperty"]], result)

        @builtins.property
        def none(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Whether clients may interact with the extension interface without authenticating.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-authentication.html#cfn-cloudextensions-profile-authentication-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def runtime_credentials(self) -> typing.Any:
            '''Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-authentication.html#cfn-cloudextensions-profile-authentication-runtimecredentials
            '''
            result = self._values.get("runtime_credentials")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AuthenticationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.ExtensionDefaultsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "execution_role": "executionRole",
            "interface_defaults": "interfaceDefaults",
        },
    )
    class ExtensionDefaultsProperty:
        def __init__(
            self,
            *,
            execution_role: typing.Optional[builtins.str] = None,
            interface_defaults: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.InterfaceDefaultsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Defaults for the entries in this profile.

            An entry inherits each default it does not set.

            :param execution_role: The IAM role an extension assumes when calling AWS services.
            :param interface_defaults: Defaults for the interfaces of the profile's entries, by interface type.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensiondefaults.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                extension_defaults_property = cloudextensions.CfnProfile.ExtensionDefaultsProperty(
                    execution_role="executionRole",
                    interface_defaults=cloudextensions.CfnProfile.InterfaceDefaultsProperty(
                        http=cloudextensions.CfnProfile.HttpProperty(
                            authentication=cloudextensions.CfnProfile.AuthenticationProperty(
                                extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                                    access_key_id="accessKeyId",
                                    secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                                        literal="literal",
                                        reference="reference"
                                    )
                                ),
                                none=False,
                                runtime_credentials=runtime_credentials
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f64804d5bd4e8f7f43f306930e1cbcb2901b8e71f873e5123bb30d9343cb5d8d)
                check_type(argname="argument execution_role", value=execution_role, expected_type=type_hints["execution_role"])
                check_type(argname="argument interface_defaults", value=interface_defaults, expected_type=type_hints["interface_defaults"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if execution_role is not None:
                self._values["execution_role"] = execution_role
            if interface_defaults is not None:
                self._values["interface_defaults"] = interface_defaults

        @builtins.property
        def execution_role(self) -> typing.Optional[builtins.str]:
            '''The IAM role an extension assumes when calling AWS services.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensiondefaults.html#cfn-cloudextensions-profile-extensiondefaults-executionrole
            '''
            result = self._values.get("execution_role")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def interface_defaults(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.InterfaceDefaultsProperty"]]:
            '''Defaults for the interfaces of the profile's entries, by interface type.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensiondefaults.html#cfn-cloudextensions-profile-extensiondefaults-interfacedefaults
            '''
            result = self._values.get("interface_defaults")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.InterfaceDefaultsProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ExtensionDefaultsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.ExtensionKeyProperty",
        jsii_struct_bases=[],
        name_mapping={"access_key_id": "accessKeyId", "secret_key": "secretKey"},
    )
    class ExtensionKeyProperty:
        def __init__(
            self,
            *,
            access_key_id: typing.Optional[builtins.str] = None,
            secret_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.SecretKeyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Clients sign their requests with SigV4 using a key the service issues for the interface.

            :param access_key_id: The service-generated access key id.
            :param secret_key: The secret key, supplied inline or by reference to a Secrets Manager secret. Omit it to have the service generate one.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensionkey.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                extension_key_property = cloudextensions.CfnProfile.ExtensionKeyProperty(
                    access_key_id="accessKeyId",
                    secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                        literal="literal",
                        reference="reference"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4814c5930ba6b852c704a11b916fb896a29404225825d1c6efe8684613340300)
                check_type(argname="argument access_key_id", value=access_key_id, expected_type=type_hints["access_key_id"])
                check_type(argname="argument secret_key", value=secret_key, expected_type=type_hints["secret_key"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if access_key_id is not None:
                self._values["access_key_id"] = access_key_id
            if secret_key is not None:
                self._values["secret_key"] = secret_key

        @builtins.property
        def access_key_id(self) -> typing.Optional[builtins.str]:
            '''The service-generated access key id.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensionkey.html#cfn-cloudextensions-profile-extensionkey-accesskeyid
            '''
            result = self._values.get("access_key_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def secret_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.SecretKeyProperty"]]:
            '''The secret key, supplied inline or by reference to a Secrets Manager secret.

            Omit it to have the service generate one.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-extensionkey.html#cfn-cloudextensions-profile-extensionkey-secretkey
            '''
            result = self._values.get("secret_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.SecretKeyProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ExtensionKeyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.HttpProperty",
        jsii_struct_bases=[],
        name_mapping={"authentication": "authentication"},
    )
    class HttpProperty:
        def __init__(
            self,
            *,
            authentication: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.AuthenticationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Defaults for HTTP interfaces.

            :param authentication: Controls how clients identify themselves when interacting with an extension interface. Exactly one member is set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-http.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                http_property = cloudextensions.CfnProfile.HttpProperty(
                    authentication=cloudextensions.CfnProfile.AuthenticationProperty(
                        extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                            access_key_id="accessKeyId",
                            secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                                literal="literal",
                                reference="reference"
                            )
                        ),
                        none=False,
                        runtime_credentials=runtime_credentials
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b00e5f4ea249265062e355f68b761b73306ae30cdf6d41521f443b8736c973f1)
                check_type(argname="argument authentication", value=authentication, expected_type=type_hints["authentication"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if authentication is not None:
                self._values["authentication"] = authentication

        @builtins.property
        def authentication(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.AuthenticationProperty"]]:
            '''Controls how clients identify themselves when interacting with an extension interface.

            Exactly one member is set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-http.html#cfn-cloudextensions-profile-http-authentication
            '''
            result = self._values.get("authentication")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.AuthenticationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "HttpProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.InterfaceDefaultsProperty",
        jsii_struct_bases=[],
        name_mapping={"http": "http"},
    )
    class InterfaceDefaultsProperty:
        def __init__(
            self,
            *,
            http: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.HttpProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Defaults for the interfaces of the profile's entries, by interface type.

            :param http: Defaults for HTTP interfaces.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-interfacedefaults.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                interface_defaults_property = cloudextensions.CfnProfile.InterfaceDefaultsProperty(
                    http=cloudextensions.CfnProfile.HttpProperty(
                        authentication=cloudextensions.CfnProfile.AuthenticationProperty(
                            extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                                access_key_id="accessKeyId",
                                secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                                    literal="literal",
                                    reference="reference"
                                )
                            ),
                            none=False,
                            runtime_credentials=runtime_credentials
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1b575c3d3c94acb641a4ea459675fb70f9d7f373ea0527b1fa5e43ff82d933ee)
                check_type(argname="argument http", value=http, expected_type=type_hints["http"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if http is not None:
                self._values["http"] = http

        @builtins.property
        def http(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.HttpProperty"]]:
            '''Defaults for HTTP interfaces.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-interfacedefaults.html#cfn-cloudextensions-profile-interfacedefaults-http
            '''
            result = self._values.get("http")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.HttpProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InterfaceDefaultsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfile.SecretKeyProperty",
        jsii_struct_bases=[],
        name_mapping={"literal": "literal", "reference": "reference"},
    )
    class SecretKeyProperty:
        def __init__(
            self,
            *,
            literal: typing.Optional[builtins.str] = None,
            reference: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The secret key, supplied inline or by reference to a Secrets Manager secret.

            Omit it to have the service generate one.

            :param literal: The secret key value supplied inline.
            :param reference: The ARN of a Secrets Manager secret holding the secret key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-secretkey.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                secret_key_property = cloudextensions.CfnProfile.SecretKeyProperty(
                    literal="literal",
                    reference="reference"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__900e85ebaa0b2b5f8813c6fc37fb2baf5441ad1bff92754812d777f3c42f5c8b)
                check_type(argname="argument literal", value=literal, expected_type=type_hints["literal"])
                check_type(argname="argument reference", value=reference, expected_type=type_hints["reference"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if literal is not None:
                self._values["literal"] = literal
            if reference is not None:
                self._values["reference"] = reference

        @builtins.property
        def literal(self) -> typing.Optional[builtins.str]:
            '''The secret key value supplied inline.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-secretkey.html#cfn-cloudextensions-profile-secretkey-literal
            '''
            result = self._values.get("literal")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def reference(self) -> typing.Optional[builtins.str]:
            '''The ARN of a Secrets Manager secret holding the secret key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profile-secretkey.html#cfn-cloudextensions-profile-secretkey-reference
            '''
            result = self._values.get("reference")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SecretKeyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_cloudextensions_7884a39d.IProfileEntryRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProfileEntry(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry",
):
    '''Resource Type definition for AWS::CloudExtensions::ProfileEntry.

    A Cloud Extensions profile entry binds an extension to a profile, defining which version to track and how the extension is configured for that deployment context. Each profile can have one entry per extension.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html
    :cloudformationResource: AWS::CloudExtensions::ProfileEntry
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_cloudextensions as cloudextensions
        
        # runtime_credentials: Any
        # settings: Any
        
        cfn_profile_entry = cloudextensions.CfnProfileEntry(self, "MyCfnProfileEntry",
            extension_id="extensionId",
            profile_id="profileId",
        
            # the properties below are optional
            approve=["approve"],
            description="description",
            execution_role="executionRole",
            interfaces=[cloudextensions.CfnProfileEntry.InterfaceProperty(
                http=cloudextensions.CfnProfileEntry.HttpProperty(
                    authentication=cloudextensions.CfnProfileEntry.AuthenticationProperty(
                        extension_key=cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                            access_key_id="accessKeyId",
                            secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                                literal="literal",
                                reference="reference"
                            )
                        ),
                        none=False,
                        runtime_credentials=runtime_credentials
                    ),
                    base_path="basePath"
                ),
                interface_id="interfaceId"
            )],
            name="name",
            settings=settings,
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            version_policy=cloudextensions.CfnProfileEntry.VersionPolicyProperty(
                update_strategy="updateStrategy",
                version_selector="versionSelector"
            )
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        extension_id: builtins.str,
        profile_id: builtins.str,
        approve: typing.Optional[typing.Sequence[builtins.str]] = None,
        description: typing.Optional[builtins.str] = None,
        execution_role: typing.Optional[builtins.str] = None,
        interfaces: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InterfaceProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        name: typing.Optional[builtins.str] = None,
        settings: typing.Any = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        version_policy: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.VersionPolicyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::CloudExtensions::ProfileEntry``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param extension_id: The identifier of the extension this entry references, in the form namespace:name, such as aws:parameterstore.
        :param profile_id: The identifier of the profile this entry belongs to.
        :param approve: The capability paths to approve. Each must name a capability the extension declares, and every required capability must be approved. The list replaces any earlier approvals.
        :param description: A description of the entry.
        :param execution_role: The IAM role the extension assumes when calling AWS services. When omitted, the entry uses the profile default.
        :param interfaces: Options for the interfaces the extension declares, one item per interface id.
        :param name: The name of the entry, unique within its profile. Defaults to the name of the extension.
        :param settings: The setting values to use for this extension, as free-form JSON. Keys are the extension's setting ids and the values are validated against the extension's settings definitions. Not returned by the service; see EffectiveSettings.
        :param tags: Tags to assign to the profile entry.
        :param version_policy: Controls which extension version this entry tracks and how it adopts new releases.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f7325bda9de6e4d803206d44e22690a97196f767814ad31dbf26db9bba6d4561)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProfileEntryProps(
            extension_id=extension_id,
            profile_id=profile_id,
            approve=approve,
            description=description,
            execution_role=execution_role,
            interfaces=interfaces,
            name=name,
            settings=settings,
            tags=tags,
            version_policy=version_policy,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProfileEntry")
    @builtins.classmethod
    def arn_for_profile_entry(
        cls,
        resource: "_aws_cloudextensions_7884a39d.IProfileEntryRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fbf5c78108ba932c0df6e71147fb164290e7fb3e95939e41aa5ab577036f10bf)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProfileEntry", [resource]))

    @jsii.member(jsii_name="isCfnProfileEntry")
    @builtins.classmethod
    def is_cfn_profile_entry(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProfileEntry.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e44d31fea09288066198769f4fdcf307e1ddd5e79b738f44a9c3aa25e1599b4c)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProfileEntry", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1a2528c6e915877db1e0caf8332540626f75f8487e821b18e5753fd9a31c8558)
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
            type_hints = cached_type_hints(_typecheckingstub__df643bd270cc832b9a3580b8eaf1cee0b41317c69fc41ee20ff3e2ca0969180b)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrApproved")
    def attr_approved(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''A map of capability paths to their approved specifications.

        :cloudformationAttribute: Approved
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrApproved"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the profile entry.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrEffectiveSettings")
    def attr_effective_settings(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The setting values in effect for this extension, including any default values applied by the service.

        :cloudformationAttribute: EffectiveSettings
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrEffectiveSettings"))

    @builtins.property
    @jsii.member(jsii_name="attrExtensionDisplayName")
    def attr_extension_display_name(self) -> builtins.str:
        '''The display name of the extension this entry references.

        :cloudformationAttribute: ExtensionDisplayName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrExtensionDisplayName"))

    @builtins.property
    @jsii.member(jsii_name="attrId")
    def attr_id(self) -> builtins.str:
        '''The service-generated profile entry identifier.

        :cloudformationAttribute: Id
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrId"))

    @builtins.property
    @jsii.member(jsii_name="attrInherited")
    def attr_inherited(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The defaults the entry inherits from its profile.

        :cloudformationAttribute: Inherited
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrInherited"))

    @builtins.property
    @jsii.member(jsii_name="attrLatestVersion")
    def attr_latest_version(self) -> builtins.str:
        '''The latest released version of the extension.

        :cloudformationAttribute: LatestVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrLatestVersion"))

    @builtins.property
    @jsii.member(jsii_name="attrProfileName")
    def attr_profile_name(self) -> builtins.str:
        '''The name of the profile this entry belongs to.

        :cloudformationAttribute: ProfileName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProfileName"))

    @builtins.property
    @jsii.member(jsii_name="attrResolvedVersion")
    def attr_resolved_version(self) -> builtins.str:
        '''The extension version the version policy selects.

        :cloudformationAttribute: ResolvedVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrResolvedVersion"))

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
    @jsii.member(jsii_name="profileEntryRef")
    def profile_entry_ref(
        self,
    ) -> "_aws_cloudextensions_7884a39d.ProfileEntryReference":
        '''A reference to a ProfileEntry resource.'''
        return typing.cast("_aws_cloudextensions_7884a39d.ProfileEntryReference", jsii.get(self, "profileEntryRef"))

    @builtins.property
    @jsii.member(jsii_name="extensionId")
    def extension_id(self) -> builtins.str:
        '''The identifier of the extension this entry references, in the form namespace:name, such as aws:parameterstore.'''
        return typing.cast(builtins.str, jsii.get(self, "extensionId"))

    @extension_id.setter
    def extension_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0d6433ab454957d9ed1157c72c48507e51204230ecfd35074135cf37f86b17de)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "extensionId", value)

    @builtins.property
    @jsii.member(jsii_name="profileId")
    def profile_id(self) -> builtins.str:
        '''The identifier of the profile this entry belongs to.'''
        return typing.cast(builtins.str, jsii.get(self, "profileId"))

    @profile_id.setter
    def profile_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__930dcc0d73bc3e1bfe44976f67b7ca75bca77dc0829f5e0663aa59ff76c1d99f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "profileId", value)

    @builtins.property
    @jsii.member(jsii_name="settings")
    def settings(self) -> typing.Any:
        '''The setting values to use for this extension, as free-form JSON.'''
        return typing.cast(typing.Any, jsii.get(self, "settings"))

    @settings.setter
    def settings(self, value: typing.Any) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__71752bffc1e5088b6c15ab70015f06861dace67e93c489c9280568c74a19c346)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "settings", value)

    @builtins.property
    @jsii.member(jsii_name="approve")
    def approve(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The capability paths to approve.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "approve"))

    @approve.setter
    def approve(self, value: typing.Optional[typing.List[builtins.str]]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a3bbe7624ec0d06ca726210b1f0e566028eeca10ac6d0132f509e44518f67257)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "approve", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the entry.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b344494106584eeb16b04c09dd8d0da96c0fa965d519d0d809b837f79ac2b226)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)

    @builtins.property
    @jsii.member(jsii_name="executionRole")
    def execution_role(self) -> typing.Optional[builtins.str]:
        '''The IAM role the extension assumes when calling AWS services.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "executionRole"))

    @execution_role.setter
    def execution_role(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a78b4678025f1b375fc529dc8d4edb806bcd9fa433560d08ddd9861cc4bb24a2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "executionRole", value)

    @builtins.property
    @jsii.member(jsii_name="interfaces")
    def interfaces(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceProperty"]]]]:
        '''Options for the interfaces the extension declares, one item per interface id.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceProperty"]]]], jsii.get(self, "interfaces"))

    @interfaces.setter
    def interfaces(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b37ad213ffea99f4d8e60781f2e5e6a28f2b0ed022739a73072d1e4c2f0d1b74)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "interfaces", value)

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> typing.Optional[builtins.str]:
        '''The name of the entry, unique within its profile.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "name"))

    @name.setter
    def name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6027b04350d90353925478341ba7cf4a3a951e02c8157204c36bb2c3d08e41cf)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the profile entry.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__deda8a76b57ea02924314e5301b2daf05ca65550234d689903dc7d2183a3db37)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="versionPolicy")
    def version_policy(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.VersionPolicyProperty"]]:
        '''Controls which extension version this entry tracks and how it adopts new releases.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.VersionPolicyProperty"]], jsii.get(self, "versionPolicy"))

    @version_policy.setter
    def version_policy(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.VersionPolicyProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b587252ba6f9f3130647ee1159e3485905c8dc71690e84382aa10e3075e0e547)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "versionPolicy", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.AuthenticationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "extension_key": "extensionKey",
            "none": "none",
            "runtime_credentials": "runtimeCredentials",
        },
    )
    class AuthenticationProperty:
        def __init__(
            self,
            *,
            extension_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.ExtensionKeyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            none: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            runtime_credentials: typing.Any = None,
        ) -> None:
            '''Controls how clients identify themselves when interacting with an extension interface.

            Exactly one member is set.

            :param extension_key: Clients sign their requests with SigV4 using a key the service issues for the interface.
            :param none: Whether clients may interact with the extension interface without authenticating.
            :param runtime_credentials: Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-authentication.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                authentication_property = cloudextensions.CfnProfileEntry.AuthenticationProperty(
                    extension_key=cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                        access_key_id="accessKeyId",
                        secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                            literal="literal",
                            reference="reference"
                        )
                    ),
                    none=False,
                    runtime_credentials=runtime_credentials
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__875b65d0f269b6a170e61aa676a40cf3325164557d2446d257a7931e2637e7ab)
                check_type(argname="argument extension_key", value=extension_key, expected_type=type_hints["extension_key"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
                check_type(argname="argument runtime_credentials", value=runtime_credentials, expected_type=type_hints["runtime_credentials"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if extension_key is not None:
                self._values["extension_key"] = extension_key
            if none is not None:
                self._values["none"] = none
            if runtime_credentials is not None:
                self._values["runtime_credentials"] = runtime_credentials

        @builtins.property
        def extension_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.ExtensionKeyProperty"]]:
            '''Clients sign their requests with SigV4 using a key the service issues for the interface.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-authentication.html#cfn-cloudextensions-profileentry-authentication-extensionkey
            '''
            result = self._values.get("extension_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.ExtensionKeyProperty"]], result)

        @builtins.property
        def none(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Whether clients may interact with the extension interface without authenticating.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-authentication.html#cfn-cloudextensions-profileentry-authentication-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def runtime_credentials(self) -> typing.Any:
            '''Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-authentication.html#cfn-cloudextensions-profileentry-authentication-runtimecredentials
            '''
            result = self._values.get("runtime_credentials")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AuthenticationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.AwsProperty",
        jsii_struct_bases=[],
        name_mapping={"services": "services"},
    )
    class AwsProperty:
        def __init__(
            self,
            *,
            services: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, typing.Sequence[builtins.str]]],
        ) -> None:
            '''Permission to call AWS service APIs.

            :param services: A map of AWS service names to the list of API operations the extension is allowed to invoke.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-aws.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                aws_property = cloudextensions.CfnProfileEntry.AwsProperty(
                    services={
                        "services_key": ["services"]
                    }
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e9a77c0bff187ecc16a415a9014f26e80b72859c2634fad6a56a5889632d1c93)
                check_type(argname="argument services", value=services, expected_type=type_hints["services"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "services": services,
            }

        @builtins.property
        def services(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, typing.List[builtins.str]]]:
            '''A map of AWS service names to the list of API operations the extension is allowed to invoke.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-aws.html#cfn-cloudextensions-profileentry-aws-services
            '''
            result = self._values.get("services")
            assert result is not None, "Required property 'services' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, typing.List[builtins.str]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AwsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.CapabilityDefinitionProperty",
        jsii_struct_bases=[],
        name_mapping={"aws": "aws", "exec": "exec", "filesystem": "filesystem"},
    )
    class CapabilityDefinitionProperty:
        def __init__(
            self,
            *,
            aws: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.AwsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            exec: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.ExecProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            filesystem: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.FilesystemProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The definition for a requested capability.

            Exactly one member is set, indicating the capability type.

            :param aws: Permission to call AWS service APIs.
            :param exec: Permission to execute a host command.
            :param filesystem: Access to the host filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-capabilitydefinition.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                capability_definition_property = cloudextensions.CfnProfileEntry.CapabilityDefinitionProperty(
                    aws=cloudextensions.CfnProfileEntry.AwsProperty(
                        services={
                            "services_key": ["services"]
                        }
                    ),
                    exec=cloudextensions.CfnProfileEntry.ExecProperty(
                        command="command",
                
                        # the properties below are optional
                        args=["args"],
                        timeout_in_seconds=123
                    ),
                    filesystem=cloudextensions.CfnProfileEntry.FilesystemProperty(
                        access_mode="accessMode",
                
                        # the properties below are optional
                        create_mode="createMode",
                        directory="directory",
                        paths=["paths"]
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bbf6e65612b03ec3fd721df319e4d5af6bd8610aa50d30a395c442455ebe491a)
                check_type(argname="argument aws", value=aws, expected_type=type_hints["aws"])
                check_type(argname="argument exec", value=exec, expected_type=type_hints["exec"])
                check_type(argname="argument filesystem", value=filesystem, expected_type=type_hints["filesystem"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if aws is not None:
                self._values["aws"] = aws
            if exec is not None:
                self._values["exec"] = exec
            if filesystem is not None:
                self._values["filesystem"] = filesystem

        @builtins.property
        def aws(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.AwsProperty"]]:
            '''Permission to call AWS service APIs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-capabilitydefinition.html#cfn-cloudextensions-profileentry-capabilitydefinition-aws
            '''
            result = self._values.get("aws")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.AwsProperty"]], result)

        @builtins.property
        def exec(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.ExecProperty"]]:
            '''Permission to execute a host command.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-capabilitydefinition.html#cfn-cloudextensions-profileentry-capabilitydefinition-exec
            '''
            result = self._values.get("exec")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.ExecProperty"]], result)

        @builtins.property
        def filesystem(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.FilesystemProperty"]]:
            '''Access to the host filesystem.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-capabilitydefinition.html#cfn-cloudextensions-profileentry-capabilitydefinition-filesystem
            '''
            result = self._values.get("filesystem")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.FilesystemProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CapabilityDefinitionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.ExecProperty",
        jsii_struct_bases=[],
        name_mapping={
            "command": "command",
            "args": "args",
            "timeout_in_seconds": "timeoutInSeconds",
        },
    )
    class ExecProperty:
        def __init__(
            self,
            *,
            command: builtins.str,
            args: typing.Optional[typing.Sequence[builtins.str]] = None,
            timeout_in_seconds: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Permission to execute a host command.

            :param command: The command to execute.
            :param args: Arguments passed to the command.
            :param timeout_in_seconds: Maximum time in seconds the command is allowed to run before being terminated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-exec.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                exec_property = cloudextensions.CfnProfileEntry.ExecProperty(
                    command="command",
                
                    # the properties below are optional
                    args=["args"],
                    timeout_in_seconds=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__25241075290e746e52bb02c47d81f75ff9efc42bbb58c0e74fa28db93b5b2893)
                check_type(argname="argument command", value=command, expected_type=type_hints["command"])
                check_type(argname="argument args", value=args, expected_type=type_hints["args"])
                check_type(argname="argument timeout_in_seconds", value=timeout_in_seconds, expected_type=type_hints["timeout_in_seconds"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "command": command,
            }
            if args is not None:
                self._values["args"] = args
            if timeout_in_seconds is not None:
                self._values["timeout_in_seconds"] = timeout_in_seconds

        @builtins.property
        def command(self) -> builtins.str:
            '''The command to execute.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-exec.html#cfn-cloudextensions-profileentry-exec-command
            '''
            result = self._values.get("command")
            assert result is not None, "Required property 'command' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def args(self) -> typing.Optional[typing.List[builtins.str]]:
            '''Arguments passed to the command.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-exec.html#cfn-cloudextensions-profileentry-exec-args
            '''
            result = self._values.get("args")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def timeout_in_seconds(self) -> typing.Optional[jsii.Number]:
            '''Maximum time in seconds the command is allowed to run before being terminated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-exec.html#cfn-cloudextensions-profileentry-exec-timeoutinseconds
            '''
            result = self._values.get("timeout_in_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ExecProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.ExtensionKeyProperty",
        jsii_struct_bases=[],
        name_mapping={"access_key_id": "accessKeyId", "secret_key": "secretKey"},
    )
    class ExtensionKeyProperty:
        def __init__(
            self,
            *,
            access_key_id: typing.Optional[builtins.str] = None,
            secret_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.SecretKeyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Clients sign their requests with SigV4 using a key the service issues for the interface.

            :param access_key_id: The service-generated access key id.
            :param secret_key: The secret key, supplied inline or by reference to a Secrets Manager secret. Omit it to have the service generate one.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-extensionkey.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                extension_key_property = cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                    access_key_id="accessKeyId",
                    secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                        literal="literal",
                        reference="reference"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__cc1e2f32b4e02d2f526f4814f9d6f9ab396b914df602c6290075c3c36e1568e9)
                check_type(argname="argument access_key_id", value=access_key_id, expected_type=type_hints["access_key_id"])
                check_type(argname="argument secret_key", value=secret_key, expected_type=type_hints["secret_key"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if access_key_id is not None:
                self._values["access_key_id"] = access_key_id
            if secret_key is not None:
                self._values["secret_key"] = secret_key

        @builtins.property
        def access_key_id(self) -> typing.Optional[builtins.str]:
            '''The service-generated access key id.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-extensionkey.html#cfn-cloudextensions-profileentry-extensionkey-accesskeyid
            '''
            result = self._values.get("access_key_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def secret_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.SecretKeyProperty"]]:
            '''The secret key, supplied inline or by reference to a Secrets Manager secret.

            Omit it to have the service generate one.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-extensionkey.html#cfn-cloudextensions-profileentry-extensionkey-secretkey
            '''
            result = self._values.get("secret_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.SecretKeyProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ExtensionKeyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.FilesystemProperty",
        jsii_struct_bases=[],
        name_mapping={
            "access_mode": "accessMode",
            "create_mode": "createMode",
            "directory": "directory",
            "paths": "paths",
        },
    )
    class FilesystemProperty:
        def __init__(
            self,
            *,
            access_mode: builtins.str,
            create_mode: typing.Optional[builtins.str] = None,
            directory: typing.Optional[builtins.str] = None,
            paths: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''Access to the host filesystem.

            :param access_mode: The level of filesystem access requested.
            :param create_mode: Controls the visibility of files created by the extension. Required when AccessMode is READ_WRITE.
            :param directory: A base directory path. If provided, grants access to this directory and its contents.
            :param paths: Specific file paths to grant access to.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-filesystem.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                filesystem_property = cloudextensions.CfnProfileEntry.FilesystemProperty(
                    access_mode="accessMode",
                
                    # the properties below are optional
                    create_mode="createMode",
                    directory="directory",
                    paths=["paths"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ada0368e27ef02fd2f557be8eca06890f3eb8d41ea32a991d3e3b81c32a23361)
                check_type(argname="argument access_mode", value=access_mode, expected_type=type_hints["access_mode"])
                check_type(argname="argument create_mode", value=create_mode, expected_type=type_hints["create_mode"])
                check_type(argname="argument directory", value=directory, expected_type=type_hints["directory"])
                check_type(argname="argument paths", value=paths, expected_type=type_hints["paths"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "access_mode": access_mode,
            }
            if create_mode is not None:
                self._values["create_mode"] = create_mode
            if directory is not None:
                self._values["directory"] = directory
            if paths is not None:
                self._values["paths"] = paths

        @builtins.property
        def access_mode(self) -> builtins.str:
            '''The level of filesystem access requested.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-filesystem.html#cfn-cloudextensions-profileentry-filesystem-accessmode
            '''
            result = self._values.get("access_mode")
            assert result is not None, "Required property 'access_mode' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def create_mode(self) -> typing.Optional[builtins.str]:
            '''Controls the visibility of files created by the extension.

            Required when AccessMode is READ_WRITE.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-filesystem.html#cfn-cloudextensions-profileentry-filesystem-createmode
            '''
            result = self._values.get("create_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def directory(self) -> typing.Optional[builtins.str]:
            '''A base directory path.

            If provided, grants access to this directory and its contents.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-filesystem.html#cfn-cloudextensions-profileentry-filesystem-directory
            '''
            result = self._values.get("directory")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def paths(self) -> typing.Optional[typing.List[builtins.str]]:
            '''Specific file paths to grant access to.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-filesystem.html#cfn-cloudextensions-profileentry-filesystem-paths
            '''
            result = self._values.get("paths")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "FilesystemProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.HttpProperty",
        jsii_struct_bases=[],
        name_mapping={"authentication": "authentication", "base_path": "basePath"},
    )
    class HttpProperty:
        def __init__(
            self,
            *,
            authentication: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.AuthenticationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            base_path: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Options for an HTTP interface.

            :param authentication: Controls how clients identify themselves when interacting with an extension interface. Exactly one member is set.
            :param base_path: The base path the service serves the interface under, one path segment without a slash.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-http.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                http_property = cloudextensions.CfnProfileEntry.HttpProperty(
                    authentication=cloudextensions.CfnProfileEntry.AuthenticationProperty(
                        extension_key=cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                            access_key_id="accessKeyId",
                            secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                                literal="literal",
                                reference="reference"
                            )
                        ),
                        none=False,
                        runtime_credentials=runtime_credentials
                    ),
                    base_path="basePath"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3c079f162f9bc8b31036c700c576d51a1147c1bd64d6a7d685c717f1816283fa)
                check_type(argname="argument authentication", value=authentication, expected_type=type_hints["authentication"])
                check_type(argname="argument base_path", value=base_path, expected_type=type_hints["base_path"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if authentication is not None:
                self._values["authentication"] = authentication
            if base_path is not None:
                self._values["base_path"] = base_path

        @builtins.property
        def authentication(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.AuthenticationProperty"]]:
            '''Controls how clients identify themselves when interacting with an extension interface.

            Exactly one member is set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-http.html#cfn-cloudextensions-profileentry-http-authentication
            '''
            result = self._values.get("authentication")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.AuthenticationProperty"]], result)

        @builtins.property
        def base_path(self) -> typing.Optional[builtins.str]:
            '''The base path the service serves the interface under, one path segment without a slash.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-http.html#cfn-cloudextensions-profileentry-http-basepath
            '''
            result = self._values.get("base_path")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "HttpProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InheritedAuthenticationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "extension_key": "extensionKey",
            "none": "none",
            "runtime_credentials": "runtimeCredentials",
        },
    )
    class InheritedAuthenticationProperty:
        def __init__(
            self,
            *,
            extension_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InheritedExtensionKeyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            none: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            runtime_credentials: typing.Any = None,
        ) -> None:
            '''The authentication an entry inherits.

            Exactly one member is set.

            :param extension_key: Clients sign their requests with SigV4 using a key the service issued for the profile. The secret key is never returned.
            :param none: Whether clients may interact with the extension interface without authenticating.
            :param runtime_credentials: Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedauthentication.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                inherited_authentication_property = cloudextensions.CfnProfileEntry.InheritedAuthenticationProperty(
                    extension_key=cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty(
                        access_key_id="accessKeyId"
                    ),
                    none=False,
                    runtime_credentials=runtime_credentials
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__936b5f0502b3a706c9fd891df240e120fa5fea19eb16ce233ab882e8f21b35a7)
                check_type(argname="argument extension_key", value=extension_key, expected_type=type_hints["extension_key"])
                check_type(argname="argument none", value=none, expected_type=type_hints["none"])
                check_type(argname="argument runtime_credentials", value=runtime_credentials, expected_type=type_hints["runtime_credentials"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if extension_key is not None:
                self._values["extension_key"] = extension_key
            if none is not None:
                self._values["none"] = none
            if runtime_credentials is not None:
                self._values["runtime_credentials"] = runtime_credentials

        @builtins.property
        def extension_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedExtensionKeyProperty"]]:
            '''Clients sign their requests with SigV4 using a key the service issued for the profile.

            The secret key is never returned.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedauthentication.html#cfn-cloudextensions-profileentry-inheritedauthentication-extensionkey
            '''
            result = self._values.get("extension_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedExtensionKeyProperty"]], result)

        @builtins.property
        def none(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Whether clients may interact with the extension interface without authenticating.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedauthentication.html#cfn-cloudextensions-profileentry-inheritedauthentication-none
            '''
            result = self._values.get("none")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def runtime_credentials(self) -> typing.Any:
            '''Clients sign their requests with SigV4 using the AWS credentials the runtime holds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedauthentication.html#cfn-cloudextensions-profileentry-inheritedauthentication-runtimecredentials
            '''
            result = self._values.get("runtime_credentials")
            return typing.cast(typing.Any, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InheritedAuthenticationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty",
        jsii_struct_bases=[],
        name_mapping={"access_key_id": "accessKeyId"},
    )
    class InheritedExtensionKeyProperty:
        def __init__(
            self,
            *,
            access_key_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Clients sign their requests with SigV4 using a key the service issued for the profile.

            The secret key is never returned.

            :param access_key_id: The service-generated access key id.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedextensionkey.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                inherited_extension_key_property = cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty(
                    access_key_id="accessKeyId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c6be6efd90e91d8b3c3ed2c3f9944c023e0ed078a2700780a437c9c5914d0036)
                check_type(argname="argument access_key_id", value=access_key_id, expected_type=type_hints["access_key_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if access_key_id is not None:
                self._values["access_key_id"] = access_key_id

        @builtins.property
        def access_key_id(self) -> typing.Optional[builtins.str]:
            '''The service-generated access key id.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedextensionkey.html#cfn-cloudextensions-profileentry-inheritedextensionkey-accesskeyid
            '''
            result = self._values.get("access_key_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InheritedExtensionKeyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InheritedHttpProperty",
        jsii_struct_bases=[],
        name_mapping={"authentication": "authentication"},
    )
    class InheritedHttpProperty:
        def __init__(
            self,
            *,
            authentication: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InheritedAuthenticationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The defaults for HTTP interfaces.

            :param authentication: The authentication an entry inherits. Exactly one member is set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedhttp.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                inherited_http_property = cloudextensions.CfnProfileEntry.InheritedHttpProperty(
                    authentication=cloudextensions.CfnProfileEntry.InheritedAuthenticationProperty(
                        extension_key=cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty(
                            access_key_id="accessKeyId"
                        ),
                        none=False,
                        runtime_credentials=runtime_credentials
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1f1a2a2d00943d03e23881a5b3495f0873a50e323ffa4b9a8b6899fa0ef3bebc)
                check_type(argname="argument authentication", value=authentication, expected_type=type_hints["authentication"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if authentication is not None:
                self._values["authentication"] = authentication

        @builtins.property
        def authentication(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedAuthenticationProperty"]]:
            '''The authentication an entry inherits.

            Exactly one member is set.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inheritedhttp.html#cfn-cloudextensions-profileentry-inheritedhttp-authentication
            '''
            result = self._values.get("authentication")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedAuthenticationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InheritedHttpProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InheritedProperty",
        jsii_struct_bases=[],
        name_mapping={
            "execution_role": "executionRole",
            "interface_defaults": "interfaceDefaults",
        },
    )
    class InheritedProperty:
        def __init__(
            self,
            *,
            execution_role: typing.Optional[builtins.str] = None,
            interface_defaults: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InterfaceDefaultsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The defaults the entry inherits from its profile.

            :param execution_role: The execution role inherited from the profile.
            :param interface_defaults: The interface defaults inherited from the profile.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inherited.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                inherited_property = cloudextensions.CfnProfileEntry.InheritedProperty(
                    execution_role="executionRole",
                    interface_defaults=cloudextensions.CfnProfileEntry.InterfaceDefaultsProperty(
                        http=cloudextensions.CfnProfileEntry.InheritedHttpProperty(
                            authentication=cloudextensions.CfnProfileEntry.InheritedAuthenticationProperty(
                                extension_key=cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty(
                                    access_key_id="accessKeyId"
                                ),
                                none=False,
                                runtime_credentials=runtime_credentials
                            )
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0ed84a7bc389a1773afb88b6a532c0a3a08b6a5d2d405b7c76308b754205a732)
                check_type(argname="argument execution_role", value=execution_role, expected_type=type_hints["execution_role"])
                check_type(argname="argument interface_defaults", value=interface_defaults, expected_type=type_hints["interface_defaults"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if execution_role is not None:
                self._values["execution_role"] = execution_role
            if interface_defaults is not None:
                self._values["interface_defaults"] = interface_defaults

        @builtins.property
        def execution_role(self) -> typing.Optional[builtins.str]:
            '''The execution role inherited from the profile.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inherited.html#cfn-cloudextensions-profileentry-inherited-executionrole
            '''
            result = self._values.get("execution_role")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def interface_defaults(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceDefaultsProperty"]]:
            '''The interface defaults inherited from the profile.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-inherited.html#cfn-cloudextensions-profileentry-inherited-interfacedefaults
            '''
            result = self._values.get("interface_defaults")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceDefaultsProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InheritedProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InterfaceDefaultsProperty",
        jsii_struct_bases=[],
        name_mapping={"http": "http"},
    )
    class InterfaceDefaultsProperty:
        def __init__(
            self,
            *,
            http: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InheritedHttpProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The interface defaults inherited from the profile.

            :param http: The defaults for HTTP interfaces.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-interfacedefaults.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                interface_defaults_property = cloudextensions.CfnProfileEntry.InterfaceDefaultsProperty(
                    http=cloudextensions.CfnProfileEntry.InheritedHttpProperty(
                        authentication=cloudextensions.CfnProfileEntry.InheritedAuthenticationProperty(
                            extension_key=cloudextensions.CfnProfileEntry.InheritedExtensionKeyProperty(
                                access_key_id="accessKeyId"
                            ),
                            none=False,
                            runtime_credentials=runtime_credentials
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__307633506a7223c1cda7f51afbac2a6cd380a6b1c39b1d7ef52763935f9e0def)
                check_type(argname="argument http", value=http, expected_type=type_hints["http"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if http is not None:
                self._values["http"] = http

        @builtins.property
        def http(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedHttpProperty"]]:
            '''The defaults for HTTP interfaces.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-interfacedefaults.html#cfn-cloudextensions-profileentry-interfacedefaults-http
            '''
            result = self._values.get("http")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InheritedHttpProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InterfaceDefaultsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.InterfaceProperty",
        jsii_struct_bases=[],
        name_mapping={"http": "http", "interface_id": "interfaceId"},
    )
    class InterfaceProperty:
        def __init__(
            self,
            *,
            http: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.HttpProperty", typing.Dict[builtins.str, typing.Any]]],
            interface_id: builtins.str,
        ) -> None:
            '''Options for one interface the extension declares.

            :param http: Options for an HTTP interface.
            :param interface_id: The id of an interface the extension declares.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-interface.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                # runtime_credentials: Any
                
                interface_property = cloudextensions.CfnProfileEntry.InterfaceProperty(
                    http=cloudextensions.CfnProfileEntry.HttpProperty(
                        authentication=cloudextensions.CfnProfileEntry.AuthenticationProperty(
                            extension_key=cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                                access_key_id="accessKeyId",
                                secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                                    literal="literal",
                                    reference="reference"
                                )
                            ),
                            none=False,
                            runtime_credentials=runtime_credentials
                        ),
                        base_path="basePath"
                    ),
                    interface_id="interfaceId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__79131b74c0d154204cf706d857054329e9349403f9035accd0a78107de03a453)
                check_type(argname="argument http", value=http, expected_type=type_hints["http"])
                check_type(argname="argument interface_id", value=interface_id, expected_type=type_hints["interface_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "http": http,
                "interface_id": interface_id,
            }

        @builtins.property
        def http(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.HttpProperty"]:
            '''Options for an HTTP interface.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-interface.html#cfn-cloudextensions-profileentry-interface-http
            '''
            result = self._values.get("http")
            assert result is not None, "Required property 'http' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.HttpProperty"], result)

        @builtins.property
        def interface_id(self) -> builtins.str:
            '''The id of an interface the extension declares.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-interface.html#cfn-cloudextensions-profileentry-interface-interfaceid
            '''
            result = self._values.get("interface_id")
            assert result is not None, "Required property 'interface_id' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "InterfaceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.SecretKeyProperty",
        jsii_struct_bases=[],
        name_mapping={"literal": "literal", "reference": "reference"},
    )
    class SecretKeyProperty:
        def __init__(
            self,
            *,
            literal: typing.Optional[builtins.str] = None,
            reference: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The secret key, supplied inline or by reference to a Secrets Manager secret.

            Omit it to have the service generate one.

            :param literal: The secret key value supplied inline.
            :param reference: The ARN of a Secrets Manager secret holding the secret key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-secretkey.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                secret_key_property = cloudextensions.CfnProfileEntry.SecretKeyProperty(
                    literal="literal",
                    reference="reference"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__528f934dfc4aac649303dc5daa6464601e4946550364dc5ea547e93993245607)
                check_type(argname="argument literal", value=literal, expected_type=type_hints["literal"])
                check_type(argname="argument reference", value=reference, expected_type=type_hints["reference"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if literal is not None:
                self._values["literal"] = literal
            if reference is not None:
                self._values["reference"] = reference

        @builtins.property
        def literal(self) -> typing.Optional[builtins.str]:
            '''The secret key value supplied inline.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-secretkey.html#cfn-cloudextensions-profileentry-secretkey-literal
            '''
            result = self._values.get("literal")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def reference(self) -> typing.Optional[builtins.str]:
            '''The ARN of a Secrets Manager secret holding the secret key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-secretkey.html#cfn-cloudextensions-profileentry-secretkey-reference
            '''
            result = self._values.get("reference")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SecretKeyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntry.VersionPolicyProperty",
        jsii_struct_bases=[],
        name_mapping={
            "update_strategy": "updateStrategy",
            "version_selector": "versionSelector",
        },
    )
    class VersionPolicyProperty:
        def __init__(
            self,
            *,
            update_strategy: typing.Optional[builtins.str] = None,
            version_selector: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Controls which extension version this entry tracks and how it adopts new releases.

            :param update_strategy: The update strategy to use when a new extension version is available.
            :param version_selector: An optional version selector that constrains which extension versions are eligible.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-versionpolicy.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_cloudextensions as cloudextensions
                
                version_policy_property = cloudextensions.CfnProfileEntry.VersionPolicyProperty(
                    update_strategy="updateStrategy",
                    version_selector="versionSelector"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__376e9afa5b983ba6ac6ecaa21d9539a907b992cc7e970118922a7f7fdf2b58ec)
                check_type(argname="argument update_strategy", value=update_strategy, expected_type=type_hints["update_strategy"])
                check_type(argname="argument version_selector", value=version_selector, expected_type=type_hints["version_selector"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if update_strategy is not None:
                self._values["update_strategy"] = update_strategy
            if version_selector is not None:
                self._values["version_selector"] = version_selector

        @builtins.property
        def update_strategy(self) -> typing.Optional[builtins.str]:
            '''The update strategy to use when a new extension version is available.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-versionpolicy.html#cfn-cloudextensions-profileentry-versionpolicy-updatestrategy
            '''
            result = self._values.get("update_strategy")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def version_selector(self) -> typing.Optional[builtins.str]:
            '''An optional version selector that constrains which extension versions are eligible.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudextensions-profileentry-versionpolicy.html#cfn-cloudextensions-profileentry-versionpolicy-versionselector
            '''
            result = self._values.get("version_selector")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "VersionPolicyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileEntryProps",
    jsii_struct_bases=[],
    name_mapping={
        "extension_id": "extensionId",
        "profile_id": "profileId",
        "approve": "approve",
        "description": "description",
        "execution_role": "executionRole",
        "interfaces": "interfaces",
        "name": "name",
        "settings": "settings",
        "tags": "tags",
        "version_policy": "versionPolicy",
    },
)
class CfnProfileEntryProps:
    def __init__(
        self,
        *,
        extension_id: builtins.str,
        profile_id: builtins.str,
        approve: typing.Optional[typing.Sequence[builtins.str]] = None,
        description: typing.Optional[builtins.str] = None,
        execution_role: typing.Optional[builtins.str] = None,
        interfaces: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.InterfaceProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        name: typing.Optional[builtins.str] = None,
        settings: typing.Any = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        version_policy: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfileEntry.VersionPolicyProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProfileEntry``.

        :param extension_id: The identifier of the extension this entry references, in the form namespace:name, such as aws:parameterstore.
        :param profile_id: The identifier of the profile this entry belongs to.
        :param approve: The capability paths to approve. Each must name a capability the extension declares, and every required capability must be approved. The list replaces any earlier approvals.
        :param description: A description of the entry.
        :param execution_role: The IAM role the extension assumes when calling AWS services. When omitted, the entry uses the profile default.
        :param interfaces: Options for the interfaces the extension declares, one item per interface id.
        :param name: The name of the entry, unique within its profile. Defaults to the name of the extension.
        :param settings: The setting values to use for this extension, as free-form JSON. Keys are the extension's setting ids and the values are validated against the extension's settings definitions. Not returned by the service; see EffectiveSettings.
        :param tags: Tags to assign to the profile entry.
        :param version_policy: Controls which extension version this entry tracks and how it adopts new releases.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_cloudextensions as cloudextensions
            
            # runtime_credentials: Any
            # settings: Any
            
            cfn_profile_entry_props = cloudextensions.CfnProfileEntryProps(
                extension_id="extensionId",
                profile_id="profileId",
            
                # the properties below are optional
                approve=["approve"],
                description="description",
                execution_role="executionRole",
                interfaces=[cloudextensions.CfnProfileEntry.InterfaceProperty(
                    http=cloudextensions.CfnProfileEntry.HttpProperty(
                        authentication=cloudextensions.CfnProfileEntry.AuthenticationProperty(
                            extension_key=cloudextensions.CfnProfileEntry.ExtensionKeyProperty(
                                access_key_id="accessKeyId",
                                secret_key=cloudextensions.CfnProfileEntry.SecretKeyProperty(
                                    literal="literal",
                                    reference="reference"
                                )
                            ),
                            none=False,
                            runtime_credentials=runtime_credentials
                        ),
                        base_path="basePath"
                    ),
                    interface_id="interfaceId"
                )],
                name="name",
                settings=settings,
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                version_policy=cloudextensions.CfnProfileEntry.VersionPolicyProperty(
                    update_strategy="updateStrategy",
                    version_selector="versionSelector"
                )
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__75a3b369fcae5e9fef69e4cfe59462efbf378f85cd21aa9328ac598271e116df)
            check_type(argname="argument extension_id", value=extension_id, expected_type=type_hints["extension_id"])
            check_type(argname="argument profile_id", value=profile_id, expected_type=type_hints["profile_id"])
            check_type(argname="argument approve", value=approve, expected_type=type_hints["approve"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            check_type(argname="argument execution_role", value=execution_role, expected_type=type_hints["execution_role"])
            check_type(argname="argument interfaces", value=interfaces, expected_type=type_hints["interfaces"])
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument settings", value=settings, expected_type=type_hints["settings"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument version_policy", value=version_policy, expected_type=type_hints["version_policy"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "extension_id": extension_id,
            "profile_id": profile_id,
        }
        if approve is not None:
            self._values["approve"] = approve
        if description is not None:
            self._values["description"] = description
        if execution_role is not None:
            self._values["execution_role"] = execution_role
        if interfaces is not None:
            self._values["interfaces"] = interfaces
        if name is not None:
            self._values["name"] = name
        if settings is not None:
            self._values["settings"] = settings
        if tags is not None:
            self._values["tags"] = tags
        if version_policy is not None:
            self._values["version_policy"] = version_policy

    @builtins.property
    def extension_id(self) -> builtins.str:
        '''The identifier of the extension this entry references, in the form namespace:name, such as aws:parameterstore.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-extensionid
        '''
        result = self._values.get("extension_id")
        assert result is not None, "Required property 'extension_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def profile_id(self) -> builtins.str:
        '''The identifier of the profile this entry belongs to.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-profileid
        '''
        result = self._values.get("profile_id")
        assert result is not None, "Required property 'profile_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def approve(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The capability paths to approve.

        Each must name a capability the extension declares, and every required capability must be approved. The list replaces any earlier approvals.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-approve
        '''
        result = self._values.get("approve")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''A description of the entry.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def execution_role(self) -> typing.Optional[builtins.str]:
        '''The IAM role the extension assumes when calling AWS services.

        When omitted, the entry uses the profile default.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-executionrole
        '''
        result = self._values.get("execution_role")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def interfaces(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceProperty"]]]]:
        '''Options for the interfaces the extension declares, one item per interface id.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-interfaces
        '''
        result = self._values.get("interfaces")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.InterfaceProperty"]]]], result)

    @builtins.property
    def name(self) -> typing.Optional[builtins.str]:
        '''The name of the entry, unique within its profile.

        Defaults to the name of the extension.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-name
        '''
        result = self._values.get("name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def settings(self) -> typing.Any:
        '''The setting values to use for this extension, as free-form JSON.

        Keys are the extension's setting ids and the values are validated against the extension's settings definitions. Not returned by the service; see EffectiveSettings.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-settings
        '''
        result = self._values.get("settings")
        return typing.cast(typing.Any, result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the profile entry.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def version_policy(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.VersionPolicyProperty"]]:
        '''Controls which extension version this entry tracks and how it adopts new releases.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profileentry.html#cfn-cloudextensions-profileentry-versionpolicy
        '''
        result = self._values.get("version_policy")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfileEntry.VersionPolicyProperty"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProfileEntryProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_cloudextensions.CfnProfileProps",
    jsii_struct_bases=[],
    name_mapping={
        "name": "name",
        "description": "description",
        "extension_defaults": "extensionDefaults",
        "tags": "tags",
    },
)
class CfnProfileProps:
    def __init__(
        self,
        *,
        name: builtins.str,
        description: typing.Optional[builtins.str] = None,
        extension_defaults: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProfile.ExtensionDefaultsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProfile``.

        :param name: The profile name, unique in the account and Region.
        :param description: A human-readable description of the profile's purpose or target environment.
        :param extension_defaults: Defaults for the entries in this profile. An entry inherits each default it does not set.
        :param tags: Tags to assign to the profile.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_cloudextensions as cloudextensions
            
            # runtime_credentials: Any
            
            cfn_profile_props = cloudextensions.CfnProfileProps(
                name="name",
            
                # the properties below are optional
                description="description",
                extension_defaults=cloudextensions.CfnProfile.ExtensionDefaultsProperty(
                    execution_role="executionRole",
                    interface_defaults=cloudextensions.CfnProfile.InterfaceDefaultsProperty(
                        http=cloudextensions.CfnProfile.HttpProperty(
                            authentication=cloudextensions.CfnProfile.AuthenticationProperty(
                                extension_key=cloudextensions.CfnProfile.ExtensionKeyProperty(
                                    access_key_id="accessKeyId",
                                    secret_key=cloudextensions.CfnProfile.SecretKeyProperty(
                                        literal="literal",
                                        reference="reference"
                                    )
                                ),
                                none=False,
                                runtime_credentials=runtime_credentials
                            )
                        )
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8157868381b4dcdc1bc981450ec59bc48ffda10d9694081e3163e9584f0e335f)
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            check_type(argname="argument extension_defaults", value=extension_defaults, expected_type=type_hints["extension_defaults"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "name": name,
        }
        if description is not None:
            self._values["description"] = description
        if extension_defaults is not None:
            self._values["extension_defaults"] = extension_defaults
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def name(self) -> builtins.str:
        '''The profile name, unique in the account and Region.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html#cfn-cloudextensions-profile-name
        '''
        result = self._values.get("name")
        assert result is not None, "Required property 'name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''A human-readable description of the profile's purpose or target environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html#cfn-cloudextensions-profile-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def extension_defaults(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionDefaultsProperty"]]:
        '''Defaults for the entries in this profile.

        An entry inherits each default it does not set.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html#cfn-cloudextensions-profile-extensiondefaults
        '''
        result = self._values.get("extension_defaults")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProfile.ExtensionDefaultsProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the profile.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cloudextensions-profile.html#cfn-cloudextensions-profile-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProfileProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnProfile",
    "CfnProfileEntry",
    "CfnProfileEntryProps",
    "CfnProfileProps",
]

publication.publish()

def _typecheckingstub__ebeb550edff43ff41023f00192e462d4ef1ddf707ad84e77e40a595f6abe682c(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    name: builtins.str,
    description: typing.Optional[builtins.str] = None,
    extension_defaults: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.ExtensionDefaultsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__68bd412fa767aa9ab0ac69fc2e7d8d5d0c6b6fef29497788251307efe1b8bcd6(
    resource: _aws_cloudextensions_7884a39d.IProfileRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__62072a68238b62a8eb21031f2041158133fb01093ba5d8772ee37aeca371b6b9(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cf8d82b4132ddde2a9de580891105b024d57e470989bbbc25b4c933c2f6e52b2(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3df778b2c2540190adbe9ef0c03c446c1a69f6452c8ee21d5ffe60a6a9cb2044(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d02021b34258173aa34e1004b0d9316a3a59c55959005a05bde7d87abe3ce1e(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f7c48d950e0da91eb29c7be13fd3a555dfdd48ec0c436e64b75b2276e807d15(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db059a46863db4284f784f3253a867d246c261f25cce6c6119af3583a83c55bc(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProfile.ExtensionDefaultsProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__84faee788fe3f408fc6f5dbca9b52cc14b30d619ef5b6636139a689819fe5fc6(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a607eec341106016356ca75f5ef4d646c4b354769f4699f876eeb6f4a914dc27(
    *,
    extension_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.ExtensionKeyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    none: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    runtime_credentials: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f64804d5bd4e8f7f43f306930e1cbcb2901b8e71f873e5123bb30d9343cb5d8d(
    *,
    execution_role: typing.Optional[builtins.str] = None,
    interface_defaults: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.InterfaceDefaultsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4814c5930ba6b852c704a11b916fb896a29404225825d1c6efe8684613340300(
    *,
    access_key_id: typing.Optional[builtins.str] = None,
    secret_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.SecretKeyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b00e5f4ea249265062e355f68b761b73306ae30cdf6d41521f443b8736c973f1(
    *,
    authentication: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.AuthenticationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1b575c3d3c94acb641a4ea459675fb70f9d7f373ea0527b1fa5e43ff82d933ee(
    *,
    http: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.HttpProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__900e85ebaa0b2b5f8813c6fc37fb2baf5441ad1bff92754812d777f3c42f5c8b(
    *,
    literal: typing.Optional[builtins.str] = None,
    reference: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f7325bda9de6e4d803206d44e22690a97196f767814ad31dbf26db9bba6d4561(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    extension_id: builtins.str,
    profile_id: builtins.str,
    approve: typing.Optional[typing.Sequence[builtins.str]] = None,
    description: typing.Optional[builtins.str] = None,
    execution_role: typing.Optional[builtins.str] = None,
    interfaces: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InterfaceProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    name: typing.Optional[builtins.str] = None,
    settings: typing.Any = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    version_policy: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.VersionPolicyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fbf5c78108ba932c0df6e71147fb164290e7fb3e95939e41aa5ab577036f10bf(
    resource: _aws_cloudextensions_7884a39d.IProfileEntryRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e44d31fea09288066198769f4fdcf307e1ddd5e79b738f44a9c3aa25e1599b4c(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1a2528c6e915877db1e0caf8332540626f75f8487e821b18e5753fd9a31c8558(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__df643bd270cc832b9a3580b8eaf1cee0b41317c69fc41ee20ff3e2ca0969180b(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0d6433ab454957d9ed1157c72c48507e51204230ecfd35074135cf37f86b17de(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__930dcc0d73bc3e1bfe44976f67b7ca75bca77dc0829f5e0663aa59ff76c1d99f(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__71752bffc1e5088b6c15ab70015f06861dace67e93c489c9280568c74a19c346(
    value: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a3bbe7624ec0d06ca726210b1f0e566028eeca10ac6d0132f509e44518f67257(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b344494106584eeb16b04c09dd8d0da96c0fa965d519d0d809b837f79ac2b226(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a78b4678025f1b375fc529dc8d4edb806bcd9fa433560d08ddd9861cc4bb24a2(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b37ad213ffea99f4d8e60781f2e5e6a28f2b0ed022739a73072d1e4c2f0d1b74(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProfileEntry.InterfaceProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6027b04350d90353925478341ba7cf4a3a951e02c8157204c36bb2c3d08e41cf(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__deda8a76b57ea02924314e5301b2daf05ca65550234d689903dc7d2183a3db37(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b587252ba6f9f3130647ee1159e3485905c8dc71690e84382aa10e3075e0e547(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProfileEntry.VersionPolicyProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__875b65d0f269b6a170e61aa676a40cf3325164557d2446d257a7931e2637e7ab(
    *,
    extension_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.ExtensionKeyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    none: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    runtime_credentials: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e9a77c0bff187ecc16a415a9014f26e80b72859c2634fad6a56a5889632d1c93(
    *,
    services: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Mapping[builtins.str, typing.Sequence[builtins.str]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bbf6e65612b03ec3fd721df319e4d5af6bd8610aa50d30a395c442455ebe491a(
    *,
    aws: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.AwsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    exec: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.ExecProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    filesystem: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.FilesystemProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__25241075290e746e52bb02c47d81f75ff9efc42bbb58c0e74fa28db93b5b2893(
    *,
    command: builtins.str,
    args: typing.Optional[typing.Sequence[builtins.str]] = None,
    timeout_in_seconds: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cc1e2f32b4e02d2f526f4814f9d6f9ab396b914df602c6290075c3c36e1568e9(
    *,
    access_key_id: typing.Optional[builtins.str] = None,
    secret_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.SecretKeyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ada0368e27ef02fd2f557be8eca06890f3eb8d41ea32a991d3e3b81c32a23361(
    *,
    access_mode: builtins.str,
    create_mode: typing.Optional[builtins.str] = None,
    directory: typing.Optional[builtins.str] = None,
    paths: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3c079f162f9bc8b31036c700c576d51a1147c1bd64d6a7d685c717f1816283fa(
    *,
    authentication: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.AuthenticationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    base_path: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__936b5f0502b3a706c9fd891df240e120fa5fea19eb16ce233ab882e8f21b35a7(
    *,
    extension_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InheritedExtensionKeyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    none: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    runtime_credentials: typing.Any = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c6be6efd90e91d8b3c3ed2c3f9944c023e0ed078a2700780a437c9c5914d0036(
    *,
    access_key_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1f1a2a2d00943d03e23881a5b3495f0873a50e323ffa4b9a8b6899fa0ef3bebc(
    *,
    authentication: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InheritedAuthenticationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0ed84a7bc389a1773afb88b6a532c0a3a08b6a5d2d405b7c76308b754205a732(
    *,
    execution_role: typing.Optional[builtins.str] = None,
    interface_defaults: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InterfaceDefaultsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__307633506a7223c1cda7f51afbac2a6cd380a6b1c39b1d7ef52763935f9e0def(
    *,
    http: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InheritedHttpProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__79131b74c0d154204cf706d857054329e9349403f9035accd0a78107de03a453(
    *,
    http: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.HttpProperty, typing.Dict[builtins.str, typing.Any]]],
    interface_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__528f934dfc4aac649303dc5daa6464601e4946550364dc5ea547e93993245607(
    *,
    literal: typing.Optional[builtins.str] = None,
    reference: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__376e9afa5b983ba6ac6ecaa21d9539a907b992cc7e970118922a7f7fdf2b58ec(
    *,
    update_strategy: typing.Optional[builtins.str] = None,
    version_selector: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__75a3b369fcae5e9fef69e4cfe59462efbf378f85cd21aa9328ac598271e116df(
    *,
    extension_id: builtins.str,
    profile_id: builtins.str,
    approve: typing.Optional[typing.Sequence[builtins.str]] = None,
    description: typing.Optional[builtins.str] = None,
    execution_role: typing.Optional[builtins.str] = None,
    interfaces: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.InterfaceProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    name: typing.Optional[builtins.str] = None,
    settings: typing.Any = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    version_policy: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfileEntry.VersionPolicyProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8157868381b4dcdc1bc981450ec59bc48ffda10d9694081e3163e9584f0e335f(
    *,
    name: builtins.str,
    description: typing.Optional[builtins.str] = None,
    extension_defaults: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProfile.ExtensionDefaultsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
