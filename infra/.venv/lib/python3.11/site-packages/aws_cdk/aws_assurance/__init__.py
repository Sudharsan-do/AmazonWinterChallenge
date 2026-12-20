r'''
# AWS::Assurance Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_assurance as assurance
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for Assurance construct libraries](https://constructs.dev/search?q=assurance)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::Assurance resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_Assurance.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::Assurance](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_Assurance.html).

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
    import aws_cdk.interfaces.aws_assurance as _aws_assurance_b4a33106
    import constructs as _constructs_77d1e7e8
else:

    _aws_assurance_b4a33106 = _LazyImport("aws_cdk.interfaces.aws_assurance")
    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_assurance_b4a33106.IEnvironmentRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnEnvironment(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_assurance.CfnEnvironment",
):
    '''Resource Type definition for AWS::Assurance::Environment.

    An environment contains the projects, frameworks, assessments, and evidence for a compliance workspace.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html
    :cloudformationResource: AWS::Assurance::Environment
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_assurance as assurance
        
        cfn_environment = assurance.CfnEnvironment(self, "MyCfnEnvironment",
            environment_name="environmentName",
        
            # the properties below are optional
            description="description",
            domain_prefix="domainPrefix",
            environment_scope="environmentScope",
            identity_store=assurance.CfnEnvironment.IdentityStoreProperty(
                identity_center_role="identityCenterRole",
                instance_arn="instanceArn",
        
                # the properties below are optional
                application_arn="applicationArn",
                region="region"
            ),
            kms_key_arn="kmsKeyArn",
            operator_role="operatorRole",
            organizational_unit_ids=["organizationalUnitIds"],
            regions=["regions"],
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
        environment_name: builtins.str,
        description: typing.Optional[builtins.str] = None,
        domain_prefix: typing.Optional[builtins.str] = None,
        environment_scope: typing.Optional[builtins.str] = None,
        identity_store: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.IdentityStoreProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        kms_key_arn: typing.Optional[builtins.str] = None,
        operator_role: typing.Optional[builtins.str] = None,
        organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
        regions: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::Assurance::Environment``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param environment_name: The name of the environment. Constrained to alphanumeric characters, dots, underscores, and hyphens.
        :param description: Human-readable description of the environment.
        :param domain_prefix: Domain prefix for the environment portal URL. Must start with a lowercase letter, contain only lowercase letters, digits, and hyphens, and end with a lowercase letter or digit.
        :param environment_scope: The set of AWS accounts the environment evaluates. ORGANIZATION evaluates the member accounts of the caller's AWS Organization and is created in the organization's management account; SINGLE_ACCOUNT evaluates only the caller's account. Defaults to SINGLE_ACCOUNT.
        :param identity_store: Identity store configuration for the environment. AWS Assurance creates and manages the IAM Identity Center application on the customer's behalf.
        :param kms_key_arn: ARN of a customer-managed KMS key for evidence encryption.
        :param operator_role: ARN of the IAM operator role used by AWS Assurance.
        :param organizational_unit_ids: Organizational units that narrow an organization environment's scope. Omit to evaluate the entire organization.
        :param regions: List of AWS regions in scope for evaluation.
        :param tags: The tags associated with the environment.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__448c856862ce16e119a4e2ab71b78ec16e4e18a15cd21ec926bd99198d554569)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnEnvironmentProps(
            environment_name=environment_name,
            description=description,
            domain_prefix=domain_prefix,
            environment_scope=environment_scope,
            identity_store=identity_store,
            kms_key_arn=kms_key_arn,
            operator_role=operator_role,
            organizational_unit_ids=organizational_unit_ids,
            regions=regions,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForEnvironment")
    @builtins.classmethod
    def arn_for_environment(
        cls,
        resource: "_aws_assurance_b4a33106.IEnvironmentRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c079d3545ed87b847db1292057a525e8e65566a1a63e04f0781b69179da5f122)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForEnvironment", [resource]))

    @jsii.member(jsii_name="isCfnEnvironment")
    @builtins.classmethod
    def is_cfn_environment(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnEnvironment.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__342f1d030324ea9d4116141d998e1fe97991b061fcb820b1843bf1f2bf189e1f)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnEnvironment", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__49dbe9ef552f5c9950dcef6f714023b098941884fe0c323b921285c3d54c28e2)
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
            type_hints = cached_type_hints(_typecheckingstub__ff6d8006fe18ad98a07f36d256732cab87d976b22e4e418ce74526d944d60899)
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
        '''The timestamp when the environment was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrEnvironmentArn")
    def attr_environment_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the environment.

        :cloudformationAttribute: EnvironmentArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEnvironmentArn"))

    @builtins.property
    @jsii.member(jsii_name="attrEnvironmentId")
    def attr_environment_id(self) -> builtins.str:
        '''The unique identifier of the environment.

        :cloudformationAttribute: EnvironmentId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEnvironmentId"))

    @builtins.property
    @jsii.member(jsii_name="attrIdentityStoreApplicationArn")
    def attr_identity_store_application_arn(self) -> builtins.str:
        '''ARN of the IAM Identity Center application created and managed by AWS Assurance.

        :cloudformationAttribute: IdentityStore.ApplicationArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIdentityStoreApplicationArn"))

    @builtins.property
    @jsii.member(jsii_name="attrIdentityStoreRegion")
    def attr_identity_store_region(self) -> builtins.str:
        '''Region of the IAM Identity Center instance.

        :cloudformationAttribute: IdentityStore.Region
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIdentityStoreRegion"))

    @builtins.property
    @jsii.member(jsii_name="attrServiceRole")
    def attr_service_role(self) -> builtins.str:
        '''ARN of the IAM role AWS Assurance assumes to discover and evaluate the account's resources.

        Defaults to the AWS Assurance service-linked role.

        :cloudformationAttribute: ServiceRole
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrServiceRole"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The status of the environment.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrUpdatedAt")
    def attr_updated_at(self) -> builtins.str:
        '''The timestamp when the environment was last updated.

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
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "_aws_assurance_b4a33106.EnvironmentReference":
        '''A reference to a Environment resource.'''
        return typing.cast("_aws_assurance_b4a33106.EnvironmentReference", jsii.get(self, "environmentRef"))

    @builtins.property
    @jsii.member(jsii_name="environmentName")
    def environment_name(self) -> builtins.str:
        '''The name of the environment.'''
        return typing.cast(builtins.str, jsii.get(self, "environmentName"))

    @environment_name.setter
    def environment_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__30b71496be402a30395b2b02ab71616a264f10bc8571ab30bddf7d89ec56ff98)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentName", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''Human-readable description of the environment.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__74c828794048fa3363d557e4b9a8fc1644febd9c7de9fd6b156166fa936ce4f9)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)

    @builtins.property
    @jsii.member(jsii_name="domainPrefix")
    def domain_prefix(self) -> typing.Optional[builtins.str]:
        '''Domain prefix for the environment portal URL.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "domainPrefix"))

    @domain_prefix.setter
    def domain_prefix(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__dc6ea29c600fb163457e79b2e00450e6cd8489d745171b6243ab21c1a781f4cf)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "domainPrefix", value)

    @builtins.property
    @jsii.member(jsii_name="environmentScope")
    def environment_scope(self) -> typing.Optional[builtins.str]:
        '''The set of AWS accounts the environment evaluates.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "environmentScope"))

    @environment_scope.setter
    def environment_scope(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e6ea23b7b4d799762f0c696f0ad64e4c4ba73bfed016faf5d39134870c61dc8c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentScope", value)

    @builtins.property
    @jsii.member(jsii_name="identityStore")
    def identity_store(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.IdentityStoreProperty"]]:
        '''Identity store configuration for the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.IdentityStoreProperty"]], jsii.get(self, "identityStore"))

    @identity_store.setter
    def identity_store(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.IdentityStoreProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__680122f47e515d4f6672669d4d35569aa61d486d6445b85e549d5705e840adea)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "identityStore", value)

    @builtins.property
    @jsii.member(jsii_name="kmsKeyArn")
    def kms_key_arn(self) -> typing.Optional[builtins.str]:
        '''ARN of a customer-managed KMS key for evidence encryption.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "kmsKeyArn"))

    @kms_key_arn.setter
    def kms_key_arn(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__01ab1bf1f87888acf84b87a48ff4de797f4c3a0586f55548ef2813209b8dba0b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "kmsKeyArn", value)

    @builtins.property
    @jsii.member(jsii_name="operatorRole")
    def operator_role(self) -> typing.Optional[builtins.str]:
        '''ARN of the IAM operator role used by AWS Assurance.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "operatorRole"))

    @operator_role.setter
    def operator_role(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__83d7ce91df802a220a0048091c6d2070d1197de754c8656dfe1cabbf862d6b17)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "operatorRole", value)

    @builtins.property
    @jsii.member(jsii_name="organizationalUnitIds")
    def organizational_unit_ids(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Organizational units that narrow an organization environment's scope.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "organizationalUnitIds"))

    @organizational_unit_ids.setter
    def organizational_unit_ids(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__db851e2fe18b1808eedbe8211d0685fb53ac19ca3954d9d1b7940e660e25f6e8)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "organizationalUnitIds", value)

    @builtins.property
    @jsii.member(jsii_name="regions")
    def regions(self) -> typing.Optional[typing.List[builtins.str]]:
        '''List of AWS regions in scope for evaluation.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "regions"))

    @regions.setter
    def regions(self, value: typing.Optional[typing.List[builtins.str]]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6c8bce40966f78c346002fcc0bbb7bdfd32eed0ce320ce517de4cdf0e915fa99)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "regions", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the environment.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__241caa0d1822ae4472ab62a7154073b1cc17939ae96fa7875b2ed5489b7d164a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_assurance.CfnEnvironment.IdentityStoreProperty",
        jsii_struct_bases=[],
        name_mapping={
            "identity_center_role": "identityCenterRole",
            "instance_arn": "instanceArn",
            "application_arn": "applicationArn",
            "region": "region",
        },
    )
    class IdentityStoreProperty:
        def __init__(
            self,
            *,
            identity_center_role: builtins.str,
            instance_arn: builtins.str,
            application_arn: typing.Optional[builtins.str] = None,
            region: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Identity store configuration for the environment.

            AWS Assurance creates and manages the IAM Identity Center application on the customer's behalf.

            :param identity_center_role: IAM role assumed via Trusted Identity Propagation to vend credentials for Identity Center users.
            :param instance_arn: ARN of the customer's IAM Identity Center instance.
            :param application_arn: ARN of the IAM Identity Center application created and managed by AWS Assurance.
            :param region: Region of the IAM Identity Center instance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-assurance-environment-identitystore.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_assurance as assurance
                
                identity_store_property = assurance.CfnEnvironment.IdentityStoreProperty(
                    identity_center_role="identityCenterRole",
                    instance_arn="instanceArn",
                
                    # the properties below are optional
                    application_arn="applicationArn",
                    region="region"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__123bb4fc63b0d7e204cfef68533bbcb1b8605bd58c24cfec2e686af0b4c8d9e0)
                check_type(argname="argument identity_center_role", value=identity_center_role, expected_type=type_hints["identity_center_role"])
                check_type(argname="argument instance_arn", value=instance_arn, expected_type=type_hints["instance_arn"])
                check_type(argname="argument application_arn", value=application_arn, expected_type=type_hints["application_arn"])
                check_type(argname="argument region", value=region, expected_type=type_hints["region"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "identity_center_role": identity_center_role,
                "instance_arn": instance_arn,
            }
            if application_arn is not None:
                self._values["application_arn"] = application_arn
            if region is not None:
                self._values["region"] = region

        @builtins.property
        def identity_center_role(self) -> builtins.str:
            '''IAM role assumed via Trusted Identity Propagation to vend credentials for Identity Center users.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-assurance-environment-identitystore.html#cfn-assurance-environment-identitystore-identitycenterrole
            '''
            result = self._values.get("identity_center_role")
            assert result is not None, "Required property 'identity_center_role' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def instance_arn(self) -> builtins.str:
            '''ARN of the customer's IAM Identity Center instance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-assurance-environment-identitystore.html#cfn-assurance-environment-identitystore-instancearn
            '''
            result = self._values.get("instance_arn")
            assert result is not None, "Required property 'instance_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def application_arn(self) -> typing.Optional[builtins.str]:
            '''ARN of the IAM Identity Center application created and managed by AWS Assurance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-assurance-environment-identitystore.html#cfn-assurance-environment-identitystore-applicationarn
            '''
            result = self._values.get("application_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def region(self) -> typing.Optional[builtins.str]:
            '''Region of the IAM Identity Center instance.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-assurance-environment-identitystore.html#cfn-assurance-environment-identitystore-region
            '''
            result = self._values.get("region")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IdentityStoreProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_assurance.CfnEnvironmentProps",
    jsii_struct_bases=[],
    name_mapping={
        "environment_name": "environmentName",
        "description": "description",
        "domain_prefix": "domainPrefix",
        "environment_scope": "environmentScope",
        "identity_store": "identityStore",
        "kms_key_arn": "kmsKeyArn",
        "operator_role": "operatorRole",
        "organizational_unit_ids": "organizationalUnitIds",
        "regions": "regions",
        "tags": "tags",
    },
)
class CfnEnvironmentProps:
    def __init__(
        self,
        *,
        environment_name: builtins.str,
        description: typing.Optional[builtins.str] = None,
        domain_prefix: typing.Optional[builtins.str] = None,
        environment_scope: typing.Optional[builtins.str] = None,
        identity_store: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.IdentityStoreProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        kms_key_arn: typing.Optional[builtins.str] = None,
        operator_role: typing.Optional[builtins.str] = None,
        organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
        regions: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnEnvironment``.

        :param environment_name: The name of the environment. Constrained to alphanumeric characters, dots, underscores, and hyphens.
        :param description: Human-readable description of the environment.
        :param domain_prefix: Domain prefix for the environment portal URL. Must start with a lowercase letter, contain only lowercase letters, digits, and hyphens, and end with a lowercase letter or digit.
        :param environment_scope: The set of AWS accounts the environment evaluates. ORGANIZATION evaluates the member accounts of the caller's AWS Organization and is created in the organization's management account; SINGLE_ACCOUNT evaluates only the caller's account. Defaults to SINGLE_ACCOUNT.
        :param identity_store: Identity store configuration for the environment. AWS Assurance creates and manages the IAM Identity Center application on the customer's behalf.
        :param kms_key_arn: ARN of a customer-managed KMS key for evidence encryption.
        :param operator_role: ARN of the IAM operator role used by AWS Assurance.
        :param organizational_unit_ids: Organizational units that narrow an organization environment's scope. Omit to evaluate the entire organization.
        :param regions: List of AWS regions in scope for evaluation.
        :param tags: The tags associated with the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_assurance as assurance
            
            cfn_environment_props = assurance.CfnEnvironmentProps(
                environment_name="environmentName",
            
                # the properties below are optional
                description="description",
                domain_prefix="domainPrefix",
                environment_scope="environmentScope",
                identity_store=assurance.CfnEnvironment.IdentityStoreProperty(
                    identity_center_role="identityCenterRole",
                    instance_arn="instanceArn",
            
                    # the properties below are optional
                    application_arn="applicationArn",
                    region="region"
                ),
                kms_key_arn="kmsKeyArn",
                operator_role="operatorRole",
                organizational_unit_ids=["organizationalUnitIds"],
                regions=["regions"],
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__718cb78fd9e2d32d79d86a9884a45ec4d4a268bc3c090d992b2e30c9a1042329)
            check_type(argname="argument environment_name", value=environment_name, expected_type=type_hints["environment_name"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            check_type(argname="argument domain_prefix", value=domain_prefix, expected_type=type_hints["domain_prefix"])
            check_type(argname="argument environment_scope", value=environment_scope, expected_type=type_hints["environment_scope"])
            check_type(argname="argument identity_store", value=identity_store, expected_type=type_hints["identity_store"])
            check_type(argname="argument kms_key_arn", value=kms_key_arn, expected_type=type_hints["kms_key_arn"])
            check_type(argname="argument operator_role", value=operator_role, expected_type=type_hints["operator_role"])
            check_type(argname="argument organizational_unit_ids", value=organizational_unit_ids, expected_type=type_hints["organizational_unit_ids"])
            check_type(argname="argument regions", value=regions, expected_type=type_hints["regions"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "environment_name": environment_name,
        }
        if description is not None:
            self._values["description"] = description
        if domain_prefix is not None:
            self._values["domain_prefix"] = domain_prefix
        if environment_scope is not None:
            self._values["environment_scope"] = environment_scope
        if identity_store is not None:
            self._values["identity_store"] = identity_store
        if kms_key_arn is not None:
            self._values["kms_key_arn"] = kms_key_arn
        if operator_role is not None:
            self._values["operator_role"] = operator_role
        if organizational_unit_ids is not None:
            self._values["organizational_unit_ids"] = organizational_unit_ids
        if regions is not None:
            self._values["regions"] = regions
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def environment_name(self) -> builtins.str:
        '''The name of the environment.

        Constrained to alphanumeric characters, dots, underscores, and hyphens.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-environmentname
        '''
        result = self._values.get("environment_name")
        assert result is not None, "Required property 'environment_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''Human-readable description of the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def domain_prefix(self) -> typing.Optional[builtins.str]:
        '''Domain prefix for the environment portal URL.

        Must start with a lowercase letter, contain only lowercase letters, digits, and hyphens, and end with a lowercase letter or digit.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-domainprefix
        '''
        result = self._values.get("domain_prefix")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def environment_scope(self) -> typing.Optional[builtins.str]:
        '''The set of AWS accounts the environment evaluates.

        ORGANIZATION evaluates the member accounts of the caller's AWS Organization and is created in the organization's management account; SINGLE_ACCOUNT evaluates only the caller's account. Defaults to SINGLE_ACCOUNT.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-environmentscope
        '''
        result = self._values.get("environment_scope")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def identity_store(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.IdentityStoreProperty"]]:
        '''Identity store configuration for the environment.

        AWS Assurance creates and manages the IAM Identity Center application on the customer's behalf.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-identitystore
        '''
        result = self._values.get("identity_store")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.IdentityStoreProperty"]], result)

    @builtins.property
    def kms_key_arn(self) -> typing.Optional[builtins.str]:
        '''ARN of a customer-managed KMS key for evidence encryption.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-kmskeyarn
        '''
        result = self._values.get("kms_key_arn")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def operator_role(self) -> typing.Optional[builtins.str]:
        '''ARN of the IAM operator role used by AWS Assurance.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-operatorrole
        '''
        result = self._values.get("operator_role")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def organizational_unit_ids(self) -> typing.Optional[typing.List[builtins.str]]:
        '''Organizational units that narrow an organization environment's scope.

        Omit to evaluate the entire organization.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-organizationalunitids
        '''
        result = self._values.get("organizational_unit_ids")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def regions(self) -> typing.Optional[typing.List[builtins.str]]:
        '''List of AWS regions in scope for evaluation.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-regions
        '''
        result = self._values.get("regions")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags associated with the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-assurance-environment.html#cfn-assurance-environment-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnEnvironmentProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnEnvironment",
    "CfnEnvironmentProps",
]

publication.publish()

def _typecheckingstub__448c856862ce16e119a4e2ab71b78ec16e4e18a15cd21ec926bd99198d554569(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    environment_name: builtins.str,
    description: typing.Optional[builtins.str] = None,
    domain_prefix: typing.Optional[builtins.str] = None,
    environment_scope: typing.Optional[builtins.str] = None,
    identity_store: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.IdentityStoreProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    kms_key_arn: typing.Optional[builtins.str] = None,
    operator_role: typing.Optional[builtins.str] = None,
    organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    regions: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c079d3545ed87b847db1292057a525e8e65566a1a63e04f0781b69179da5f122(
    resource: _aws_assurance_b4a33106.IEnvironmentRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__342f1d030324ea9d4116141d998e1fe97991b061fcb820b1843bf1f2bf189e1f(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__49dbe9ef552f5c9950dcef6f714023b098941884fe0c323b921285c3d54c28e2(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ff6d8006fe18ad98a07f36d256732cab87d976b22e4e418ce74526d944d60899(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__30b71496be402a30395b2b02ab71616a264f10bc8571ab30bddf7d89ec56ff98(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__74c828794048fa3363d557e4b9a8fc1644febd9c7de9fd6b156166fa936ce4f9(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dc6ea29c600fb163457e79b2e00450e6cd8489d745171b6243ab21c1a781f4cf(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e6ea23b7b4d799762f0c696f0ad64e4c4ba73bfed016faf5d39134870c61dc8c(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__680122f47e515d4f6672669d4d35569aa61d486d6445b85e549d5705e840adea(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.IdentityStoreProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__01ab1bf1f87888acf84b87a48ff4de797f4c3a0586f55548ef2813209b8dba0b(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__83d7ce91df802a220a0048091c6d2070d1197de754c8656dfe1cabbf862d6b17(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db851e2fe18b1808eedbe8211d0685fb53ac19ca3954d9d1b7940e660e25f6e8(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6c8bce40966f78c346002fcc0bbb7bdfd32eed0ce320ce517de4cdf0e915fa99(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__241caa0d1822ae4472ab62a7154073b1cc17939ae96fa7875b2ed5489b7d164a(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__123bb4fc63b0d7e204cfef68533bbcb1b8605bd58c24cfec2e686af0b4c8d9e0(
    *,
    identity_center_role: builtins.str,
    instance_arn: builtins.str,
    application_arn: typing.Optional[builtins.str] = None,
    region: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__718cb78fd9e2d32d79d86a9884a45ec4d4a268bc3c090d992b2e30c9a1042329(
    *,
    environment_name: builtins.str,
    description: typing.Optional[builtins.str] = None,
    domain_prefix: typing.Optional[builtins.str] = None,
    environment_scope: typing.Optional[builtins.str] = None,
    identity_store: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.IdentityStoreProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    kms_key_arn: typing.Optional[builtins.str] = None,
    operator_role: typing.Optional[builtins.str] = None,
    organizational_unit_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    regions: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
