r'''
# AWS::S3Tables Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_s3tables as s3tables
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for S3Tables construct libraries](https://constructs.dev/search?q=s3tables)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::S3Tables resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_S3Tables.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::S3Tables](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_S3Tables.html).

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
    import aws_cdk.interfaces.aws_s3tables as _aws_s3tables_8ca3fb7b
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_s3tables_8ca3fb7b = _LazyImport("aws_cdk.interfaces.aws_s3tables")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.INamespaceRef)
class CfnNamespace(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnNamespace",
):
    '''Creates a namespace.

    A namespace is a logical grouping of tables within your table bucket, which you can use to organize tables. For more information, see `Create a namespace <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html>`_ in the *Amazon Simple Storage Service User Guide* .

    - **Permissions** - You must have the ``s3tables:CreateNamespace`` permission to use this operation.
    - **Cloud Development Kit** - To use S3 Tables AWS CDK constructs, add the ``@aws-cdk/aws-s3tables-alpha`` dependency with one of the following options:
    - NPM: `npm i

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-namespace.html
    :aws-cdk:

    /aws-s3tables-alpha`

    - Yarn: ``yarn add @aws-cdk/aws-s3tables-alpha``
    :cloudformationResource: AWS::S3Tables::Namespace
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        cfn_namespace = s3tables.CfnNamespace(self, "MyCfnNamespace",
            namespace="namespace",
            table_bucket_arn="tableBucketArn"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        namespace: builtins.str,
        table_bucket_arn: builtins.str,
    ) -> None:
        '''Create a new ``AWS::S3Tables::Namespace``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param namespace: The name of the namespace.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket to create the namespace in.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fd79dcff4893fe1cd3464c1f48689d2a01ad4a5eed6acfd35e21266683ab1f1c)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnNamespaceProps(
            namespace=namespace, table_bucket_arn=table_bucket_arn
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnNamespace")
    @builtins.classmethod
    def is_cfn_namespace(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnNamespace.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__295bf56d518b0fd610e3db75ec2ce0bc30b4144b11790d95753978b1a117dcb0)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnNamespace", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0dae368df5e118b03066ac5fbad3765e81aa23b31a7288aa2bb824379578614f)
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
            type_hints = cached_type_hints(_typecheckingstub__2c772aad560ab6b4e840f54665ca3a18a9fcbf362512eb78423617db138b70b0)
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
    @jsii.member(jsii_name="namespaceRef")
    def namespace_ref(self) -> "_aws_s3tables_8ca3fb7b.NamespaceReference":
        '''A reference to a Namespace resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.NamespaceReference", jsii.get(self, "namespaceRef"))

    @builtins.property
    @jsii.member(jsii_name="namespace")
    def namespace(self) -> builtins.str:
        '''The name of the namespace.'''
        return typing.cast(builtins.str, jsii.get(self, "namespace"))

    @namespace.setter
    def namespace(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__083038783d9a592008992f105965913f4b10d8bc23252afb9a929c22e7cebd06)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "namespace", value)

    @builtins.property
    @jsii.member(jsii_name="tableBucketArn")
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket to create the namespace in.'''
        return typing.cast(builtins.str, jsii.get(self, "tableBucketArn"))

    @table_bucket_arn.setter
    def table_bucket_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8560b7f29623bc1f753b1cf34442c874c6958096b39accf37244c9341879fd81)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableBucketArn", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnNamespaceProps",
    jsii_struct_bases=[],
    name_mapping={"namespace": "namespace", "table_bucket_arn": "tableBucketArn"},
)
class CfnNamespaceProps:
    def __init__(
        self,
        *,
        namespace: builtins.str,
        table_bucket_arn: builtins.str,
    ) -> None:
        '''Properties for defining a ``CfnNamespace``.

        :param namespace: The name of the namespace.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket to create the namespace in.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-namespace.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            cfn_namespace_props = s3tables.CfnNamespaceProps(
                namespace="namespace",
                table_bucket_arn="tableBucketArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5fdadc8758c9f96fac22200567c0d51cfd3e36c943cb9fa46e50cbf9abf25faf)
            check_type(argname="argument namespace", value=namespace, expected_type=type_hints["namespace"])
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "namespace": namespace,
            "table_bucket_arn": table_bucket_arn,
        }

    @builtins.property
    def namespace(self) -> builtins.str:
        '''The name of the namespace.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-namespace.html#cfn-s3tables-namespace-namespace
        '''
        result = self._values.get("namespace")
        assert result is not None, "Required property 'namespace' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket to create the namespace in.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-namespace.html#cfn-s3tables-namespace-tablebucketarn
        '''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnNamespaceProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.IStorageLensRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnStorageLens(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens",
):
    '''Resource Type definition for AWS::S3Tables::StorageLens.

    Creates an S3 Storage Lens configuration for table buckets.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html
    :cloudformationResource: AWS::S3Tables::StorageLens
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        cfn_storage_lens = s3tables.CfnStorageLens(self, "MyCfnStorageLens",
            advanced_metrics_categories=["advancedMetricsCategories"],
            is_enabled=False,
            storage_lens_configuration_id="storageLensConfigurationId",
        
            # the properties below are optional
            aws_org=s3tables.CfnStorageLens.AwsOrgProperty(
                arn="arn"
            ),
            data_export=s3tables.CfnStorageLens.DataExportProperty(
                cloud_watch_metrics=s3tables.CfnStorageLens.CloudWatchMetricsProperty(
                    is_enabled=False
                ),
                s3_bucket_destination=s3tables.CfnStorageLens.S3BucketDestinationProperty(
                    account_id="accountId",
                    arn="arn",
                    format="format",
                    output_schema_version="outputSchemaVersion",
        
                    # the properties below are optional
                    encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                        sse_algorithm="sseAlgorithm",
        
                        # the properties below are optional
                        kms_key_arn="kmsKeyArn"
                    ),
                    prefix="prefix"
                ),
                storage_lens_table_destination=s3tables.CfnStorageLens.StorageLensTableDestinationProperty(
                    is_enabled=False,
        
                    # the properties below are optional
                    encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                        sse_algorithm="sseAlgorithm",
        
                        # the properties below are optional
                        kms_key_arn="kmsKeyArn"
                    )
                )
            ),
            exclude=s3tables.CfnStorageLens.StorageLensScopeProperty(
                regions=["regions"],
                table_buckets=["tableBuckets"]
            ),
            include=s3tables.CfnStorageLens.StorageLensScopeProperty(
                regions=["regions"],
                table_buckets=["tableBuckets"]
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
        advanced_metrics_categories: typing.Sequence[builtins.str],
        is_enabled: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
        storage_lens_configuration_id: builtins.str,
        aws_org: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.AwsOrgProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        data_export: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.DataExportProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        exclude: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.StorageLensScopeProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        include: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.StorageLensScopeProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::S3Tables::StorageLens``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param advanced_metrics_categories: The advanced metrics categories enabled for the Storage Lens configuration. An empty list enables free metrics only.
        :param is_enabled: Indicates whether the Storage Lens configuration is enabled.
        :param storage_lens_configuration_id: The customer-provided identifier of the Storage Lens configuration. Unique within the account and region.
        :param aws_org: Specifies the AWS Organization for an organization-level Storage Lens configuration.
        :param data_export: Specifies where Storage Lens metrics are exported.
        :param exclude: Specifies a set of table buckets and regions that scope the Storage Lens configuration. Include and Exclude cannot both be set.
        :param include: Specifies a set of table buckets and regions that scope the Storage Lens configuration. Include and Exclude cannot both be set.
        :param tags: User tags (key-value pairs) to associate with the Storage Lens configuration.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7b26af754812a7d1babe18be1f2518b83e5ead57e2c9d4d704e63574839a071c)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnStorageLensProps(
            advanced_metrics_categories=advanced_metrics_categories,
            is_enabled=is_enabled,
            storage_lens_configuration_id=storage_lens_configuration_id,
            aws_org=aws_org,
            data_export=data_export,
            exclude=exclude,
            include=include,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForStorageLens")
    @builtins.classmethod
    def arn_for_storage_lens(
        cls,
        resource: "_aws_s3tables_8ca3fb7b.IStorageLensRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__501f6fad5675adc95f8a536168bb587b86d70242be809b32c279e4bf81509687)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForStorageLens", [resource]))

    @jsii.member(jsii_name="isCfnStorageLens")
    @builtins.classmethod
    def is_cfn_storage_lens(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnStorageLens.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0cd76a29c76d8d98df87a90f53e8925ef30a6605feef815980395dd7e3b0c552)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnStorageLens", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8c4b115e73c8b0c260a55443ae6b3e13b4d7f5aec9d5389e14368ebde8e672e0)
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
            type_hints = cached_type_hints(_typecheckingstub__a520ad7af2bb37200ef9724d7a69d388b375b6027848136ebdb800a7933c4812)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrStorageLensArn")
    def attr_storage_lens_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the Storage Lens configuration.

        :cloudformationAttribute: StorageLensArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStorageLensArn"))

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
    @jsii.member(jsii_name="storageLensRef")
    def storage_lens_ref(self) -> "_aws_s3tables_8ca3fb7b.StorageLensReference":
        '''A reference to a StorageLens resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.StorageLensReference", jsii.get(self, "storageLensRef"))

    @builtins.property
    @jsii.member(jsii_name="advancedMetricsCategories")
    def advanced_metrics_categories(self) -> typing.List[builtins.str]:
        '''The advanced metrics categories enabled for the Storage Lens configuration.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "advancedMetricsCategories"))

    @advanced_metrics_categories.setter
    def advanced_metrics_categories(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3354f01636fd7518a7db15459e210cadcf2528023110b56c2a0a753f7c75ce49)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "advancedMetricsCategories", value)

    @builtins.property
    @jsii.member(jsii_name="isEnabled")
    def is_enabled(
        self,
    ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
        '''Indicates whether the Storage Lens configuration is enabled.'''
        return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], jsii.get(self, "isEnabled"))

    @is_enabled.setter
    def is_enabled(
        self,
        value: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1c04d717f1aead1c7ecc86d387f188441f8ad990987052b31fc949b8c77ab864)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="storageLensConfigurationId")
    def storage_lens_configuration_id(self) -> builtins.str:
        '''The customer-provided identifier of the Storage Lens configuration.'''
        return typing.cast(builtins.str, jsii.get(self, "storageLensConfigurationId"))

    @storage_lens_configuration_id.setter
    def storage_lens_configuration_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f33c863b38197cc309816c062005f4066b2474489eafed07645084c1c84273f7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "storageLensConfigurationId", value)

    @builtins.property
    @jsii.member(jsii_name="awsOrg")
    def aws_org(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.AwsOrgProperty"]]:
        '''Specifies the AWS Organization for an organization-level Storage Lens configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.AwsOrgProperty"]], jsii.get(self, "awsOrg"))

    @aws_org.setter
    def aws_org(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.AwsOrgProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d59bf6bb4218d6e4be0cd410374ee9fa3e79c1b1d0dde47e270242d42613d26c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "awsOrg", value)

    @builtins.property
    @jsii.member(jsii_name="dataExport")
    def data_export(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.DataExportProperty"]]:
        '''Specifies where Storage Lens metrics are exported.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.DataExportProperty"]], jsii.get(self, "dataExport"))

    @data_export.setter
    def data_export(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.DataExportProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a5a0c25ea75049e721308e291b9da0e09197476f4594591e3161224a3d479653)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dataExport", value)

    @builtins.property
    @jsii.member(jsii_name="exclude")
    def exclude(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]]:
        '''Specifies a set of table buckets and regions that scope the Storage Lens configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]], jsii.get(self, "exclude"))

    @exclude.setter
    def exclude(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__199d792914a7066e4d2d94b26c892b0a2e44848f379e45937719b036fc8f7fe0)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "exclude", value)

    @builtins.property
    @jsii.member(jsii_name="include")
    def include(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]]:
        '''Specifies a set of table buckets and regions that scope the Storage Lens configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]], jsii.get(self, "include"))

    @include.setter
    def include(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0721b0fbf069fe0fadc2ecfe76b20ce1481017bd8382e306d8a297ab3d36da55)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "include", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the Storage Lens configuration.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__af89c71e39defca9bfe6850365264158e8315628687f3c4fe40a934e8bb0e9f7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.AwsOrgProperty",
        jsii_struct_bases=[],
        name_mapping={"arn": "arn"},
    )
    class AwsOrgProperty:
        def __init__(self, *, arn: builtins.str) -> None:
            '''Specifies the AWS Organization for an organization-level Storage Lens configuration.

            :param arn: The ARN of the AWS Organization.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-awsorg.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                aws_org_property = s3tables.CfnStorageLens.AwsOrgProperty(
                    arn="arn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0919fe5799f31ecdbe7a6e215952456d4651aba0e6dc6fb49536432187feaf49)
                check_type(argname="argument arn", value=arn, expected_type=type_hints["arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "arn": arn,
            }

        @builtins.property
        def arn(self) -> builtins.str:
            '''The ARN of the AWS Organization.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-awsorg.html#cfn-s3tables-storagelens-awsorg-arn
            '''
            result = self._values.get("arn")
            assert result is not None, "Required property 'arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AwsOrgProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.CloudWatchMetricsProperty",
        jsii_struct_bases=[],
        name_mapping={"is_enabled": "isEnabled"},
    )
    class CloudWatchMetricsProperty:
        def __init__(
            self,
            *,
            is_enabled: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
        ) -> None:
            '''Specifies whether Storage Lens metrics are published to CloudWatch.

            :param is_enabled: Indicates whether CloudWatch publishing is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-cloudwatchmetrics.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                cloud_watch_metrics_property = s3tables.CfnStorageLens.CloudWatchMetricsProperty(
                    is_enabled=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__5ab1652d1d444d3f1b250464c61093c8053fbe9edbaed28aa8e3ed7b3a308185)
                check_type(argname="argument is_enabled", value=is_enabled, expected_type=type_hints["is_enabled"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "is_enabled": is_enabled,
            }

        @builtins.property
        def is_enabled(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Indicates whether CloudWatch publishing is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-cloudwatchmetrics.html#cfn-s3tables-storagelens-cloudwatchmetrics-isenabled
            '''
            result = self._values.get("is_enabled")
            assert result is not None, "Required property 'is_enabled' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CloudWatchMetricsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.DataExportProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_metrics": "cloudWatchMetrics",
            "s3_bucket_destination": "s3BucketDestination",
            "storage_lens_table_destination": "storageLensTableDestination",
        },
    )
    class DataExportProperty:
        def __init__(
            self,
            *,
            cloud_watch_metrics: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.CloudWatchMetricsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_bucket_destination: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.S3BucketDestinationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            storage_lens_table_destination: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.StorageLensTableDestinationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Specifies where Storage Lens metrics are exported.

            :param cloud_watch_metrics: Specifies whether Storage Lens metrics are published to CloudWatch.
            :param s3_bucket_destination: Specifies the general purpose S3 bucket destination for the Storage Lens metrics export.
            :param storage_lens_table_destination: Specifies whether Storage Lens metrics are exported to S3 Tables in the account.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-dataexport.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                data_export_property = s3tables.CfnStorageLens.DataExportProperty(
                    cloud_watch_metrics=s3tables.CfnStorageLens.CloudWatchMetricsProperty(
                        is_enabled=False
                    ),
                    s3_bucket_destination=s3tables.CfnStorageLens.S3BucketDestinationProperty(
                        account_id="accountId",
                        arn="arn",
                        format="format",
                        output_schema_version="outputSchemaVersion",
                
                        # the properties below are optional
                        encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                            sse_algorithm="sseAlgorithm",
                
                            # the properties below are optional
                            kms_key_arn="kmsKeyArn"
                        ),
                        prefix="prefix"
                    ),
                    storage_lens_table_destination=s3tables.CfnStorageLens.StorageLensTableDestinationProperty(
                        is_enabled=False,
                
                        # the properties below are optional
                        encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                            sse_algorithm="sseAlgorithm",
                
                            # the properties below are optional
                            kms_key_arn="kmsKeyArn"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7fcab3a926b943047735e4fb89d714ea2073d47563876b9f4fe36431c06e7ac4)
                check_type(argname="argument cloud_watch_metrics", value=cloud_watch_metrics, expected_type=type_hints["cloud_watch_metrics"])
                check_type(argname="argument s3_bucket_destination", value=s3_bucket_destination, expected_type=type_hints["s3_bucket_destination"])
                check_type(argname="argument storage_lens_table_destination", value=storage_lens_table_destination, expected_type=type_hints["storage_lens_table_destination"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_metrics is not None:
                self._values["cloud_watch_metrics"] = cloud_watch_metrics
            if s3_bucket_destination is not None:
                self._values["s3_bucket_destination"] = s3_bucket_destination
            if storage_lens_table_destination is not None:
                self._values["storage_lens_table_destination"] = storage_lens_table_destination

        @builtins.property
        def cloud_watch_metrics(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.CloudWatchMetricsProperty"]]:
            '''Specifies whether Storage Lens metrics are published to CloudWatch.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-dataexport.html#cfn-s3tables-storagelens-dataexport-cloudwatchmetrics
            '''
            result = self._values.get("cloud_watch_metrics")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.CloudWatchMetricsProperty"]], result)

        @builtins.property
        def s3_bucket_destination(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.S3BucketDestinationProperty"]]:
            '''Specifies the general purpose S3 bucket destination for the Storage Lens metrics export.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-dataexport.html#cfn-s3tables-storagelens-dataexport-s3bucketdestination
            '''
            result = self._values.get("s3_bucket_destination")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.S3BucketDestinationProperty"]], result)

        @builtins.property
        def storage_lens_table_destination(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensTableDestinationProperty"]]:
            '''Specifies whether Storage Lens metrics are exported to S3 Tables in the account.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-dataexport.html#cfn-s3tables-storagelens-dataexport-storagelenstabledestination
            '''
            result = self._values.get("storage_lens_table_destination")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensTableDestinationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DataExportProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.EncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"sse_algorithm": "sseAlgorithm", "kms_key_arn": "kmsKeyArn"},
    )
    class EncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            sse_algorithm: builtins.str,
            kms_key_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Specifies encryption settings for an export destination.

            :param sse_algorithm: Server-side encryption algorithm.
            :param kms_key_arn: ARN of the KMS key to use for encryption.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-encryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                encryption_configuration_property = s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                    sse_algorithm="sseAlgorithm",
                
                    # the properties below are optional
                    kms_key_arn="kmsKeyArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1adae6bc6f4165b3e9ec8300ec372fab93c9baee3bc1f91695877a5afc23b63c)
                check_type(argname="argument sse_algorithm", value=sse_algorithm, expected_type=type_hints["sse_algorithm"])
                check_type(argname="argument kms_key_arn", value=kms_key_arn, expected_type=type_hints["kms_key_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "sse_algorithm": sse_algorithm,
            }
            if kms_key_arn is not None:
                self._values["kms_key_arn"] = kms_key_arn

        @builtins.property
        def sse_algorithm(self) -> builtins.str:
            '''Server-side encryption algorithm.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-encryptionconfiguration.html#cfn-s3tables-storagelens-encryptionconfiguration-ssealgorithm
            '''
            result = self._values.get("sse_algorithm")
            assert result is not None, "Required property 'sse_algorithm' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def kms_key_arn(self) -> typing.Optional[builtins.str]:
            '''ARN of the KMS key to use for encryption.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-encryptionconfiguration.html#cfn-s3tables-storagelens-encryptionconfiguration-kmskeyarn
            '''
            result = self._values.get("kms_key_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.S3BucketDestinationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "account_id": "accountId",
            "arn": "arn",
            "format": "format",
            "output_schema_version": "outputSchemaVersion",
            "encryption": "encryption",
            "prefix": "prefix",
        },
    )
    class S3BucketDestinationProperty:
        def __init__(
            self,
            *,
            account_id: builtins.str,
            arn: builtins.str,
            format: builtins.str,
            output_schema_version: builtins.str,
            encryption: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            prefix: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Specifies the general purpose S3 bucket destination for the Storage Lens metrics export.

            :param account_id: The AWS account ID that owns the destination bucket. Must match the account that owns the Storage Lens configuration.
            :param arn: The ARN of the destination bucket.
            :param format: The export format.
            :param output_schema_version: The schema version of the export file.
            :param encryption: Specifies encryption settings for an export destination.
            :param prefix: The prefix under which the export is written.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                s3_bucket_destination_property = s3tables.CfnStorageLens.S3BucketDestinationProperty(
                    account_id="accountId",
                    arn="arn",
                    format="format",
                    output_schema_version="outputSchemaVersion",
                
                    # the properties below are optional
                    encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                        sse_algorithm="sseAlgorithm",
                
                        # the properties below are optional
                        kms_key_arn="kmsKeyArn"
                    ),
                    prefix="prefix"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4392aa88360dcf140dd990dbd16d7423991842ebc123f600b6c1be835ae70d37)
                check_type(argname="argument account_id", value=account_id, expected_type=type_hints["account_id"])
                check_type(argname="argument arn", value=arn, expected_type=type_hints["arn"])
                check_type(argname="argument format", value=format, expected_type=type_hints["format"])
                check_type(argname="argument output_schema_version", value=output_schema_version, expected_type=type_hints["output_schema_version"])
                check_type(argname="argument encryption", value=encryption, expected_type=type_hints["encryption"])
                check_type(argname="argument prefix", value=prefix, expected_type=type_hints["prefix"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "account_id": account_id,
                "arn": arn,
                "format": format,
                "output_schema_version": output_schema_version,
            }
            if encryption is not None:
                self._values["encryption"] = encryption
            if prefix is not None:
                self._values["prefix"] = prefix

        @builtins.property
        def account_id(self) -> builtins.str:
            '''The AWS account ID that owns the destination bucket.

            Must match the account that owns the Storage Lens configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-accountid
            '''
            result = self._values.get("account_id")
            assert result is not None, "Required property 'account_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def arn(self) -> builtins.str:
            '''The ARN of the destination bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-arn
            '''
            result = self._values.get("arn")
            assert result is not None, "Required property 'arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def format(self) -> builtins.str:
            '''The export format.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-format
            '''
            result = self._values.get("format")
            assert result is not None, "Required property 'format' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def output_schema_version(self) -> builtins.str:
            '''The schema version of the export file.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-outputschemaversion
            '''
            result = self._values.get("output_schema_version")
            assert result is not None, "Required property 'output_schema_version' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def encryption(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.EncryptionConfigurationProperty"]]:
            '''Specifies encryption settings for an export destination.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-encryption
            '''
            result = self._values.get("encryption")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.EncryptionConfigurationProperty"]], result)

        @builtins.property
        def prefix(self) -> typing.Optional[builtins.str]:
            '''The prefix under which the export is written.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-s3bucketdestination.html#cfn-s3tables-storagelens-s3bucketdestination-prefix
            '''
            result = self._values.get("prefix")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "S3BucketDestinationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.StorageLensScopeProperty",
        jsii_struct_bases=[],
        name_mapping={"regions": "regions", "table_buckets": "tableBuckets"},
    )
    class StorageLensScopeProperty:
        def __init__(
            self,
            *,
            regions: typing.Optional[typing.Sequence[builtins.str]] = None,
            table_buckets: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''Specifies a set of table buckets and regions that scope the Storage Lens configuration.

            Include and Exclude cannot both be set.

            :param regions: The list of AWS Regions.
            :param table_buckets: The list of table bucket ARNs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelensscope.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                storage_lens_scope_property = s3tables.CfnStorageLens.StorageLensScopeProperty(
                    regions=["regions"],
                    table_buckets=["tableBuckets"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1dab30419147ee651a54e16afd2f0efafa9b1b3a98cc6dfdd930a6740403b74c)
                check_type(argname="argument regions", value=regions, expected_type=type_hints["regions"])
                check_type(argname="argument table_buckets", value=table_buckets, expected_type=type_hints["table_buckets"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if regions is not None:
                self._values["regions"] = regions
            if table_buckets is not None:
                self._values["table_buckets"] = table_buckets

        @builtins.property
        def regions(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The list of AWS Regions.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelensscope.html#cfn-s3tables-storagelens-storagelensscope-regions
            '''
            result = self._values.get("regions")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def table_buckets(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The list of table bucket ARNs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelensscope.html#cfn-s3tables-storagelens-storagelensscope-tablebuckets
            '''
            result = self._values.get("table_buckets")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StorageLensScopeProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLens.StorageLensTableDestinationProperty",
        jsii_struct_bases=[],
        name_mapping={"is_enabled": "isEnabled", "encryption": "encryption"},
    )
    class StorageLensTableDestinationProperty:
        def __init__(
            self,
            *,
            is_enabled: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            encryption: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Specifies whether Storage Lens metrics are exported to S3 Tables in the account.

            :param is_enabled: Indicates whether the S3 Tables export is enabled.
            :param encryption: Specifies encryption settings for an export destination.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelenstabledestination.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                storage_lens_table_destination_property = s3tables.CfnStorageLens.StorageLensTableDestinationProperty(
                    is_enabled=False,
                
                    # the properties below are optional
                    encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                        sse_algorithm="sseAlgorithm",
                
                        # the properties below are optional
                        kms_key_arn="kmsKeyArn"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__61ecb103824764d1cd8ce93fe5218eaaed3dd3ead3209aca0dd9f9383264305f)
                check_type(argname="argument is_enabled", value=is_enabled, expected_type=type_hints["is_enabled"])
                check_type(argname="argument encryption", value=encryption, expected_type=type_hints["encryption"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "is_enabled": is_enabled,
            }
            if encryption is not None:
                self._values["encryption"] = encryption

        @builtins.property
        def is_enabled(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''Indicates whether the S3 Tables export is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelenstabledestination.html#cfn-s3tables-storagelens-storagelenstabledestination-isenabled
            '''
            result = self._values.get("is_enabled")
            assert result is not None, "Required property 'is_enabled' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def encryption(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.EncryptionConfigurationProperty"]]:
            '''Specifies encryption settings for an export destination.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-storagelens-storagelenstabledestination.html#cfn-s3tables-storagelens-storagelenstabledestination-encryption
            '''
            result = self._values.get("encryption")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.EncryptionConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StorageLensTableDestinationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnStorageLensProps",
    jsii_struct_bases=[],
    name_mapping={
        "advanced_metrics_categories": "advancedMetricsCategories",
        "is_enabled": "isEnabled",
        "storage_lens_configuration_id": "storageLensConfigurationId",
        "aws_org": "awsOrg",
        "data_export": "dataExport",
        "exclude": "exclude",
        "include": "include",
        "tags": "tags",
    },
)
class CfnStorageLensProps:
    def __init__(
        self,
        *,
        advanced_metrics_categories: typing.Sequence[builtins.str],
        is_enabled: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
        storage_lens_configuration_id: builtins.str,
        aws_org: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.AwsOrgProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        data_export: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.DataExportProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        exclude: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.StorageLensScopeProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        include: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnStorageLens.StorageLensScopeProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnStorageLens``.

        :param advanced_metrics_categories: The advanced metrics categories enabled for the Storage Lens configuration. An empty list enables free metrics only.
        :param is_enabled: Indicates whether the Storage Lens configuration is enabled.
        :param storage_lens_configuration_id: The customer-provided identifier of the Storage Lens configuration. Unique within the account and region.
        :param aws_org: Specifies the AWS Organization for an organization-level Storage Lens configuration.
        :param data_export: Specifies where Storage Lens metrics are exported.
        :param exclude: Specifies a set of table buckets and regions that scope the Storage Lens configuration. Include and Exclude cannot both be set.
        :param include: Specifies a set of table buckets and regions that scope the Storage Lens configuration. Include and Exclude cannot both be set.
        :param tags: User tags (key-value pairs) to associate with the Storage Lens configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            cfn_storage_lens_props = s3tables.CfnStorageLensProps(
                advanced_metrics_categories=["advancedMetricsCategories"],
                is_enabled=False,
                storage_lens_configuration_id="storageLensConfigurationId",
            
                # the properties below are optional
                aws_org=s3tables.CfnStorageLens.AwsOrgProperty(
                    arn="arn"
                ),
                data_export=s3tables.CfnStorageLens.DataExportProperty(
                    cloud_watch_metrics=s3tables.CfnStorageLens.CloudWatchMetricsProperty(
                        is_enabled=False
                    ),
                    s3_bucket_destination=s3tables.CfnStorageLens.S3BucketDestinationProperty(
                        account_id="accountId",
                        arn="arn",
                        format="format",
                        output_schema_version="outputSchemaVersion",
            
                        # the properties below are optional
                        encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                            sse_algorithm="sseAlgorithm",
            
                            # the properties below are optional
                            kms_key_arn="kmsKeyArn"
                        ),
                        prefix="prefix"
                    ),
                    storage_lens_table_destination=s3tables.CfnStorageLens.StorageLensTableDestinationProperty(
                        is_enabled=False,
            
                        # the properties below are optional
                        encryption=s3tables.CfnStorageLens.EncryptionConfigurationProperty(
                            sse_algorithm="sseAlgorithm",
            
                            # the properties below are optional
                            kms_key_arn="kmsKeyArn"
                        )
                    )
                ),
                exclude=s3tables.CfnStorageLens.StorageLensScopeProperty(
                    regions=["regions"],
                    table_buckets=["tableBuckets"]
                ),
                include=s3tables.CfnStorageLens.StorageLensScopeProperty(
                    regions=["regions"],
                    table_buckets=["tableBuckets"]
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3cc95218eb2c3d3860b2ce2c3aba6e8498222663c3eeeb01a0c3d9332de51571)
            check_type(argname="argument advanced_metrics_categories", value=advanced_metrics_categories, expected_type=type_hints["advanced_metrics_categories"])
            check_type(argname="argument is_enabled", value=is_enabled, expected_type=type_hints["is_enabled"])
            check_type(argname="argument storage_lens_configuration_id", value=storage_lens_configuration_id, expected_type=type_hints["storage_lens_configuration_id"])
            check_type(argname="argument aws_org", value=aws_org, expected_type=type_hints["aws_org"])
            check_type(argname="argument data_export", value=data_export, expected_type=type_hints["data_export"])
            check_type(argname="argument exclude", value=exclude, expected_type=type_hints["exclude"])
            check_type(argname="argument include", value=include, expected_type=type_hints["include"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "advanced_metrics_categories": advanced_metrics_categories,
            "is_enabled": is_enabled,
            "storage_lens_configuration_id": storage_lens_configuration_id,
        }
        if aws_org is not None:
            self._values["aws_org"] = aws_org
        if data_export is not None:
            self._values["data_export"] = data_export
        if exclude is not None:
            self._values["exclude"] = exclude
        if include is not None:
            self._values["include"] = include
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def advanced_metrics_categories(self) -> typing.List[builtins.str]:
        '''The advanced metrics categories enabled for the Storage Lens configuration.

        An empty list enables free metrics only.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-advancedmetricscategories
        '''
        result = self._values.get("advanced_metrics_categories")
        assert result is not None, "Required property 'advanced_metrics_categories' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def is_enabled(
        self,
    ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
        '''Indicates whether the Storage Lens configuration is enabled.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-isenabled
        '''
        result = self._values.get("is_enabled")
        assert result is not None, "Required property 'is_enabled' is missing"
        return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

    @builtins.property
    def storage_lens_configuration_id(self) -> builtins.str:
        '''The customer-provided identifier of the Storage Lens configuration.

        Unique within the account and region.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-storagelensconfigurationid
        '''
        result = self._values.get("storage_lens_configuration_id")
        assert result is not None, "Required property 'storage_lens_configuration_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def aws_org(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.AwsOrgProperty"]]:
        '''Specifies the AWS Organization for an organization-level Storage Lens configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-awsorg
        '''
        result = self._values.get("aws_org")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.AwsOrgProperty"]], result)

    @builtins.property
    def data_export(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.DataExportProperty"]]:
        '''Specifies where Storage Lens metrics are exported.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-dataexport
        '''
        result = self._values.get("data_export")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.DataExportProperty"]], result)

    @builtins.property
    def exclude(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]]:
        '''Specifies a set of table buckets and regions that scope the Storage Lens configuration.

        Include and Exclude cannot both be set.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-exclude
        '''
        result = self._values.get("exclude")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]], result)

    @builtins.property
    def include(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]]:
        '''Specifies a set of table buckets and regions that scope the Storage Lens configuration.

        Include and Exclude cannot both be set.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-include
        '''
        result = self._values.get("include")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnStorageLens.StorageLensScopeProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the Storage Lens configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-storagelens.html#cfn-s3tables-storagelens-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnStorageLensProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.ITableRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnTable(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTable",
):
    '''Creates a new table associated with the given namespace in a table bucket.

    For more information, see `Creating an Amazon S3 table <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html>`_ in the *Amazon Simple Storage Service User Guide* .

    - **Permissions** - - You must have the ``s3tables:CreateTable`` permission to use this operation.
    - If you use this operation with the optional ``metadata`` request parameter you must have the ``s3tables:PutTableData`` permission.
    - If you use this operation with the optional ``encryptionConfiguration`` request parameter you must have the ``s3tables:PutTableEncryption`` permission.

    .. epigraph::

       Additionally, If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see `Permissions requirements for S3 Tables SSE-KMS encryption <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html>`_ .

    - **Cloud Development Kit** - To use S3 Tables AWS CDK constructs, add the ``@aws-cdk/aws-s3tables-alpha`` dependency with one of the following options:
    - NPM: `npm i

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html
    :aws-cdk:

    /aws-s3tables-alpha`

    - Yarn: ``yarn add @aws-cdk/aws-s3tables-alpha``
    :cloudformationResource: AWS::S3Tables::Table
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        # type: Any
        
        cfn_table = s3tables.CfnTable(self, "MyCfnTable",
            namespace="namespace",
            open_table_format="openTableFormat",
            table_bucket_arn="tableBucketArn",
            table_name="tableName",
        
            # the properties below are optional
            compaction=s3tables.CfnTable.CompactionProperty(
                status="status",
                target_file_size_mb=123
            ),
            iceberg_metadata=s3tables.CfnTable.IcebergMetadataProperty(
                iceberg_partition_spec=s3tables.CfnTable.IcebergPartitionSpecProperty(
                    fields=[s3tables.CfnTable.IcebergPartitionFieldProperty(
                        name="name",
                        source_id=123,
                        transform="transform",
        
                        # the properties below are optional
                        field_id=123
                    )],
        
                    # the properties below are optional
                    spec_id=123
                ),
                iceberg_schema=s3tables.CfnTable.IcebergSchemaProperty(
                    schema_field_list=[s3tables.CfnTable.SchemaFieldProperty(
                        name="name",
                        type="type",
        
                        # the properties below are optional
                        id=123,
                        required=False
                    )]
                ),
                iceberg_schema_v2=s3tables.CfnTable.IcebergSchemaV2Property(
                    schema_v2_field_list=[s3tables.CfnTable.SchemaV2FieldProperty(
                        id=123,
                        name="name",
                        required=False,
                        type=type,
        
                        # the properties below are optional
                        doc="doc"
                    )],
                    schema_v2_field_type="schemaV2FieldType",
        
                    # the properties below are optional
                    identifier_field_ids=[123],
                    schema_id=123
                ),
                iceberg_sort_order=s3tables.CfnTable.IcebergSortOrderProperty(
                    fields=[s3tables.CfnTable.IcebergSortFieldProperty(
                        direction="direction",
                        null_order="nullOrder",
                        source_id=123,
                        transform="transform"
                    )],
        
                    # the properties below are optional
                    order_id=123
                ),
                table_properties={
                    "table_properties_key": "tableProperties"
                }
            ),
            snapshot_management=s3tables.CfnTable.SnapshotManagementProperty(
                max_snapshot_age_hours=123,
                min_snapshots_to_keep=123,
                status="status"
            ),
            storage_class_configuration=s3tables.CfnTable.StorageClassConfigurationProperty(
                storage_class="storageClass"
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            without_metadata="withoutMetadata"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        namespace: builtins.str,
        open_table_format: builtins.str,
        table_bucket_arn: builtins.str,
        table_name: builtins.str,
        compaction: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.CompactionProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        iceberg_metadata: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergMetadataProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        snapshot_management: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.SnapshotManagementProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        storage_class_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.StorageClassConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        without_metadata: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::S3Tables::Table``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param namespace: The name of the namespace.
        :param open_table_format: The format of the table.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket to create the table in.
        :param table_name: The name for the table.
        :param compaction: Contains details about the compaction settings for an Iceberg table.
        :param iceberg_metadata: Contains details about the metadata for an Iceberg table.
        :param snapshot_management: Contains details about the Iceberg snapshot management settings for the table.
        :param storage_class_configuration: The configuration details for the storage class of tables or table buckets. This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.
        :param tags: User tags (key-value pairs) to associate with the table.
        :param without_metadata: Indicates that you don't want to specify a schema for the table. This property is mutually exclusive to ``IcebergMetadata`` , and its only possible value is ``Yes`` .
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9cb6d8b27037c33c46017d3b0b00b52a14bbd8c0a922c03aca7fff9e327b1420)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnTableProps(
            namespace=namespace,
            open_table_format=open_table_format,
            table_bucket_arn=table_bucket_arn,
            table_name=table_name,
            compaction=compaction,
            iceberg_metadata=iceberg_metadata,
            snapshot_management=snapshot_management,
            storage_class_configuration=storage_class_configuration,
            tags=tags,
            without_metadata=without_metadata,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForTable")
    @builtins.classmethod
    def arn_for_table(
        cls,
        resource: "_aws_s3tables_8ca3fb7b.ITableRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__90678bca5485582dd203485c7393151852489f6571bf2d72fc9fb12fc577a089)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForTable", [resource]))

    @jsii.member(jsii_name="isCfnTable")
    @builtins.classmethod
    def is_cfn_table(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnTable.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__00e16efe404e37a7e831b6239054ba4d8d2c0d6396f13edb1491f10b51492493)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnTable", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8e9f0a1074447de044514c7c1b5b2cca167912d3e02c228b501f3cc4c1b09a6f)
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
            type_hints = cached_type_hints(_typecheckingstub__a82da714fe9043c593e17c8af3ba9310ce4d043a6843c815aa933a3f004a6d5a)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrTableArn")
    def attr_table_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table.

        :cloudformationAttribute: TableARN
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTableArn"))

    @builtins.property
    @jsii.member(jsii_name="attrVersionToken")
    def attr_version_token(self) -> builtins.str:
        '''The version token of the table.

        :cloudformationAttribute: VersionToken
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrVersionToken"))

    @builtins.property
    @jsii.member(jsii_name="attrWarehouseLocation")
    def attr_warehouse_location(self) -> builtins.str:
        '''The warehouse location of the table.

        :cloudformationAttribute: WarehouseLocation
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrWarehouseLocation"))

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
    @jsii.member(jsii_name="tableRef")
    def table_ref(self) -> "_aws_s3tables_8ca3fb7b.TableReference":
        '''A reference to a Table resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.TableReference", jsii.get(self, "tableRef"))

    @builtins.property
    @jsii.member(jsii_name="namespace")
    def namespace(self) -> builtins.str:
        '''The name of the namespace.'''
        return typing.cast(builtins.str, jsii.get(self, "namespace"))

    @namespace.setter
    def namespace(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fb40731dfd6256164661895ce0f48c78b8e18c58fb7f27fbb73a3ce7c916c1df)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "namespace", value)

    @builtins.property
    @jsii.member(jsii_name="openTableFormat")
    def open_table_format(self) -> builtins.str:
        '''The format of the table.'''
        return typing.cast(builtins.str, jsii.get(self, "openTableFormat"))

    @open_table_format.setter
    def open_table_format(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5892a05d87447cee97d5ab4f41ddb7d6837df87a8b4e6b9d577c79cfe927180a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "openTableFormat", value)

    @builtins.property
    @jsii.member(jsii_name="tableBucketArn")
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket to create the table in.'''
        return typing.cast(builtins.str, jsii.get(self, "tableBucketArn"))

    @table_bucket_arn.setter
    def table_bucket_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7ad6ac8e43e44c04006a5ef80e152c8effbbdb7bf127bd063a6b732c4ee1f9a9)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableBucketArn", value)

    @builtins.property
    @jsii.member(jsii_name="tableName")
    def table_name(self) -> builtins.str:
        '''The name for the table.'''
        return typing.cast(builtins.str, jsii.get(self, "tableName"))

    @table_name.setter
    def table_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f410c91375a77f7ed3b5736522dbfb254643b931cd30ea49af6d7d51d9c5ddc5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableName", value)

    @builtins.property
    @jsii.member(jsii_name="compaction")
    def compaction(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.CompactionProperty"]]:
        '''Contains details about the compaction settings for an Iceberg table.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.CompactionProperty"]], jsii.get(self, "compaction"))

    @compaction.setter
    def compaction(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.CompactionProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4ff6f95f778b64c53b87dfe6f8a117fa9d1583584d475eef7586c75859dcb219)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "compaction", value)

    @builtins.property
    @jsii.member(jsii_name="icebergMetadata")
    def iceberg_metadata(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergMetadataProperty"]]:
        '''Contains details about the metadata for an Iceberg table.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergMetadataProperty"]], jsii.get(self, "icebergMetadata"))

    @iceberg_metadata.setter
    def iceberg_metadata(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergMetadataProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6f0509a656c9927b41c3ead9b58d6c83257863d2b8d1104c542e1a8435be4160)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "icebergMetadata", value)

    @builtins.property
    @jsii.member(jsii_name="snapshotManagement")
    def snapshot_management(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SnapshotManagementProperty"]]:
        '''Contains details about the Iceberg snapshot management settings for the table.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SnapshotManagementProperty"]], jsii.get(self, "snapshotManagement"))

    @snapshot_management.setter
    def snapshot_management(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SnapshotManagementProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c6c432f4785ee47d59f072204756d42650b9fc3dd3e85a79139ab4f11fb72a43)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "snapshotManagement", value)

    @builtins.property
    @jsii.member(jsii_name="storageClassConfiguration")
    def storage_class_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.StorageClassConfigurationProperty"]]:
        '''The configuration details for the storage class of tables or table buckets.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.StorageClassConfigurationProperty"]], jsii.get(self, "storageClassConfiguration"))

    @storage_class_configuration.setter
    def storage_class_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.StorageClassConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ea3c2d362d15c7224a3738a3840e46d5cbefdc7e92912f6cd5b11579c5ccede3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "storageClassConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the table.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__325161e5105ae7e0c745e5ef4817aaec57d30e105c6645c3b5269abbe859cdf2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="withoutMetadata")
    def without_metadata(self) -> typing.Optional[builtins.str]:
        '''Indicates that you don't want to specify a schema for the table.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "withoutMetadata"))

    @without_metadata.setter
    def without_metadata(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e5d21acaabd2bab58c6f59f334d1b06b0962eb6541244a042a933b5ce009a061)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "withoutMetadata", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.CompactionProperty",
        jsii_struct_bases=[],
        name_mapping={"status": "status", "target_file_size_mb": "targetFileSizeMb"},
    )
    class CompactionProperty:
        def __init__(
            self,
            *,
            status: typing.Optional[builtins.str] = None,
            target_file_size_mb: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Contains details about the compaction settings for an Iceberg table.

            :param status: The status of the maintenance configuration.
            :param target_file_size_mb: The target file size for the table in MB.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-compaction.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                compaction_property = s3tables.CfnTable.CompactionProperty(
                    status="status",
                    target_file_size_mb=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f49118bb06f06baf9f7618e6cd633803a2486d06b541e59cab8801a6a0983fcc)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument target_file_size_mb", value=target_file_size_mb, expected_type=type_hints["target_file_size_mb"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if status is not None:
                self._values["status"] = status
            if target_file_size_mb is not None:
                self._values["target_file_size_mb"] = target_file_size_mb

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the maintenance configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-compaction.html#cfn-s3tables-table-compaction-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def target_file_size_mb(self) -> typing.Optional[jsii.Number]:
            '''The target file size for the table in MB.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-compaction.html#cfn-s3tables-table-compaction-targetfilesizemb
            '''
            result = self._values.get("target_file_size_mb")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CompactionProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergMetadataProperty",
        jsii_struct_bases=[],
        name_mapping={
            "iceberg_partition_spec": "icebergPartitionSpec",
            "iceberg_schema": "icebergSchema",
            "iceberg_schema_v2": "icebergSchemaV2",
            "iceberg_sort_order": "icebergSortOrder",
            "table_properties": "tableProperties",
        },
    )
    class IcebergMetadataProperty:
        def __init__(
            self,
            *,
            iceberg_partition_spec: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergPartitionSpecProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            iceberg_schema: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergSchemaProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            iceberg_schema_v2: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergSchemaV2Property", typing.Dict[builtins.str, typing.Any]]]] = None,
            iceberg_sort_order: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergSortOrderProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            table_properties: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, builtins.str]]] = None,
        ) -> None:
            '''Contains details about the metadata for an Iceberg table.

            :param iceberg_partition_spec: Partition specification for an Iceberg table.
            :param iceberg_schema: The schema for an Iceberg table.
            :param iceberg_schema_v2: Contains details about the schema version 2 (V2) for an Iceberg table that supports Apache Iceberg Nested Types (struct, list, map). Primitive types are also supported.
            :param iceberg_sort_order: Sort order specification for an Iceberg table.
            :param table_properties: Iceberg table properties (e.g., format-version, write.parquet.compression-codec).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                # type: Any
                
                iceberg_metadata_property = s3tables.CfnTable.IcebergMetadataProperty(
                    iceberg_partition_spec=s3tables.CfnTable.IcebergPartitionSpecProperty(
                        fields=[s3tables.CfnTable.IcebergPartitionFieldProperty(
                            name="name",
                            source_id=123,
                            transform="transform",
                
                            # the properties below are optional
                            field_id=123
                        )],
                
                        # the properties below are optional
                        spec_id=123
                    ),
                    iceberg_schema=s3tables.CfnTable.IcebergSchemaProperty(
                        schema_field_list=[s3tables.CfnTable.SchemaFieldProperty(
                            name="name",
                            type="type",
                
                            # the properties below are optional
                            id=123,
                            required=False
                        )]
                    ),
                    iceberg_schema_v2=s3tables.CfnTable.IcebergSchemaV2Property(
                        schema_v2_field_list=[s3tables.CfnTable.SchemaV2FieldProperty(
                            id=123,
                            name="name",
                            required=False,
                            type=type,
                
                            # the properties below are optional
                            doc="doc"
                        )],
                        schema_v2_field_type="schemaV2FieldType",
                
                        # the properties below are optional
                        identifier_field_ids=[123],
                        schema_id=123
                    ),
                    iceberg_sort_order=s3tables.CfnTable.IcebergSortOrderProperty(
                        fields=[s3tables.CfnTable.IcebergSortFieldProperty(
                            direction="direction",
                            null_order="nullOrder",
                            source_id=123,
                            transform="transform"
                        )],
                
                        # the properties below are optional
                        order_id=123
                    ),
                    table_properties={
                        "table_properties_key": "tableProperties"
                    }
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1e5dc7085346ad722ba37251e910871affc6e3d90d9251cc9d43941978d7cb0a)
                check_type(argname="argument iceberg_partition_spec", value=iceberg_partition_spec, expected_type=type_hints["iceberg_partition_spec"])
                check_type(argname="argument iceberg_schema", value=iceberg_schema, expected_type=type_hints["iceberg_schema"])
                check_type(argname="argument iceberg_schema_v2", value=iceberg_schema_v2, expected_type=type_hints["iceberg_schema_v2"])
                check_type(argname="argument iceberg_sort_order", value=iceberg_sort_order, expected_type=type_hints["iceberg_sort_order"])
                check_type(argname="argument table_properties", value=table_properties, expected_type=type_hints["table_properties"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if iceberg_partition_spec is not None:
                self._values["iceberg_partition_spec"] = iceberg_partition_spec
            if iceberg_schema is not None:
                self._values["iceberg_schema"] = iceberg_schema
            if iceberg_schema_v2 is not None:
                self._values["iceberg_schema_v2"] = iceberg_schema_v2
            if iceberg_sort_order is not None:
                self._values["iceberg_sort_order"] = iceberg_sort_order
            if table_properties is not None:
                self._values["table_properties"] = table_properties

        @builtins.property
        def iceberg_partition_spec(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergPartitionSpecProperty"]]:
            '''Partition specification for an Iceberg table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html#cfn-s3tables-table-icebergmetadata-icebergpartitionspec
            '''
            result = self._values.get("iceberg_partition_spec")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergPartitionSpecProperty"]], result)

        @builtins.property
        def iceberg_schema(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSchemaProperty"]]:
            '''The schema for an Iceberg table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html#cfn-s3tables-table-icebergmetadata-icebergschema
            '''
            result = self._values.get("iceberg_schema")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSchemaProperty"]], result)

        @builtins.property
        def iceberg_schema_v2(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSchemaV2Property"]]:
            '''Contains details about the schema version 2 (V2) for an Iceberg table that supports Apache Iceberg Nested Types (struct, list, map).

            Primitive types are also supported.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html#cfn-s3tables-table-icebergmetadata-icebergschemav2
            '''
            result = self._values.get("iceberg_schema_v2")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSchemaV2Property"]], result)

        @builtins.property
        def iceberg_sort_order(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSortOrderProperty"]]:
            '''Sort order specification for an Iceberg table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html#cfn-s3tables-table-icebergmetadata-icebergsortorder
            '''
            result = self._values.get("iceberg_sort_order")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSortOrderProperty"]], result)

        @builtins.property
        def table_properties(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, builtins.str]]]:
            '''Iceberg table properties (e.g., format-version, write.parquet.compression-codec).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergmetadata.html#cfn-s3tables-table-icebergmetadata-tableproperties
            '''
            result = self._values.get("table_properties")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Mapping[builtins.str, builtins.str]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergMetadataProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergPartitionFieldProperty",
        jsii_struct_bases=[],
        name_mapping={
            "name": "name",
            "source_id": "sourceId",
            "transform": "transform",
            "field_id": "fieldId",
        },
    )
    class IcebergPartitionFieldProperty:
        def __init__(
            self,
            *,
            name: builtins.str,
            source_id: jsii.Number,
            transform: builtins.str,
            field_id: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''A partition field specification for an Iceberg table.

            :param name: The name of the partition field.
            :param source_id: The source column ID to partition on.
            :param transform: The partition transform function (identity, bucket[N], truncate[N], year, month, day, hour).
            :param field_id: The partition field ID (auto-assigned starting from 1000 if not specified).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionfield.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                iceberg_partition_field_property = s3tables.CfnTable.IcebergPartitionFieldProperty(
                    name="name",
                    source_id=123,
                    transform="transform",
                
                    # the properties below are optional
                    field_id=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__679b9f9b424f47edab87cd4b6cad466311960debebb534717fc0925ffe9efe85)
                check_type(argname="argument name", value=name, expected_type=type_hints["name"])
                check_type(argname="argument source_id", value=source_id, expected_type=type_hints["source_id"])
                check_type(argname="argument transform", value=transform, expected_type=type_hints["transform"])
                check_type(argname="argument field_id", value=field_id, expected_type=type_hints["field_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "name": name,
                "source_id": source_id,
                "transform": transform,
            }
            if field_id is not None:
                self._values["field_id"] = field_id

        @builtins.property
        def name(self) -> builtins.str:
            '''The name of the partition field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionfield.html#cfn-s3tables-table-icebergpartitionfield-name
            '''
            result = self._values.get("name")
            assert result is not None, "Required property 'name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def source_id(self) -> jsii.Number:
            '''The source column ID to partition on.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionfield.html#cfn-s3tables-table-icebergpartitionfield-sourceid
            '''
            result = self._values.get("source_id")
            assert result is not None, "Required property 'source_id' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def transform(self) -> builtins.str:
            '''The partition transform function (identity, bucket[N], truncate[N], year, month, day, hour).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionfield.html#cfn-s3tables-table-icebergpartitionfield-transform
            '''
            result = self._values.get("transform")
            assert result is not None, "Required property 'transform' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def field_id(self) -> typing.Optional[jsii.Number]:
            '''The partition field ID (auto-assigned starting from 1000 if not specified).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionfield.html#cfn-s3tables-table-icebergpartitionfield-fieldid
            '''
            result = self._values.get("field_id")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergPartitionFieldProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergPartitionSpecProperty",
        jsii_struct_bases=[],
        name_mapping={"fields": "fields", "spec_id": "specId"},
    )
    class IcebergPartitionSpecProperty:
        def __init__(
            self,
            *,
            fields: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergPartitionFieldProperty", typing.Dict[builtins.str, typing.Any]]]]],
            spec_id: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Partition specification for an Iceberg table.

            :param fields: List of partition fields for an Iceberg table.
            :param spec_id: The partition spec ID (defaults to 0 if not specified).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionspec.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                iceberg_partition_spec_property = s3tables.CfnTable.IcebergPartitionSpecProperty(
                    fields=[s3tables.CfnTable.IcebergPartitionFieldProperty(
                        name="name",
                        source_id=123,
                        transform="transform",
                
                        # the properties below are optional
                        field_id=123
                    )],
                
                    # the properties below are optional
                    spec_id=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fd8cefed1b3fab403a063d558585bc5545a803ebe6ea8c2cbf760b46844c28fe)
                check_type(argname="argument fields", value=fields, expected_type=type_hints["fields"])
                check_type(argname="argument spec_id", value=spec_id, expected_type=type_hints["spec_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "fields": fields,
            }
            if spec_id is not None:
                self._values["spec_id"] = spec_id

        @builtins.property
        def fields(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergPartitionFieldProperty"]]]:
            '''List of partition fields for an Iceberg table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionspec.html#cfn-s3tables-table-icebergpartitionspec-fields
            '''
            result = self._values.get("fields")
            assert result is not None, "Required property 'fields' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergPartitionFieldProperty"]]], result)

        @builtins.property
        def spec_id(self) -> typing.Optional[jsii.Number]:
            '''The partition spec ID (defaults to 0 if not specified).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergpartitionspec.html#cfn-s3tables-table-icebergpartitionspec-specid
            '''
            result = self._values.get("spec_id")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergPartitionSpecProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergSchemaProperty",
        jsii_struct_bases=[],
        name_mapping={"schema_field_list": "schemaFieldList"},
    )
    class IcebergSchemaProperty:
        def __init__(
            self,
            *,
            schema_field_list: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.SchemaFieldProperty", typing.Dict[builtins.str, typing.Any]]]]],
        ) -> None:
            '''Contains details about the schema for an Iceberg table.

            :param schema_field_list: The schema fields for the table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschema.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                iceberg_schema_property = s3tables.CfnTable.IcebergSchemaProperty(
                    schema_field_list=[s3tables.CfnTable.SchemaFieldProperty(
                        name="name",
                        type="type",
                
                        # the properties below are optional
                        id=123,
                        required=False
                    )]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3613cb002c55c4baeb2517f3445ed9e71396e5ee393d230544d3f1302b471205)
                check_type(argname="argument schema_field_list", value=schema_field_list, expected_type=type_hints["schema_field_list"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "schema_field_list": schema_field_list,
            }

        @builtins.property
        def schema_field_list(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SchemaFieldProperty"]]]:
            '''The schema fields for the table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschema.html#cfn-s3tables-table-icebergschema-schemafieldlist
            '''
            result = self._values.get("schema_field_list")
            assert result is not None, "Required property 'schema_field_list' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SchemaFieldProperty"]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergSchemaProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergSchemaV2Property",
        jsii_struct_bases=[],
        name_mapping={
            "schema_v2_field_list": "schemaV2FieldList",
            "schema_v2_field_type": "schemaV2FieldType",
            "identifier_field_ids": "identifierFieldIds",
            "schema_id": "schemaId",
        },
    )
    class IcebergSchemaV2Property:
        def __init__(
            self,
            *,
            schema_v2_field_list: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.SchemaV2FieldProperty", typing.Dict[builtins.str, typing.Any]]]]],
            schema_v2_field_type: builtins.str,
            identifier_field_ids: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
            schema_id: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Contains details about the schema version 2 (V2) for an Iceberg table that supports Apache Iceberg Nested Types (struct, list, map).

            Primitive types are also supported.

            :param schema_v2_field_list: List of schema fields that support nested types.
            :param schema_v2_field_type: The type of the top-level schema, which is always 'struct'.
            :param identifier_field_ids: A list of field IDs that are used as the identifier fields for the table. Identifier fields uniquely identify a row in the table.
            :param schema_id: An optional unique identifier for the schema.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschemav2.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                # type: Any
                
                iceberg_schema_v2_property = s3tables.CfnTable.IcebergSchemaV2Property(
                    schema_v2_field_list=[s3tables.CfnTable.SchemaV2FieldProperty(
                        id=123,
                        name="name",
                        required=False,
                        type=type,
                
                        # the properties below are optional
                        doc="doc"
                    )],
                    schema_v2_field_type="schemaV2FieldType",
                
                    # the properties below are optional
                    identifier_field_ids=[123],
                    schema_id=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__56084758b0dca3cdee168a93f36f8d6e489f52256aa69d2dc3476605852557e5)
                check_type(argname="argument schema_v2_field_list", value=schema_v2_field_list, expected_type=type_hints["schema_v2_field_list"])
                check_type(argname="argument schema_v2_field_type", value=schema_v2_field_type, expected_type=type_hints["schema_v2_field_type"])
                check_type(argname="argument identifier_field_ids", value=identifier_field_ids, expected_type=type_hints["identifier_field_ids"])
                check_type(argname="argument schema_id", value=schema_id, expected_type=type_hints["schema_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "schema_v2_field_list": schema_v2_field_list,
                "schema_v2_field_type": schema_v2_field_type,
            }
            if identifier_field_ids is not None:
                self._values["identifier_field_ids"] = identifier_field_ids
            if schema_id is not None:
                self._values["schema_id"] = schema_id

        @builtins.property
        def schema_v2_field_list(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SchemaV2FieldProperty"]]]:
            '''List of schema fields that support nested types.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschemav2.html#cfn-s3tables-table-icebergschemav2-schemav2fieldlist
            '''
            result = self._values.get("schema_v2_field_list")
            assert result is not None, "Required property 'schema_v2_field_list' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SchemaV2FieldProperty"]]], result)

        @builtins.property
        def schema_v2_field_type(self) -> builtins.str:
            '''The type of the top-level schema, which is always 'struct'.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschemav2.html#cfn-s3tables-table-icebergschemav2-schemav2fieldtype
            '''
            result = self._values.get("schema_v2_field_type")
            assert result is not None, "Required property 'schema_v2_field_type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def identifier_field_ids(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''A list of field IDs that are used as the identifier fields for the table.

            Identifier fields uniquely identify a row in the table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschemav2.html#cfn-s3tables-table-icebergschemav2-identifierfieldids
            '''
            result = self._values.get("identifier_field_ids")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        @builtins.property
        def schema_id(self) -> typing.Optional[jsii.Number]:
            '''An optional unique identifier for the schema.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergschemav2.html#cfn-s3tables-table-icebergschemav2-schemaid
            '''
            result = self._values.get("schema_id")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergSchemaV2Property(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergSortFieldProperty",
        jsii_struct_bases=[],
        name_mapping={
            "direction": "direction",
            "null_order": "nullOrder",
            "source_id": "sourceId",
            "transform": "transform",
        },
    )
    class IcebergSortFieldProperty:
        def __init__(
            self,
            *,
            direction: builtins.str,
            null_order: builtins.str,
            source_id: jsii.Number,
            transform: builtins.str,
        ) -> None:
            '''A sort field specification for an Iceberg table.

            :param direction: Sort direction (asc or desc).
            :param null_order: Null value ordering (nulls-first or nulls-last).
            :param source_id: The source column ID to sort on.
            :param transform: The sort transform function.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortfield.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                iceberg_sort_field_property = s3tables.CfnTable.IcebergSortFieldProperty(
                    direction="direction",
                    null_order="nullOrder",
                    source_id=123,
                    transform="transform"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f66a803be114d90c4e838cc072f12b7394cc1d0e2ce9f128586effbc4963ed4b)
                check_type(argname="argument direction", value=direction, expected_type=type_hints["direction"])
                check_type(argname="argument null_order", value=null_order, expected_type=type_hints["null_order"])
                check_type(argname="argument source_id", value=source_id, expected_type=type_hints["source_id"])
                check_type(argname="argument transform", value=transform, expected_type=type_hints["transform"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "direction": direction,
                "null_order": null_order,
                "source_id": source_id,
                "transform": transform,
            }

        @builtins.property
        def direction(self) -> builtins.str:
            '''Sort direction (asc or desc).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortfield.html#cfn-s3tables-table-icebergsortfield-direction
            '''
            result = self._values.get("direction")
            assert result is not None, "Required property 'direction' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def null_order(self) -> builtins.str:
            '''Null value ordering (nulls-first or nulls-last).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortfield.html#cfn-s3tables-table-icebergsortfield-nullorder
            '''
            result = self._values.get("null_order")
            assert result is not None, "Required property 'null_order' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def source_id(self) -> jsii.Number:
            '''The source column ID to sort on.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortfield.html#cfn-s3tables-table-icebergsortfield-sourceid
            '''
            result = self._values.get("source_id")
            assert result is not None, "Required property 'source_id' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def transform(self) -> builtins.str:
            '''The sort transform function.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortfield.html#cfn-s3tables-table-icebergsortfield-transform
            '''
            result = self._values.get("transform")
            assert result is not None, "Required property 'transform' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergSortFieldProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.IcebergSortOrderProperty",
        jsii_struct_bases=[],
        name_mapping={"fields": "fields", "order_id": "orderId"},
    )
    class IcebergSortOrderProperty:
        def __init__(
            self,
            *,
            fields: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergSortFieldProperty", typing.Dict[builtins.str, typing.Any]]]]],
            order_id: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Sort order specification for an Iceberg table.

            :param fields: List of sort fields for an Iceberg table.
            :param order_id: The sort order ID (defaults to 1 if not specified, 0 is reserved for unsorted).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortorder.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                iceberg_sort_order_property = s3tables.CfnTable.IcebergSortOrderProperty(
                    fields=[s3tables.CfnTable.IcebergSortFieldProperty(
                        direction="direction",
                        null_order="nullOrder",
                        source_id=123,
                        transform="transform"
                    )],
                
                    # the properties below are optional
                    order_id=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__36093a774b631f19332c77b446f185d8c83b036f4cc317101f912b619121327b)
                check_type(argname="argument fields", value=fields, expected_type=type_hints["fields"])
                check_type(argname="argument order_id", value=order_id, expected_type=type_hints["order_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "fields": fields,
            }
            if order_id is not None:
                self._values["order_id"] = order_id

        @builtins.property
        def fields(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSortFieldProperty"]]]:
            '''List of sort fields for an Iceberg table.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortorder.html#cfn-s3tables-table-icebergsortorder-fields
            '''
            result = self._values.get("fields")
            assert result is not None, "Required property 'fields' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergSortFieldProperty"]]], result)

        @builtins.property
        def order_id(self) -> typing.Optional[jsii.Number]:
            '''The sort order ID (defaults to 1 if not specified, 0 is reserved for unsorted).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-icebergsortorder.html#cfn-s3tables-table-icebergsortorder-orderid
            '''
            result = self._values.get("order_id")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IcebergSortOrderProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.SchemaFieldProperty",
        jsii_struct_bases=[],
        name_mapping={
            "name": "name",
            "type": "type",
            "id": "id",
            "required": "required",
        },
    )
    class SchemaFieldProperty:
        def __init__(
            self,
            *,
            name: builtins.str,
            type: builtins.str,
            id: typing.Optional[jsii.Number] = None,
            required: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        ) -> None:
            '''Contains details about a schema field.

            :param name: The name of the field.
            :param type: The field type. S3 Tables supports all Apache Iceberg primitive types. For more information, see the `Apache Iceberg documentation <https://docs.aws.amazon.com/https://iceberg.apache.org/spec/#primitive-types>`_ .
            :param id: The unique identifier for the field.
            :param required: A Boolean value that specifies whether values are required for each row in this field. By default, this is ``false`` and null values are allowed in the field. If this is ``true`` the field does not allow null values.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemafield.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                schema_field_property = s3tables.CfnTable.SchemaFieldProperty(
                    name="name",
                    type="type",
                
                    # the properties below are optional
                    id=123,
                    required=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b3f6368f6b334e97c5c50a43ab04d5e784e18fdb0e687d1684b9ad01ad6c1a29)
                check_type(argname="argument name", value=name, expected_type=type_hints["name"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument id", value=id, expected_type=type_hints["id"])
                check_type(argname="argument required", value=required, expected_type=type_hints["required"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "name": name,
                "type": type,
            }
            if id is not None:
                self._values["id"] = id
            if required is not None:
                self._values["required"] = required

        @builtins.property
        def name(self) -> builtins.str:
            '''The name of the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemafield.html#cfn-s3tables-table-schemafield-name
            '''
            result = self._values.get("name")
            assert result is not None, "Required property 'name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def type(self) -> builtins.str:
            '''The field type.

            S3 Tables supports all Apache Iceberg primitive types. For more information, see the `Apache Iceberg documentation <https://docs.aws.amazon.com/https://iceberg.apache.org/spec/#primitive-types>`_ .

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemafield.html#cfn-s3tables-table-schemafield-type
            '''
            result = self._values.get("type")
            assert result is not None, "Required property 'type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def id(self) -> typing.Optional[jsii.Number]:
            '''The unique identifier for the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemafield.html#cfn-s3tables-table-schemafield-id
            '''
            result = self._values.get("id")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def required(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''A Boolean value that specifies whether values are required for each row in this field.

            By default, this is ``false`` and null values are allowed in the field. If this is ``true`` the field does not allow null values.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemafield.html#cfn-s3tables-table-schemafield-required
            '''
            result = self._values.get("required")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SchemaFieldProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.SchemaV2FieldProperty",
        jsii_struct_bases=[],
        name_mapping={
            "id": "id",
            "name": "name",
            "required": "required",
            "type": "type",
            "doc": "doc",
        },
    )
    class SchemaV2FieldProperty:
        def __init__(
            self,
            *,
            id: jsii.Number,
            name: builtins.str,
            required: typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"],
            type: typing.Any,
            doc: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Contains details about a schema field for an Iceberg table that supports nested types (struct, list, map).

            :param id: The unique identifier for the field.
            :param name: The name of the field.
            :param required: A Boolean value that specifies whether values are required for each row in this field.
            :param type: 
            :param doc: Optional documentation for the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                # type: Any
                
                schema_v2_field_property = s3tables.CfnTable.SchemaV2FieldProperty(
                    id=123,
                    name="name",
                    required=False,
                    type=type,
                
                    # the properties below are optional
                    doc="doc"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__62421cbb513a97e66b63f3192948d572b94886a8c3c4d417d6cdd4b5810517d2)
                check_type(argname="argument id", value=id, expected_type=type_hints["id"])
                check_type(argname="argument name", value=name, expected_type=type_hints["name"])
                check_type(argname="argument required", value=required, expected_type=type_hints["required"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument doc", value=doc, expected_type=type_hints["doc"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "id": id,
                "name": name,
                "required": required,
                "type": type,
            }
            if doc is not None:
                self._values["doc"] = doc

        @builtins.property
        def id(self) -> jsii.Number:
            '''The unique identifier for the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html#cfn-s3tables-table-schemav2field-id
            '''
            result = self._values.get("id")
            assert result is not None, "Required property 'id' is missing"
            return typing.cast(jsii.Number, result)

        @builtins.property
        def name(self) -> builtins.str:
            '''The name of the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html#cfn-s3tables-table-schemav2field-name
            '''
            result = self._values.get("name")
            assert result is not None, "Required property 'name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def required(
            self,
        ) -> typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]:
            '''A Boolean value that specifies whether values are required for each row in this field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html#cfn-s3tables-table-schemav2field-required
            '''
            result = self._values.get("required")
            assert result is not None, "Required property 'required' is missing"
            return typing.cast(typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"], result)

        @builtins.property
        def type(self) -> typing.Any:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html#cfn-s3tables-table-schemav2field-type
            '''
            result = self._values.get("type")
            assert result is not None, "Required property 'type' is missing"
            return typing.cast(typing.Any, result)

        @builtins.property
        def doc(self) -> typing.Optional[builtins.str]:
            '''Optional documentation for the field.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-schemav2field.html#cfn-s3tables-table-schemav2field-doc
            '''
            result = self._values.get("doc")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SchemaV2FieldProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.SnapshotManagementProperty",
        jsii_struct_bases=[],
        name_mapping={
            "max_snapshot_age_hours": "maxSnapshotAgeHours",
            "min_snapshots_to_keep": "minSnapshotsToKeep",
            "status": "status",
        },
    )
    class SnapshotManagementProperty:
        def __init__(
            self,
            *,
            max_snapshot_age_hours: typing.Optional[jsii.Number] = None,
            min_snapshots_to_keep: typing.Optional[jsii.Number] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Contains details about the snapshot management settings for an Iceberg table.

            The oldest snapshot expires when its age exceeds the ``maxSnapshotAgeHours`` and the total number of snapshots exceeds the value for the minimum number of snapshots to keep ``minSnapshotsToKeep`` .

            :param max_snapshot_age_hours: The maximum age of a snapshot before it can be expired.
            :param min_snapshots_to_keep: The minimum number of snapshots to keep.
            :param status: The status of the maintenance configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-snapshotmanagement.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                snapshot_management_property = s3tables.CfnTable.SnapshotManagementProperty(
                    max_snapshot_age_hours=123,
                    min_snapshots_to_keep=123,
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fa9c2ac7b8956daecf8522166700dd475625d08f131913fda8e01475215f3656)
                check_type(argname="argument max_snapshot_age_hours", value=max_snapshot_age_hours, expected_type=type_hints["max_snapshot_age_hours"])
                check_type(argname="argument min_snapshots_to_keep", value=min_snapshots_to_keep, expected_type=type_hints["min_snapshots_to_keep"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if max_snapshot_age_hours is not None:
                self._values["max_snapshot_age_hours"] = max_snapshot_age_hours
            if min_snapshots_to_keep is not None:
                self._values["min_snapshots_to_keep"] = min_snapshots_to_keep
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def max_snapshot_age_hours(self) -> typing.Optional[jsii.Number]:
            '''The maximum age of a snapshot before it can be expired.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-snapshotmanagement.html#cfn-s3tables-table-snapshotmanagement-maxsnapshotagehours
            '''
            result = self._values.get("max_snapshot_age_hours")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def min_snapshots_to_keep(self) -> typing.Optional[jsii.Number]:
            '''The minimum number of snapshots to keep.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-snapshotmanagement.html#cfn-s3tables-table-snapshotmanagement-minsnapshotstokeep
            '''
            result = self._values.get("min_snapshots_to_keep")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the maintenance configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-snapshotmanagement.html#cfn-s3tables-table-snapshotmanagement-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SnapshotManagementProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTable.StorageClassConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"storage_class": "storageClass"},
    )
    class StorageClassConfigurationProperty:
        def __init__(
            self,
            *,
            storage_class: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration details for the storage class of tables or table buckets.

            This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.

            :param storage_class: The storage class for the table or table bucket. Valid values include storage classes optimized for different access patterns and cost profiles.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-storageclassconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                storage_class_configuration_property = s3tables.CfnTable.StorageClassConfigurationProperty(
                    storage_class="storageClass"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__563bcef7a3325307b864d89faec4254d09e33cd9621ad501254550469894b861)
                check_type(argname="argument storage_class", value=storage_class, expected_type=type_hints["storage_class"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if storage_class is not None:
                self._values["storage_class"] = storage_class

        @builtins.property
        def storage_class(self) -> typing.Optional[builtins.str]:
            '''The storage class for the table or table bucket.

            Valid values include storage classes optimized for different access patterns and cost profiles.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-table-storageclassconfiguration.html#cfn-s3tables-table-storageclassconfiguration-storageclass
            '''
            result = self._values.get("storage_class")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StorageClassConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.ITableBucketRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnTableBucket(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket",
):
    '''Creates a table bucket.

    For more information, see `Creating a table bucket <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html>`_ in the *Amazon Simple Storage Service User Guide* .

    - **Permissions** - - You must have the ``s3tables:CreateTableBucket`` permission to use this operation.
    - If you use this operation with the optional ``encryptionConfiguration`` parameter you must have the ``s3tables:PutTableBucketEncryption`` permission.
    - **Cloud Development Kit** - To use S3 Tables AWS CDK constructs, add the ``@aws-cdk/aws-s3tables-alpha`` dependency with one of the following options:
    - NPM: `npm i

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html
    :aws-cdk:

    /aws-s3tables-alpha`

    - Yarn: ``yarn add @aws-cdk/aws-s3tables-alpha``
    :cloudformationResource: AWS::S3Tables::TableBucket
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        cfn_table_bucket = s3tables.CfnTableBucket(self, "MyCfnTableBucket",
            table_bucket_name="tableBucketName",
        
            # the properties below are optional
            encryption_configuration=s3tables.CfnTableBucket.EncryptionConfigurationProperty(
                kms_key_arn="kmsKeyArn",
                sse_algorithm="sseAlgorithm"
            ),
            logging_configuration=s3tables.CfnTableBucket.LoggingConfigurationProperty(
                target_bucket="targetBucket",
                target_object_key_format=s3tables.CfnTableBucket.TargetObjectKeyFormatProperty(
                    partitioned_prefix=s3tables.CfnTableBucket.PartitionedPrefixProperty(
                        partition_date_source="partitionDateSource"
                    )
                ),
                target_prefix="targetPrefix"
            ),
            metrics_configuration=s3tables.CfnTableBucket.MetricsConfigurationProperty(
                status="status"
            ),
            replication_configuration=s3tables.CfnTableBucket.ReplicationConfigurationProperty(
                role="role",
                rules=[s3tables.CfnTableBucket.ReplicationRuleProperty(
                    destinations=[s3tables.CfnTableBucket.ReplicationDestinationProperty(
                        destination_table_bucket_arn="destinationTableBucketArn"
                    )]
                )]
            ),
            storage_class_configuration=s3tables.CfnTableBucket.StorageClassConfigurationProperty(
                storage_class="storageClass"
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            unreferenced_file_removal=s3tables.CfnTableBucket.UnreferencedFileRemovalProperty(
                noncurrent_days=123,
                status="status",
                unreferenced_days=123
            )
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        table_bucket_name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        logging_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.LoggingConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        metrics_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.MetricsConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        replication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.ReplicationConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        storage_class_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.StorageClassConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        unreferenced_file_removal: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.UnreferencedFileRemovalProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::S3Tables::TableBucket``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param table_bucket_name: The name for the table bucket.
        :param encryption_configuration: Configuration specifying how data should be encrypted. This structure defines the encryption algorithm and optional KMS key to be used for server-side encryption.
        :param logging_configuration: Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.
        :param metrics_configuration: Settings governing the Metric configuration for the table bucket.
        :param replication_configuration: Specifies replication configuration for the table bucket.
        :param storage_class_configuration: The configuration details for the storage class of tables or table buckets. This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.
        :param tags: User tags (key-value pairs) to associate with the table bucket.
        :param unreferenced_file_removal: The unreferenced file removal settings for your table bucket. Unreferenced file removal identifies and deletes all objects that are not referenced by any table snapshots. For more information, see the `*Amazon S3 User Guide* <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html>`_ .
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__de433918cd34eecbcaab0e81b6a287f71a48dd308c2f4d42e07a0e19ce5af0e2)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnTableBucketProps(
            table_bucket_name=table_bucket_name,
            encryption_configuration=encryption_configuration,
            logging_configuration=logging_configuration,
            metrics_configuration=metrics_configuration,
            replication_configuration=replication_configuration,
            storage_class_configuration=storage_class_configuration,
            tags=tags,
            unreferenced_file_removal=unreferenced_file_removal,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForTableBucket")
    @builtins.classmethod
    def arn_for_table_bucket(
        cls,
        resource: "_aws_s3tables_8ca3fb7b.ITableBucketRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__46becfbe2c3eb358572d1a3014e787d32a1317204ff9517a5402c4a1d15ba806)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForTableBucket", [resource]))

    @jsii.member(jsii_name="isCfnTableBucket")
    @builtins.classmethod
    def is_cfn_table_bucket(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnTableBucket.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6050bcddbffa02bcede6b44794564e77e723c3b4c9d43fe9d48f746176ee4f82)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnTableBucket", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__40da426af74874eef485654394ab5db25ba5f82e8490b96bd68d9f6318b6654e)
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
            type_hints = cached_type_hints(_typecheckingstub__8e15cdb1ab81b354e389c0debd6b2b9d760245945e38c20d735044cde53c3979)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrTableBucketArn")
    def attr_table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket.

        :cloudformationAttribute: TableBucketARN
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTableBucketArn"))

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
    @jsii.member(jsii_name="tableBucketRef")
    def table_bucket_ref(self) -> "_aws_s3tables_8ca3fb7b.TableBucketReference":
        '''A reference to a TableBucket resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.TableBucketReference", jsii.get(self, "tableBucketRef"))

    @builtins.property
    @jsii.member(jsii_name="tableBucketName")
    def table_bucket_name(self) -> builtins.str:
        '''The name for the table bucket.'''
        return typing.cast(builtins.str, jsii.get(self, "tableBucketName"))

    @table_bucket_name.setter
    def table_bucket_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__42ef5079e6a92822a2e6ccbb91b02661f493a7d44dc79dfba0916840dbe44863)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableBucketName", value)

    @builtins.property
    @jsii.member(jsii_name="encryptionConfiguration")
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.EncryptionConfigurationProperty"]]:
        '''Configuration specifying how data should be encrypted.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.EncryptionConfigurationProperty"]], jsii.get(self, "encryptionConfiguration"))

    @encryption_configuration.setter
    def encryption_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.EncryptionConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__61499f569b4e5dc20b99defd26e29c6e9b7761b6630e1adec9c20e97e099dd4a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "encryptionConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="loggingConfiguration")
    def logging_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.LoggingConfigurationProperty"]]:
        '''Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.LoggingConfigurationProperty"]], jsii.get(self, "loggingConfiguration"))

    @logging_configuration.setter
    def logging_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.LoggingConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__803d19e4ba3e4702a8f1bfa67b2a48edda6e88b97df71fdeb07be2820a898a67)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "loggingConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="metricsConfiguration")
    def metrics_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.MetricsConfigurationProperty"]]:
        '''Settings governing the Metric configuration for the table bucket.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.MetricsConfigurationProperty"]], jsii.get(self, "metricsConfiguration"))

    @metrics_configuration.setter
    def metrics_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.MetricsConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__31b7ae51d65703ba2d4aa73c08a7a5a34ad19b1ca27dd0de7d23e3e5bc20d595)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "metricsConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="replicationConfiguration")
    def replication_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationConfigurationProperty"]]:
        '''Specifies replication configuration for the table bucket.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationConfigurationProperty"]], jsii.get(self, "replicationConfiguration"))

    @replication_configuration.setter
    def replication_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__14b361ac299ac02681f62fa559e4fa83032ef0e66dfd83ea8ab593ac9d7db6c7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "replicationConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="storageClassConfiguration")
    def storage_class_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.StorageClassConfigurationProperty"]]:
        '''The configuration details for the storage class of tables or table buckets.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.StorageClassConfigurationProperty"]], jsii.get(self, "storageClassConfiguration"))

    @storage_class_configuration.setter
    def storage_class_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.StorageClassConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__81704c8fd77fa700477675d5b83302d93072b2e166550281993e154ea1ac1c36)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "storageClassConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the table bucket.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3bd32e36df516fe785d94d21a1dc923e712becb1b93de4a82fa887f57a6b4823)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="unreferencedFileRemoval")
    def unreferenced_file_removal(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.UnreferencedFileRemovalProperty"]]:
        '''The unreferenced file removal settings for your table bucket.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.UnreferencedFileRemovalProperty"]], jsii.get(self, "unreferencedFileRemoval"))

    @unreferenced_file_removal.setter
    def unreferenced_file_removal(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.UnreferencedFileRemovalProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__02bf42691243dcbc8ea49c2499d3414260e70a80c4e38a371b64664c49f17e6e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "unreferencedFileRemoval", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.EncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"kms_key_arn": "kmsKeyArn", "sse_algorithm": "sseAlgorithm"},
    )
    class EncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            kms_key_arn: typing.Optional[builtins.str] = None,
            sse_algorithm: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Configuration specifying how data should be encrypted.

            This structure defines the encryption algorithm and optional KMS key to be used for server-side encryption.

            :param kms_key_arn: The Amazon Resource Name (ARN) of the KMS key to use for encryption. This field is required only when ``sseAlgorithm`` is set to ``aws:kms`` .
            :param sse_algorithm: The server-side encryption algorithm to use. Valid values are ``AES256`` for S3-managed encryption keys, or ``aws:kms`` for AWS KMS-managed encryption keys. If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see `Permissions requirements for S3 Tables SSE-KMS encryption <https://docs.aws.amazon.com//AmazonS3/latest/userguide/s3-tables-kms-permissions.html>`_ .

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-encryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                encryption_configuration_property = s3tables.CfnTableBucket.EncryptionConfigurationProperty(
                    kms_key_arn="kmsKeyArn",
                    sse_algorithm="sseAlgorithm"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__659e946ab1ee4bc0eb13a519adc57d2cb4431347d47a9e6cb4d4086a87be1b2a)
                check_type(argname="argument kms_key_arn", value=kms_key_arn, expected_type=type_hints["kms_key_arn"])
                check_type(argname="argument sse_algorithm", value=sse_algorithm, expected_type=type_hints["sse_algorithm"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if kms_key_arn is not None:
                self._values["kms_key_arn"] = kms_key_arn
            if sse_algorithm is not None:
                self._values["sse_algorithm"] = sse_algorithm

        @builtins.property
        def kms_key_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the KMS key to use for encryption.

            This field is required only when ``sseAlgorithm`` is set to ``aws:kms`` .

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-encryptionconfiguration.html#cfn-s3tables-tablebucket-encryptionconfiguration-kmskeyarn
            '''
            result = self._values.get("kms_key_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sse_algorithm(self) -> typing.Optional[builtins.str]:
            '''The server-side encryption algorithm to use.

            Valid values are ``AES256`` for S3-managed encryption keys, or ``aws:kms`` for AWS KMS-managed encryption keys. If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see `Permissions requirements for S3 Tables SSE-KMS encryption <https://docs.aws.amazon.com//AmazonS3/latest/userguide/s3-tables-kms-permissions.html>`_ .

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-encryptionconfiguration.html#cfn-s3tables-tablebucket-encryptionconfiguration-ssealgorithm
            '''
            result = self._values.get("sse_algorithm")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.LoggingConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "target_bucket": "targetBucket",
            "target_object_key_format": "targetObjectKeyFormat",
            "target_prefix": "targetPrefix",
        },
    )
    class LoggingConfigurationProperty:
        def __init__(
            self,
            *,
            target_bucket: builtins.str,
            target_object_key_format: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.TargetObjectKeyFormatProperty", typing.Dict[builtins.str, typing.Any]]],
            target_prefix: builtins.str,
        ) -> None:
            '''Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.

            :param target_bucket: The name of the general purpose bucket that logs are delivered to. The bucket must be in the same AWS Region and owned by the same AWS account as the table bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption, can't have S3 Object Lock enabled, and can't have Requester Pays enabled. You can deliver logs from multiple table buckets to the same target bucket. In this case, choose a different TargetPrefix for each table bucket so that you can tell their log objects apart.
            :param target_object_key_format: The key format of the log objects. Only PartitionedPrefix is supported.
            :param target_prefix: The prefix for the keys of the log objects that are delivered to the target bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-loggingconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                logging_configuration_property = s3tables.CfnTableBucket.LoggingConfigurationProperty(
                    target_bucket="targetBucket",
                    target_object_key_format=s3tables.CfnTableBucket.TargetObjectKeyFormatProperty(
                        partitioned_prefix=s3tables.CfnTableBucket.PartitionedPrefixProperty(
                            partition_date_source="partitionDateSource"
                        )
                    ),
                    target_prefix="targetPrefix"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f06f4466fa942a8027d9526b001412aa01b34a1f7e002b99b586f0be6c340aad)
                check_type(argname="argument target_bucket", value=target_bucket, expected_type=type_hints["target_bucket"])
                check_type(argname="argument target_object_key_format", value=target_object_key_format, expected_type=type_hints["target_object_key_format"])
                check_type(argname="argument target_prefix", value=target_prefix, expected_type=type_hints["target_prefix"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "target_bucket": target_bucket,
                "target_object_key_format": target_object_key_format,
                "target_prefix": target_prefix,
            }

        @builtins.property
        def target_bucket(self) -> builtins.str:
            '''The name of the general purpose bucket that logs are delivered to.

            The bucket must be in the same AWS Region and owned by the same AWS account as the table bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption, can't have S3 Object Lock enabled, and can't have Requester Pays enabled. You can deliver logs from multiple table buckets to the same target bucket. In this case, choose a different TargetPrefix for each table bucket so that you can tell their log objects apart.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-loggingconfiguration.html#cfn-s3tables-tablebucket-loggingconfiguration-targetbucket
            '''
            result = self._values.get("target_bucket")
            assert result is not None, "Required property 'target_bucket' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def target_object_key_format(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.TargetObjectKeyFormatProperty"]:
            '''The key format of the log objects.

            Only PartitionedPrefix is supported.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-loggingconfiguration.html#cfn-s3tables-tablebucket-loggingconfiguration-targetobjectkeyformat
            '''
            result = self._values.get("target_object_key_format")
            assert result is not None, "Required property 'target_object_key_format' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.TargetObjectKeyFormatProperty"], result)

        @builtins.property
        def target_prefix(self) -> builtins.str:
            '''The prefix for the keys of the log objects that are delivered to the target bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-loggingconfiguration.html#cfn-s3tables-tablebucket-loggingconfiguration-targetprefix
            '''
            result = self._values.get("target_prefix")
            assert result is not None, "Required property 'target_prefix' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "LoggingConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.MetricsConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"status": "status"},
    )
    class MetricsConfigurationProperty:
        def __init__(self, *, status: typing.Optional[builtins.str] = None) -> None:
            '''Settings governing the Metric configuration for the table bucket.

            :param status: Indicates whether Metrics are enabled. Default: - "Disabled"

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-metricsconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                metrics_configuration_property = s3tables.CfnTableBucket.MetricsConfigurationProperty(
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4a462a1fa51e0d85b1c1c751eb482494c139c2d0cdff10d84286172c932d17d6)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''Indicates whether Metrics are enabled.

            :default: - "Disabled"

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-metricsconfiguration.html#cfn-s3tables-tablebucket-metricsconfiguration-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MetricsConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.PartitionedPrefixProperty",
        jsii_struct_bases=[],
        name_mapping={"partition_date_source": "partitionDateSource"},
    )
    class PartitionedPrefixProperty:
        def __init__(self, *, partition_date_source: builtins.str) -> None:
            '''Amazon S3 keys for log objects are partitioned in the following format: [TargetPrefix][SourceAccountId]/[SourceRegion]/[SourceTableBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString].

            :param partition_date_source: The date to use for the log object key partitions. Valid values are EventTime, the time that the requests in the log were made, and DeliveryTime, the time that the log was delivered.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-partitionedprefix.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                partitioned_prefix_property = s3tables.CfnTableBucket.PartitionedPrefixProperty(
                    partition_date_source="partitionDateSource"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1466375795261b039139f736a94569bfd23a8162a6a201dada2c3559515e6639)
                check_type(argname="argument partition_date_source", value=partition_date_source, expected_type=type_hints["partition_date_source"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "partition_date_source": partition_date_source,
            }

        @builtins.property
        def partition_date_source(self) -> builtins.str:
            '''The date to use for the log object key partitions.

            Valid values are EventTime, the time that the requests in the log were made, and DeliveryTime, the time that the log was delivered.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-partitionedprefix.html#cfn-s3tables-tablebucket-partitionedprefix-partitiondatesource
            '''
            result = self._values.get("partition_date_source")
            assert result is not None, "Required property 'partition_date_source' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PartitionedPrefixProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.ReplicationConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"role": "role", "rules": "rules"},
    )
    class ReplicationConfigurationProperty:
        def __init__(
            self,
            *,
            role: builtins.str,
            rules: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.ReplicationRuleProperty", typing.Dict[builtins.str, typing.Any]]]]],
        ) -> None:
            '''Specifies replication configuration for the table bucket.

            :param role: The ARN of the IAM role to use for replication.
            :param rules: List of replication rules.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                replication_configuration_property = s3tables.CfnTableBucket.ReplicationConfigurationProperty(
                    role="role",
                    rules=[s3tables.CfnTableBucket.ReplicationRuleProperty(
                        destinations=[s3tables.CfnTableBucket.ReplicationDestinationProperty(
                            destination_table_bucket_arn="destinationTableBucketArn"
                        )]
                    )]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e2186ff62db969914d25b4efdb80b80293d6f5f158f0ba2791c2ab968e033983)
                check_type(argname="argument role", value=role, expected_type=type_hints["role"])
                check_type(argname="argument rules", value=rules, expected_type=type_hints["rules"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "role": role,
                "rules": rules,
            }

        @builtins.property
        def role(self) -> builtins.str:
            '''The ARN of the IAM role to use for replication.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationconfiguration.html#cfn-s3tables-tablebucket-replicationconfiguration-role
            '''
            result = self._values.get("role")
            assert result is not None, "Required property 'role' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def rules(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationRuleProperty"]]]:
            '''List of replication rules.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationconfiguration.html#cfn-s3tables-tablebucket-replicationconfiguration-rules
            '''
            result = self._values.get("rules")
            assert result is not None, "Required property 'rules' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationRuleProperty"]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ReplicationConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.ReplicationDestinationProperty",
        jsii_struct_bases=[],
        name_mapping={"destination_table_bucket_arn": "destinationTableBucketArn"},
    )
    class ReplicationDestinationProperty:
        def __init__(self, *, destination_table_bucket_arn: builtins.str) -> None:
            '''A replication destination.

            :param destination_table_bucket_arn: The ARN of the destination table bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationdestination.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                replication_destination_property = s3tables.CfnTableBucket.ReplicationDestinationProperty(
                    destination_table_bucket_arn="destinationTableBucketArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c8497604e9271923eb6550061b92e02210ba5c01bac7953fee25f6924d5ead53)
                check_type(argname="argument destination_table_bucket_arn", value=destination_table_bucket_arn, expected_type=type_hints["destination_table_bucket_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "destination_table_bucket_arn": destination_table_bucket_arn,
            }

        @builtins.property
        def destination_table_bucket_arn(self) -> builtins.str:
            '''The ARN of the destination table bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationdestination.html#cfn-s3tables-tablebucket-replicationdestination-destinationtablebucketarn
            '''
            result = self._values.get("destination_table_bucket_arn")
            assert result is not None, "Required property 'destination_table_bucket_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ReplicationDestinationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.ReplicationRuleProperty",
        jsii_struct_bases=[],
        name_mapping={"destinations": "destinations"},
    )
    class ReplicationRuleProperty:
        def __init__(
            self,
            *,
            destinations: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.ReplicationDestinationProperty", typing.Dict[builtins.str, typing.Any]]]]],
        ) -> None:
            '''A replication rule for the table bucket.

            :param destinations: List of replication destinations.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationrule.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                replication_rule_property = s3tables.CfnTableBucket.ReplicationRuleProperty(
                    destinations=[s3tables.CfnTableBucket.ReplicationDestinationProperty(
                        destination_table_bucket_arn="destinationTableBucketArn"
                    )]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__de4e958b803528aedb746b10caacd5f29c89f93e4c34021e1c1323d934241814)
                check_type(argname="argument destinations", value=destinations, expected_type=type_hints["destinations"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "destinations": destinations,
            }

        @builtins.property
        def destinations(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationDestinationProperty"]]]:
            '''List of replication destinations.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-replicationrule.html#cfn-s3tables-tablebucket-replicationrule-destinations
            '''
            result = self._values.get("destinations")
            assert result is not None, "Required property 'destinations' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationDestinationProperty"]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ReplicationRuleProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.StorageClassConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"storage_class": "storageClass"},
    )
    class StorageClassConfigurationProperty:
        def __init__(
            self,
            *,
            storage_class: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration details for the storage class of tables or table buckets.

            This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.

            :param storage_class: The storage class for the table or table bucket. Valid values include storage classes optimized for different access patterns and cost profiles.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-storageclassconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                storage_class_configuration_property = s3tables.CfnTableBucket.StorageClassConfigurationProperty(
                    storage_class="storageClass"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1ccca8ea96b1a2a505f25fdb95f88303626f2373f413d6009bc588849745e54f)
                check_type(argname="argument storage_class", value=storage_class, expected_type=type_hints["storage_class"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if storage_class is not None:
                self._values["storage_class"] = storage_class

        @builtins.property
        def storage_class(self) -> typing.Optional[builtins.str]:
            '''The storage class for the table or table bucket.

            Valid values include storage classes optimized for different access patterns and cost profiles.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-storageclassconfiguration.html#cfn-s3tables-tablebucket-storageclassconfiguration-storageclass
            '''
            result = self._values.get("storage_class")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StorageClassConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.TargetObjectKeyFormatProperty",
        jsii_struct_bases=[],
        name_mapping={"partitioned_prefix": "partitionedPrefix"},
    )
    class TargetObjectKeyFormatProperty:
        def __init__(
            self,
            *,
            partitioned_prefix: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.PartitionedPrefixProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''The key format of the log objects.

            Only PartitionedPrefix is supported.

            :param partitioned_prefix: Amazon S3 keys for log objects are partitioned in the following format: [TargetPrefix][SourceAccountId]/[SourceRegion]/[SourceTableBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString].

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-targetobjectkeyformat.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                target_object_key_format_property = s3tables.CfnTableBucket.TargetObjectKeyFormatProperty(
                    partitioned_prefix=s3tables.CfnTableBucket.PartitionedPrefixProperty(
                        partition_date_source="partitionDateSource"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6013a71b3e410ec885992b6c66a17765f83924260f8ff7c259adfcc9007b816a)
                check_type(argname="argument partitioned_prefix", value=partitioned_prefix, expected_type=type_hints["partitioned_prefix"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "partitioned_prefix": partitioned_prefix,
            }

        @builtins.property
        def partitioned_prefix(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.PartitionedPrefixProperty"]:
            '''Amazon S3 keys for log objects are partitioned in the following format: [TargetPrefix][SourceAccountId]/[SourceRegion]/[SourceTableBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString].

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-targetobjectkeyformat.html#cfn-s3tables-tablebucket-targetobjectkeyformat-partitionedprefix
            '''
            result = self._values.get("partitioned_prefix")
            assert result is not None, "Required property 'partitioned_prefix' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.PartitionedPrefixProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "TargetObjectKeyFormatProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucket.UnreferencedFileRemovalProperty",
        jsii_struct_bases=[],
        name_mapping={
            "noncurrent_days": "noncurrentDays",
            "status": "status",
            "unreferenced_days": "unreferencedDays",
        },
    )
    class UnreferencedFileRemovalProperty:
        def __init__(
            self,
            *,
            noncurrent_days: typing.Optional[jsii.Number] = None,
            status: typing.Optional[builtins.str] = None,
            unreferenced_days: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''The unreferenced file removal settings for your table bucket.

            Unreferenced file removal identifies and deletes all objects that are not referenced by any table snapshots. For more information, see the `*Amazon S3 User Guide* <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html>`_ .

            :param noncurrent_days: The number of days an object can be noncurrent before Amazon S3 deletes it.
            :param status: The status of the unreferenced file removal configuration for your table bucket.
            :param unreferenced_days: The number of days an object must be unreferenced by your table before Amazon S3 marks the object as noncurrent.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-unreferencedfileremoval.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_s3tables as s3tables
                
                unreferenced_file_removal_property = s3tables.CfnTableBucket.UnreferencedFileRemovalProperty(
                    noncurrent_days=123,
                    status="status",
                    unreferenced_days=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e5a5e0b11a3cbe8be01a72f3ac6efc85af9472104c94585d26f630d3354c816b)
                check_type(argname="argument noncurrent_days", value=noncurrent_days, expected_type=type_hints["noncurrent_days"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument unreferenced_days", value=unreferenced_days, expected_type=type_hints["unreferenced_days"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if noncurrent_days is not None:
                self._values["noncurrent_days"] = noncurrent_days
            if status is not None:
                self._values["status"] = status
            if unreferenced_days is not None:
                self._values["unreferenced_days"] = unreferenced_days

        @builtins.property
        def noncurrent_days(self) -> typing.Optional[jsii.Number]:
            '''The number of days an object can be noncurrent before Amazon S3 deletes it.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-unreferencedfileremoval.html#cfn-s3tables-tablebucket-unreferencedfileremoval-noncurrentdays
            '''
            result = self._values.get("noncurrent_days")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the unreferenced file removal configuration for your table bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-unreferencedfileremoval.html#cfn-s3tables-tablebucket-unreferencedfileremoval-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def unreferenced_days(self) -> typing.Optional[jsii.Number]:
            '''The number of days an object must be unreferenced by your table before Amazon S3 marks the object as noncurrent.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3tables-tablebucket-unreferencedfileremoval.html#cfn-s3tables-tablebucket-unreferencedfileremoval-unreferenceddays
            '''
            result = self._values.get("unreferenced_days")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "UnreferencedFileRemovalProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.ITableBucketPolicyRef)
class CfnTableBucketPolicy(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucketPolicy",
):
    '''Creates a new maintenance configuration or replaces an existing table bucket policy for a table bucket.

    For more information, see `Adding a table bucket policy <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-add>`_ in the *Amazon Simple Storage Service User Guide* .

    - **Permissions** - You must have the ``s3tables:PutTableBucketPolicy`` permission to use this operation.
    - **Cloud Development Kit** - To use S3 Tables AWS CDK constructs, add the ``@aws-cdk/aws-s3tables-alpha`` dependency with one of the following options:
    - NPM: `npm i

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucketpolicy.html
    :aws-cdk:

    /aws-s3tables-alpha`

    - Yarn: ``yarn add @aws-cdk/aws-s3tables-alpha``
    :cloudformationResource: AWS::S3Tables::TableBucketPolicy
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        # resource_policy: Any
        
        cfn_table_bucket_policy = s3tables.CfnTableBucketPolicy(self, "MyCfnTableBucketPolicy",
            resource_policy=resource_policy,
            table_bucket_arn="tableBucketArn"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        resource_policy: typing.Any,
        table_bucket_arn: builtins.str,
    ) -> None:
        '''Create a new ``AWS::S3Tables::TableBucketPolicy``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param resource_policy: The bucket policy JSON for the table bucket.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e41d1f33249c074a27c8db71a0d74f7ec78216836901a699d5ff7dbdcfdcf89a)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnTableBucketPolicyProps(
            resource_policy=resource_policy, table_bucket_arn=table_bucket_arn
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnTableBucketPolicy")
    @builtins.classmethod
    def is_cfn_table_bucket_policy(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnTableBucketPolicy.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__46c0cb49822dc46578f620da3ad60de7eabffc530b372777db6a993dc5320634)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnTableBucketPolicy", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3a8346fde6b51dff587833e7cd68ccdd12e4f80b4b07e756c507ac9d8b81cfdb)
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
            type_hints = cached_type_hints(_typecheckingstub__32d2b3e7f152d93640c11f17b345fb2a9bf95efe6dd3c1235a1d9ca148caae1a)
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
    @jsii.member(jsii_name="tableBucketPolicyRef")
    def table_bucket_policy_ref(
        self,
    ) -> "_aws_s3tables_8ca3fb7b.TableBucketPolicyReference":
        '''A reference to a TableBucketPolicy resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.TableBucketPolicyReference", jsii.get(self, "tableBucketPolicyRef"))

    @builtins.property
    @jsii.member(jsii_name="resourcePolicy")
    def resource_policy(self) -> typing.Any:
        '''The bucket policy JSON for the table bucket.'''
        return typing.cast(typing.Any, jsii.get(self, "resourcePolicy"))

    @resource_policy.setter
    def resource_policy(self, value: typing.Any) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__60d686568fe0e9bc1be86d3585b33d6e6dcf5d8ec00b2b4b4ba9c5e48ea4cd82)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "resourcePolicy", value)

    @builtins.property
    @jsii.member(jsii_name="tableBucketArn")
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket.'''
        return typing.cast(builtins.str, jsii.get(self, "tableBucketArn"))

    @table_bucket_arn.setter
    def table_bucket_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9db770e8febae7602179359c1a5975b5ae8be6270348474fc3a1cca79c47ad2b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableBucketArn", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucketPolicyProps",
    jsii_struct_bases=[],
    name_mapping={
        "resource_policy": "resourcePolicy",
        "table_bucket_arn": "tableBucketArn",
    },
)
class CfnTableBucketPolicyProps:
    def __init__(
        self,
        *,
        resource_policy: typing.Any,
        table_bucket_arn: builtins.str,
    ) -> None:
        '''Properties for defining a ``CfnTableBucketPolicy``.

        :param resource_policy: The bucket policy JSON for the table bucket.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucketpolicy.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            # resource_policy: Any
            
            cfn_table_bucket_policy_props = s3tables.CfnTableBucketPolicyProps(
                resource_policy=resource_policy,
                table_bucket_arn="tableBucketArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__df8972559ed3d0ff90d01d70d1cf8f77869398b91f03a408d49a7b5bee0615a0)
            check_type(argname="argument resource_policy", value=resource_policy, expected_type=type_hints["resource_policy"])
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_policy": resource_policy,
            "table_bucket_arn": table_bucket_arn,
        }

    @builtins.property
    def resource_policy(self) -> typing.Any:
        '''The bucket policy JSON for the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucketpolicy.html#cfn-s3tables-tablebucketpolicy-resourcepolicy
        '''
        result = self._values.get("resource_policy")
        assert result is not None, "Required property 'resource_policy' is missing"
        return typing.cast(typing.Any, result)

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucketpolicy.html#cfn-s3tables-tablebucketpolicy-tablebucketarn
        '''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnTableBucketPolicyProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTableBucketProps",
    jsii_struct_bases=[],
    name_mapping={
        "table_bucket_name": "tableBucketName",
        "encryption_configuration": "encryptionConfiguration",
        "logging_configuration": "loggingConfiguration",
        "metrics_configuration": "metricsConfiguration",
        "replication_configuration": "replicationConfiguration",
        "storage_class_configuration": "storageClassConfiguration",
        "tags": "tags",
        "unreferenced_file_removal": "unreferencedFileRemoval",
    },
)
class CfnTableBucketProps:
    def __init__(
        self,
        *,
        table_bucket_name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        logging_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.LoggingConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        metrics_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.MetricsConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        replication_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.ReplicationConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        storage_class_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.StorageClassConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        unreferenced_file_removal: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTableBucket.UnreferencedFileRemovalProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnTableBucket``.

        :param table_bucket_name: The name for the table bucket.
        :param encryption_configuration: Configuration specifying how data should be encrypted. This structure defines the encryption algorithm and optional KMS key to be used for server-side encryption.
        :param logging_configuration: Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.
        :param metrics_configuration: Settings governing the Metric configuration for the table bucket.
        :param replication_configuration: Specifies replication configuration for the table bucket.
        :param storage_class_configuration: The configuration details for the storage class of tables or table buckets. This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.
        :param tags: User tags (key-value pairs) to associate with the table bucket.
        :param unreferenced_file_removal: The unreferenced file removal settings for your table bucket. Unreferenced file removal identifies and deletes all objects that are not referenced by any table snapshots. For more information, see the `*Amazon S3 User Guide* <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html>`_ .

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            cfn_table_bucket_props = s3tables.CfnTableBucketProps(
                table_bucket_name="tableBucketName",
            
                # the properties below are optional
                encryption_configuration=s3tables.CfnTableBucket.EncryptionConfigurationProperty(
                    kms_key_arn="kmsKeyArn",
                    sse_algorithm="sseAlgorithm"
                ),
                logging_configuration=s3tables.CfnTableBucket.LoggingConfigurationProperty(
                    target_bucket="targetBucket",
                    target_object_key_format=s3tables.CfnTableBucket.TargetObjectKeyFormatProperty(
                        partitioned_prefix=s3tables.CfnTableBucket.PartitionedPrefixProperty(
                            partition_date_source="partitionDateSource"
                        )
                    ),
                    target_prefix="targetPrefix"
                ),
                metrics_configuration=s3tables.CfnTableBucket.MetricsConfigurationProperty(
                    status="status"
                ),
                replication_configuration=s3tables.CfnTableBucket.ReplicationConfigurationProperty(
                    role="role",
                    rules=[s3tables.CfnTableBucket.ReplicationRuleProperty(
                        destinations=[s3tables.CfnTableBucket.ReplicationDestinationProperty(
                            destination_table_bucket_arn="destinationTableBucketArn"
                        )]
                    )]
                ),
                storage_class_configuration=s3tables.CfnTableBucket.StorageClassConfigurationProperty(
                    storage_class="storageClass"
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                unreferenced_file_removal=s3tables.CfnTableBucket.UnreferencedFileRemovalProperty(
                    noncurrent_days=123,
                    status="status",
                    unreferenced_days=123
                )
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6fb9342a13c0e9f7b21679814e793d7ccc0964ccfe53bc5e0916676b628d20f3)
            check_type(argname="argument table_bucket_name", value=table_bucket_name, expected_type=type_hints["table_bucket_name"])
            check_type(argname="argument encryption_configuration", value=encryption_configuration, expected_type=type_hints["encryption_configuration"])
            check_type(argname="argument logging_configuration", value=logging_configuration, expected_type=type_hints["logging_configuration"])
            check_type(argname="argument metrics_configuration", value=metrics_configuration, expected_type=type_hints["metrics_configuration"])
            check_type(argname="argument replication_configuration", value=replication_configuration, expected_type=type_hints["replication_configuration"])
            check_type(argname="argument storage_class_configuration", value=storage_class_configuration, expected_type=type_hints["storage_class_configuration"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument unreferenced_file_removal", value=unreferenced_file_removal, expected_type=type_hints["unreferenced_file_removal"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "table_bucket_name": table_bucket_name,
        }
        if encryption_configuration is not None:
            self._values["encryption_configuration"] = encryption_configuration
        if logging_configuration is not None:
            self._values["logging_configuration"] = logging_configuration
        if metrics_configuration is not None:
            self._values["metrics_configuration"] = metrics_configuration
        if replication_configuration is not None:
            self._values["replication_configuration"] = replication_configuration
        if storage_class_configuration is not None:
            self._values["storage_class_configuration"] = storage_class_configuration
        if tags is not None:
            self._values["tags"] = tags
        if unreferenced_file_removal is not None:
            self._values["unreferenced_file_removal"] = unreferenced_file_removal

    @builtins.property
    def table_bucket_name(self) -> builtins.str:
        '''The name for the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-tablebucketname
        '''
        result = self._values.get("table_bucket_name")
        assert result is not None, "Required property 'table_bucket_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.EncryptionConfigurationProperty"]]:
        '''Configuration specifying how data should be encrypted.

        This structure defines the encryption algorithm and optional KMS key to be used for server-side encryption.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-encryptionconfiguration
        '''
        result = self._values.get("encryption_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.EncryptionConfigurationProperty"]], result)

    @builtins.property
    def logging_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.LoggingConfigurationProperty"]]:
        '''Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-loggingconfiguration
        '''
        result = self._values.get("logging_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.LoggingConfigurationProperty"]], result)

    @builtins.property
    def metrics_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.MetricsConfigurationProperty"]]:
        '''Settings governing the Metric configuration for the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-metricsconfiguration
        '''
        result = self._values.get("metrics_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.MetricsConfigurationProperty"]], result)

    @builtins.property
    def replication_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationConfigurationProperty"]]:
        '''Specifies replication configuration for the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-replicationconfiguration
        '''
        result = self._values.get("replication_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.ReplicationConfigurationProperty"]], result)

    @builtins.property
    def storage_class_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.StorageClassConfigurationProperty"]]:
        '''The configuration details for the storage class of tables or table buckets.

        This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-storageclassconfiguration
        '''
        result = self._values.get("storage_class_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.StorageClassConfigurationProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the table bucket.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def unreferenced_file_removal(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.UnreferencedFileRemovalProperty"]]:
        '''The unreferenced file removal settings for your table bucket.

        Unreferenced file removal identifies and deletes all objects that are not referenced by any table snapshots. For more information, see the `*Amazon S3 User Guide* <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html>`_ .

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablebucket.html#cfn-s3tables-tablebucket-unreferencedfileremoval
        '''
        result = self._values.get("unreferenced_file_removal")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTableBucket.UnreferencedFileRemovalProperty"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnTableBucketProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_s3tables_8ca3fb7b.ITablePolicyRef)
class CfnTablePolicy(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTablePolicy",
):
    '''Creates a new maintenance configuration or replaces an existing table policy for a table.

    For more information, see `Adding a table policy <https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-add>`_ in the *Amazon Simple Storage Service User Guide* .

    - **Permissions** - You must have the ``s3tables:PutTablePolicy`` permission to use this operation.
    - **Cloud Development Kit** - To use S3 Tables AWS CDK constructs, add the ``@aws-cdk/aws-s3tables-alpha`` dependency with one of the following options:
    - NPM: `npm i

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablepolicy.html
    :aws-cdk:

    /aws-s3tables-alpha`

    - Yarn: ``yarn add @aws-cdk/aws-s3tables-alpha``
    :cloudformationResource: AWS::S3Tables::TablePolicy
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_s3tables as s3tables
        
        # resource_policy: Any
        
        cfn_table_policy = s3tables.CfnTablePolicy(self, "MyCfnTablePolicy",
            resource_policy=resource_policy,
            table_arn="tableArn"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        resource_policy: typing.Any,
        table_arn: builtins.str,
    ) -> None:
        '''Create a new ``AWS::S3Tables::TablePolicy``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param resource_policy: The ``JSON`` that defines the policy.
        :param table_arn: The Amazon Resource Name (ARN) of the table.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a411c2784ec9f97ff20ac6b524d48b9d66affbbc6dde8cf88f11829983b62656)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnTablePolicyProps(
            resource_policy=resource_policy, table_arn=table_arn
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnTablePolicy")
    @builtins.classmethod
    def is_cfn_table_policy(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnTablePolicy.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5344b9e00faee1a63c73bf77fe9ecf03bcbfd2ac55cc73899a33c2c80c50deef)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnTablePolicy", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f0a3947da1bdccb78be78c5e73ba6a761b9581cfdb6fde618a0c2e2cc24e62e6)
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
            type_hints = cached_type_hints(_typecheckingstub__79081d3da496e49f8054cf224d3c19c14084df9686495715d7c13deb2b01f4e5)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrNamespace")
    def attr_namespace(self) -> builtins.str:
        '''The namespace to associated with the table.

        :cloudformationAttribute: Namespace
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNamespace"))

    @builtins.property
    @jsii.member(jsii_name="attrTableBucketArn")
    def attr_table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket that contains the table.

        :cloudformationAttribute: TableBucketARN
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTableBucketArn"))

    @builtins.property
    @jsii.member(jsii_name="attrTableName")
    def attr_table_name(self) -> builtins.str:
        '''The name of the table.

        :cloudformationAttribute: TableName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTableName"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="tablePolicyRef")
    def table_policy_ref(self) -> "_aws_s3tables_8ca3fb7b.TablePolicyReference":
        '''A reference to a TablePolicy resource.'''
        return typing.cast("_aws_s3tables_8ca3fb7b.TablePolicyReference", jsii.get(self, "tablePolicyRef"))

    @builtins.property
    @jsii.member(jsii_name="resourcePolicy")
    def resource_policy(self) -> typing.Any:
        '''The ``JSON`` that defines the policy.'''
        return typing.cast(typing.Any, jsii.get(self, "resourcePolicy"))

    @resource_policy.setter
    def resource_policy(self, value: typing.Any) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e5ff64cf2723b6c321a7dae00772c6657abff46b53f326cb7ef2461494ecaead)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "resourcePolicy", value)

    @builtins.property
    @jsii.member(jsii_name="tableArn")
    def table_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table.'''
        return typing.cast(builtins.str, jsii.get(self, "tableArn"))

    @table_arn.setter
    def table_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__87d38159ba1fcdcd6a78891e84e79fef3b2492c5066559f8f91cd5cc6191efe4)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tableArn", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTablePolicyProps",
    jsii_struct_bases=[],
    name_mapping={"resource_policy": "resourcePolicy", "table_arn": "tableArn"},
)
class CfnTablePolicyProps:
    def __init__(self, *, resource_policy: typing.Any, table_arn: builtins.str) -> None:
        '''Properties for defining a ``CfnTablePolicy``.

        :param resource_policy: The ``JSON`` that defines the policy.
        :param table_arn: The Amazon Resource Name (ARN) of the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablepolicy.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            # resource_policy: Any
            
            cfn_table_policy_props = s3tables.CfnTablePolicyProps(
                resource_policy=resource_policy,
                table_arn="tableArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9e4efe8d2b5f3164478497385240c6eecce420e07f634572b7fac929a357ad5f)
            check_type(argname="argument resource_policy", value=resource_policy, expected_type=type_hints["resource_policy"])
            check_type(argname="argument table_arn", value=table_arn, expected_type=type_hints["table_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_policy": resource_policy,
            "table_arn": table_arn,
        }

    @builtins.property
    def resource_policy(self) -> typing.Any:
        '''The ``JSON`` that defines the policy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablepolicy.html#cfn-s3tables-tablepolicy-resourcepolicy
        '''
        result = self._values.get("resource_policy")
        assert result is not None, "Required property 'resource_policy' is missing"
        return typing.cast(typing.Any, result)

    @builtins.property
    def table_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-tablepolicy.html#cfn-s3tables-tablepolicy-tablearn
        '''
        result = self._values.get("table_arn")
        assert result is not None, "Required property 'table_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnTablePolicyProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_s3tables.CfnTableProps",
    jsii_struct_bases=[],
    name_mapping={
        "namespace": "namespace",
        "open_table_format": "openTableFormat",
        "table_bucket_arn": "tableBucketArn",
        "table_name": "tableName",
        "compaction": "compaction",
        "iceberg_metadata": "icebergMetadata",
        "snapshot_management": "snapshotManagement",
        "storage_class_configuration": "storageClassConfiguration",
        "tags": "tags",
        "without_metadata": "withoutMetadata",
    },
)
class CfnTableProps:
    def __init__(
        self,
        *,
        namespace: builtins.str,
        open_table_format: builtins.str,
        table_bucket_arn: builtins.str,
        table_name: builtins.str,
        compaction: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.CompactionProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        iceberg_metadata: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.IcebergMetadataProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        snapshot_management: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.SnapshotManagementProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        storage_class_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnTable.StorageClassConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        without_metadata: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnTable``.

        :param namespace: The name of the namespace.
        :param open_table_format: The format of the table.
        :param table_bucket_arn: The Amazon Resource Name (ARN) of the table bucket to create the table in.
        :param table_name: The name for the table.
        :param compaction: Contains details about the compaction settings for an Iceberg table.
        :param iceberg_metadata: Contains details about the metadata for an Iceberg table.
        :param snapshot_management: Contains details about the Iceberg snapshot management settings for the table.
        :param storage_class_configuration: The configuration details for the storage class of tables or table buckets. This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.
        :param tags: User tags (key-value pairs) to associate with the table.
        :param without_metadata: Indicates that you don't want to specify a schema for the table. This property is mutually exclusive to ``IcebergMetadata`` , and its only possible value is ``Yes`` .

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_s3tables as s3tables
            
            # type: Any
            
            cfn_table_props = s3tables.CfnTableProps(
                namespace="namespace",
                open_table_format="openTableFormat",
                table_bucket_arn="tableBucketArn",
                table_name="tableName",
            
                # the properties below are optional
                compaction=s3tables.CfnTable.CompactionProperty(
                    status="status",
                    target_file_size_mb=123
                ),
                iceberg_metadata=s3tables.CfnTable.IcebergMetadataProperty(
                    iceberg_partition_spec=s3tables.CfnTable.IcebergPartitionSpecProperty(
                        fields=[s3tables.CfnTable.IcebergPartitionFieldProperty(
                            name="name",
                            source_id=123,
                            transform="transform",
            
                            # the properties below are optional
                            field_id=123
                        )],
            
                        # the properties below are optional
                        spec_id=123
                    ),
                    iceberg_schema=s3tables.CfnTable.IcebergSchemaProperty(
                        schema_field_list=[s3tables.CfnTable.SchemaFieldProperty(
                            name="name",
                            type="type",
            
                            # the properties below are optional
                            id=123,
                            required=False
                        )]
                    ),
                    iceberg_schema_v2=s3tables.CfnTable.IcebergSchemaV2Property(
                        schema_v2_field_list=[s3tables.CfnTable.SchemaV2FieldProperty(
                            id=123,
                            name="name",
                            required=False,
                            type=type,
            
                            # the properties below are optional
                            doc="doc"
                        )],
                        schema_v2_field_type="schemaV2FieldType",
            
                        # the properties below are optional
                        identifier_field_ids=[123],
                        schema_id=123
                    ),
                    iceberg_sort_order=s3tables.CfnTable.IcebergSortOrderProperty(
                        fields=[s3tables.CfnTable.IcebergSortFieldProperty(
                            direction="direction",
                            null_order="nullOrder",
                            source_id=123,
                            transform="transform"
                        )],
            
                        # the properties below are optional
                        order_id=123
                    ),
                    table_properties={
                        "table_properties_key": "tableProperties"
                    }
                ),
                snapshot_management=s3tables.CfnTable.SnapshotManagementProperty(
                    max_snapshot_age_hours=123,
                    min_snapshots_to_keep=123,
                    status="status"
                ),
                storage_class_configuration=s3tables.CfnTable.StorageClassConfigurationProperty(
                    storage_class="storageClass"
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                without_metadata="withoutMetadata"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6346a05fb3e021dceca566705037999fa06de23c2e117b37dcdd3e46838b7bc6)
            check_type(argname="argument namespace", value=namespace, expected_type=type_hints["namespace"])
            check_type(argname="argument open_table_format", value=open_table_format, expected_type=type_hints["open_table_format"])
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
            check_type(argname="argument table_name", value=table_name, expected_type=type_hints["table_name"])
            check_type(argname="argument compaction", value=compaction, expected_type=type_hints["compaction"])
            check_type(argname="argument iceberg_metadata", value=iceberg_metadata, expected_type=type_hints["iceberg_metadata"])
            check_type(argname="argument snapshot_management", value=snapshot_management, expected_type=type_hints["snapshot_management"])
            check_type(argname="argument storage_class_configuration", value=storage_class_configuration, expected_type=type_hints["storage_class_configuration"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument without_metadata", value=without_metadata, expected_type=type_hints["without_metadata"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "namespace": namespace,
            "open_table_format": open_table_format,
            "table_bucket_arn": table_bucket_arn,
            "table_name": table_name,
        }
        if compaction is not None:
            self._values["compaction"] = compaction
        if iceberg_metadata is not None:
            self._values["iceberg_metadata"] = iceberg_metadata
        if snapshot_management is not None:
            self._values["snapshot_management"] = snapshot_management
        if storage_class_configuration is not None:
            self._values["storage_class_configuration"] = storage_class_configuration
        if tags is not None:
            self._values["tags"] = tags
        if without_metadata is not None:
            self._values["without_metadata"] = without_metadata

    @builtins.property
    def namespace(self) -> builtins.str:
        '''The name of the namespace.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-namespace
        '''
        result = self._values.get("namespace")
        assert result is not None, "Required property 'namespace' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def open_table_format(self) -> builtins.str:
        '''The format of the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-opentableformat
        '''
        result = self._values.get("open_table_format")
        assert result is not None, "Required property 'open_table_format' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the table bucket to create the table in.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-tablebucketarn
        '''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def table_name(self) -> builtins.str:
        '''The name for the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-tablename
        '''
        result = self._values.get("table_name")
        assert result is not None, "Required property 'table_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def compaction(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.CompactionProperty"]]:
        '''Contains details about the compaction settings for an Iceberg table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-compaction
        '''
        result = self._values.get("compaction")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.CompactionProperty"]], result)

    @builtins.property
    def iceberg_metadata(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergMetadataProperty"]]:
        '''Contains details about the metadata for an Iceberg table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-icebergmetadata
        '''
        result = self._values.get("iceberg_metadata")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.IcebergMetadataProperty"]], result)

    @builtins.property
    def snapshot_management(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SnapshotManagementProperty"]]:
        '''Contains details about the Iceberg snapshot management settings for the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-snapshotmanagement
        '''
        result = self._values.get("snapshot_management")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.SnapshotManagementProperty"]], result)

    @builtins.property
    def storage_class_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.StorageClassConfigurationProperty"]]:
        '''The configuration details for the storage class of tables or table buckets.

        This allows you to optimize storage costs by selecting the appropriate storage class based on your access patterns and performance requirements.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-storageclassconfiguration
        '''
        result = self._values.get("storage_class_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnTable.StorageClassConfigurationProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''User tags (key-value pairs) to associate with the table.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def without_metadata(self) -> typing.Optional[builtins.str]:
        '''Indicates that you don't want to specify a schema for the table.

        This property is mutually exclusive to ``IcebergMetadata`` , and its only possible value is ``Yes`` .

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-s3tables-table.html#cfn-s3tables-table-withoutmetadata
        '''
        result = self._values.get("without_metadata")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnTableProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnNamespace",
    "CfnNamespaceProps",
    "CfnStorageLens",
    "CfnStorageLensProps",
    "CfnTable",
    "CfnTableBucket",
    "CfnTableBucketPolicy",
    "CfnTableBucketPolicyProps",
    "CfnTableBucketProps",
    "CfnTablePolicy",
    "CfnTablePolicyProps",
    "CfnTableProps",
]

publication.publish()

def _typecheckingstub__fd79dcff4893fe1cd3464c1f48689d2a01ad4a5eed6acfd35e21266683ab1f1c(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    namespace: builtins.str,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__295bf56d518b0fd610e3db75ec2ce0bc30b4144b11790d95753978b1a117dcb0(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0dae368df5e118b03066ac5fbad3765e81aa23b31a7288aa2bb824379578614f(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c772aad560ab6b4e840f54665ca3a18a9fcbf362512eb78423617db138b70b0(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__083038783d9a592008992f105965913f4b10d8bc23252afb9a929c22e7cebd06(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8560b7f29623bc1f753b1cf34442c874c6958096b39accf37244c9341879fd81(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5fdadc8758c9f96fac22200567c0d51cfd3e36c943cb9fa46e50cbf9abf25faf(
    *,
    namespace: builtins.str,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7b26af754812a7d1babe18be1f2518b83e5ead57e2c9d4d704e63574839a071c(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    advanced_metrics_categories: typing.Sequence[builtins.str],
    is_enabled: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    storage_lens_configuration_id: builtins.str,
    aws_org: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.AwsOrgProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    data_export: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.DataExportProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    exclude: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.StorageLensScopeProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    include: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.StorageLensScopeProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__501f6fad5675adc95f8a536168bb587b86d70242be809b32c279e4bf81509687(
    resource: _aws_s3tables_8ca3fb7b.IStorageLensRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0cd76a29c76d8d98df87a90f53e8925ef30a6605feef815980395dd7e3b0c552(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8c4b115e73c8b0c260a55443ae6b3e13b4d7f5aec9d5389e14368ebde8e672e0(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a520ad7af2bb37200ef9724d7a69d388b375b6027848136ebdb800a7933c4812(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3354f01636fd7518a7db15459e210cadcf2528023110b56c2a0a753f7c75ce49(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1c04d717f1aead1c7ecc86d387f188441f8ad990987052b31fc949b8c77ab864(
    value: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f33c863b38197cc309816c062005f4066b2474489eafed07645084c1c84273f7(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d59bf6bb4218d6e4be0cd410374ee9fa3e79c1b1d0dde47e270242d42613d26c(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnStorageLens.AwsOrgProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a5a0c25ea75049e721308e291b9da0e09197476f4594591e3161224a3d479653(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnStorageLens.DataExportProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__199d792914a7066e4d2d94b26c892b0a2e44848f379e45937719b036fc8f7fe0(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnStorageLens.StorageLensScopeProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0721b0fbf069fe0fadc2ecfe76b20ce1481017bd8382e306d8a297ab3d36da55(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnStorageLens.StorageLensScopeProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__af89c71e39defca9bfe6850365264158e8315628687f3c4fe40a934e8bb0e9f7(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0919fe5799f31ecdbe7a6e215952456d4651aba0e6dc6fb49536432187feaf49(
    *,
    arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5ab1652d1d444d3f1b250464c61093c8053fbe9edbaed28aa8e3ed7b3a308185(
    *,
    is_enabled: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7fcab3a926b943047735e4fb89d714ea2073d47563876b9f4fe36431c06e7ac4(
    *,
    cloud_watch_metrics: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.CloudWatchMetricsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_bucket_destination: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.S3BucketDestinationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    storage_lens_table_destination: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.StorageLensTableDestinationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1adae6bc6f4165b3e9ec8300ec372fab93c9baee3bc1f91695877a5afc23b63c(
    *,
    sse_algorithm: builtins.str,
    kms_key_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4392aa88360dcf140dd990dbd16d7423991842ebc123f600b6c1be835ae70d37(
    *,
    account_id: builtins.str,
    arn: builtins.str,
    format: builtins.str,
    output_schema_version: builtins.str,
    encryption: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    prefix: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1dab30419147ee651a54e16afd2f0efafa9b1b3a98cc6dfdd930a6740403b74c(
    *,
    regions: typing.Optional[typing.Sequence[builtins.str]] = None,
    table_buckets: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__61ecb103824764d1cd8ce93fe5218eaaed3dd3ead3209aca0dd9f9383264305f(
    *,
    is_enabled: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    encryption: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3cc95218eb2c3d3860b2ce2c3aba6e8498222663c3eeeb01a0c3d9332de51571(
    *,
    advanced_metrics_categories: typing.Sequence[builtins.str],
    is_enabled: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    storage_lens_configuration_id: builtins.str,
    aws_org: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.AwsOrgProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    data_export: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.DataExportProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    exclude: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.StorageLensScopeProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    include: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnStorageLens.StorageLensScopeProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9cb6d8b27037c33c46017d3b0b00b52a14bbd8c0a922c03aca7fff9e327b1420(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    namespace: builtins.str,
    open_table_format: builtins.str,
    table_bucket_arn: builtins.str,
    table_name: builtins.str,
    compaction: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.CompactionProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    iceberg_metadata: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergMetadataProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    snapshot_management: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.SnapshotManagementProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    storage_class_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.StorageClassConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    without_metadata: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__90678bca5485582dd203485c7393151852489f6571bf2d72fc9fb12fc577a089(
    resource: _aws_s3tables_8ca3fb7b.ITableRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__00e16efe404e37a7e831b6239054ba4d8d2c0d6396f13edb1491f10b51492493(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8e9f0a1074447de044514c7c1b5b2cca167912d3e02c228b501f3cc4c1b09a6f(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a82da714fe9043c593e17c8af3ba9310ce4d043a6843c815aa933a3f004a6d5a(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fb40731dfd6256164661895ce0f48c78b8e18c58fb7f27fbb73a3ce7c916c1df(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5892a05d87447cee97d5ab4f41ddb7d6837df87a8b4e6b9d577c79cfe927180a(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7ad6ac8e43e44c04006a5ef80e152c8effbbdb7bf127bd063a6b732c4ee1f9a9(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f410c91375a77f7ed3b5736522dbfb254643b931cd30ea49af6d7d51d9c5ddc5(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4ff6f95f778b64c53b87dfe6f8a117fa9d1583584d475eef7586c75859dcb219(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTable.CompactionProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6f0509a656c9927b41c3ead9b58d6c83257863d2b8d1104c542e1a8435be4160(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTable.IcebergMetadataProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c6c432f4785ee47d59f072204756d42650b9fc3dd3e85a79139ab4f11fb72a43(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTable.SnapshotManagementProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ea3c2d362d15c7224a3738a3840e46d5cbefdc7e92912f6cd5b11579c5ccede3(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTable.StorageClassConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__325161e5105ae7e0c745e5ef4817aaec57d30e105c6645c3b5269abbe859cdf2(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e5d21acaabd2bab58c6f59f334d1b06b0962eb6541244a042a933b5ce009a061(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f49118bb06f06baf9f7618e6cd633803a2486d06b541e59cab8801a6a0983fcc(
    *,
    status: typing.Optional[builtins.str] = None,
    target_file_size_mb: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1e5dc7085346ad722ba37251e910871affc6e3d90d9251cc9d43941978d7cb0a(
    *,
    iceberg_partition_spec: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergPartitionSpecProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    iceberg_schema: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergSchemaProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    iceberg_schema_v2: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergSchemaV2Property, typing.Dict[builtins.str, typing.Any]]]] = None,
    iceberg_sort_order: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergSortOrderProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    table_properties: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Mapping[builtins.str, builtins.str]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__679b9f9b424f47edab87cd4b6cad466311960debebb534717fc0925ffe9efe85(
    *,
    name: builtins.str,
    source_id: jsii.Number,
    transform: builtins.str,
    field_id: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fd8cefed1b3fab403a063d558585bc5545a803ebe6ea8c2cbf760b46844c28fe(
    *,
    fields: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergPartitionFieldProperty, typing.Dict[builtins.str, typing.Any]]]]],
    spec_id: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3613cb002c55c4baeb2517f3445ed9e71396e5ee393d230544d3f1302b471205(
    *,
    schema_field_list: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.SchemaFieldProperty, typing.Dict[builtins.str, typing.Any]]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__56084758b0dca3cdee168a93f36f8d6e489f52256aa69d2dc3476605852557e5(
    *,
    schema_v2_field_list: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.SchemaV2FieldProperty, typing.Dict[builtins.str, typing.Any]]]]],
    schema_v2_field_type: builtins.str,
    identifier_field_ids: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
    schema_id: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f66a803be114d90c4e838cc072f12b7394cc1d0e2ce9f128586effbc4963ed4b(
    *,
    direction: builtins.str,
    null_order: builtins.str,
    source_id: jsii.Number,
    transform: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__36093a774b631f19332c77b446f185d8c83b036f4cc317101f912b619121327b(
    *,
    fields: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergSortFieldProperty, typing.Dict[builtins.str, typing.Any]]]]],
    order_id: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b3f6368f6b334e97c5c50a43ab04d5e784e18fdb0e687d1684b9ad01ad6c1a29(
    *,
    name: builtins.str,
    type: builtins.str,
    id: typing.Optional[jsii.Number] = None,
    required: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__62421cbb513a97e66b63f3192948d572b94886a8c3c4d417d6cdd4b5810517d2(
    *,
    id: jsii.Number,
    name: builtins.str,
    required: typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable],
    type: typing.Any,
    doc: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fa9c2ac7b8956daecf8522166700dd475625d08f131913fda8e01475215f3656(
    *,
    max_snapshot_age_hours: typing.Optional[jsii.Number] = None,
    min_snapshots_to_keep: typing.Optional[jsii.Number] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__563bcef7a3325307b864d89faec4254d09e33cd9621ad501254550469894b861(
    *,
    storage_class: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__de433918cd34eecbcaab0e81b6a287f71a48dd308c2f4d42e07a0e19ce5af0e2(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    table_bucket_name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    logging_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.LoggingConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    metrics_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.MetricsConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    replication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.ReplicationConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    storage_class_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.StorageClassConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    unreferenced_file_removal: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.UnreferencedFileRemovalProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__46becfbe2c3eb358572d1a3014e787d32a1317204ff9517a5402c4a1d15ba806(
    resource: _aws_s3tables_8ca3fb7b.ITableBucketRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6050bcddbffa02bcede6b44794564e77e723c3b4c9d43fe9d48f746176ee4f82(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__40da426af74874eef485654394ab5db25ba5f82e8490b96bd68d9f6318b6654e(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8e15cdb1ab81b354e389c0debd6b2b9d760245945e38c20d735044cde53c3979(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__42ef5079e6a92822a2e6ccbb91b02661f493a7d44dc79dfba0916840dbe44863(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__61499f569b4e5dc20b99defd26e29c6e9b7761b6630e1adec9c20e97e099dd4a(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.EncryptionConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__803d19e4ba3e4702a8f1bfa67b2a48edda6e88b97df71fdeb07be2820a898a67(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.LoggingConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__31b7ae51d65703ba2d4aa73c08a7a5a34ad19b1ca27dd0de7d23e3e5bc20d595(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.MetricsConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__14b361ac299ac02681f62fa559e4fa83032ef0e66dfd83ea8ab593ac9d7db6c7(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.ReplicationConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__81704c8fd77fa700477675d5b83302d93072b2e166550281993e154ea1ac1c36(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.StorageClassConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3bd32e36df516fe785d94d21a1dc923e712becb1b93de4a82fa887f57a6b4823(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__02bf42691243dcbc8ea49c2499d3414260e70a80c4e38a371b64664c49f17e6e(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnTableBucket.UnreferencedFileRemovalProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__659e946ab1ee4bc0eb13a519adc57d2cb4431347d47a9e6cb4d4086a87be1b2a(
    *,
    kms_key_arn: typing.Optional[builtins.str] = None,
    sse_algorithm: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f06f4466fa942a8027d9526b001412aa01b34a1f7e002b99b586f0be6c340aad(
    *,
    target_bucket: builtins.str,
    target_object_key_format: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.TargetObjectKeyFormatProperty, typing.Dict[builtins.str, typing.Any]]],
    target_prefix: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4a462a1fa51e0d85b1c1c751eb482494c139c2d0cdff10d84286172c932d17d6(
    *,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1466375795261b039139f736a94569bfd23a8162a6a201dada2c3559515e6639(
    *,
    partition_date_source: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e2186ff62db969914d25b4efdb80b80293d6f5f158f0ba2791c2ab968e033983(
    *,
    role: builtins.str,
    rules: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.ReplicationRuleProperty, typing.Dict[builtins.str, typing.Any]]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c8497604e9271923eb6550061b92e02210ba5c01bac7953fee25f6924d5ead53(
    *,
    destination_table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__de4e958b803528aedb746b10caacd5f29c89f93e4c34021e1c1323d934241814(
    *,
    destinations: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.ReplicationDestinationProperty, typing.Dict[builtins.str, typing.Any]]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1ccca8ea96b1a2a505f25fdb95f88303626f2373f413d6009bc588849745e54f(
    *,
    storage_class: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6013a71b3e410ec885992b6c66a17765f83924260f8ff7c259adfcc9007b816a(
    *,
    partitioned_prefix: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.PartitionedPrefixProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e5a5e0b11a3cbe8be01a72f3ac6efc85af9472104c94585d26f630d3354c816b(
    *,
    noncurrent_days: typing.Optional[jsii.Number] = None,
    status: typing.Optional[builtins.str] = None,
    unreferenced_days: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e41d1f33249c074a27c8db71a0d74f7ec78216836901a699d5ff7dbdcfdcf89a(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    resource_policy: typing.Any,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__46c0cb49822dc46578f620da3ad60de7eabffc530b372777db6a993dc5320634(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3a8346fde6b51dff587833e7cd68ccdd12e4f80b4b07e756c507ac9d8b81cfdb(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__32d2b3e7f152d93640c11f17b345fb2a9bf95efe6dd3c1235a1d9ca148caae1a(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__60d686568fe0e9bc1be86d3585b33d6e6dcf5d8ec00b2b4b4ba9c5e48ea4cd82(
    value: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9db770e8febae7602179359c1a5975b5ae8be6270348474fc3a1cca79c47ad2b(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__df8972559ed3d0ff90d01d70d1cf8f77869398b91f03a408d49a7b5bee0615a0(
    *,
    resource_policy: typing.Any,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6fb9342a13c0e9f7b21679814e793d7ccc0964ccfe53bc5e0916676b628d20f3(
    *,
    table_bucket_name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    logging_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.LoggingConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    metrics_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.MetricsConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    replication_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.ReplicationConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    storage_class_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.StorageClassConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    unreferenced_file_removal: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTableBucket.UnreferencedFileRemovalProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a411c2784ec9f97ff20ac6b524d48b9d66affbbc6dde8cf88f11829983b62656(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    resource_policy: typing.Any,
    table_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5344b9e00faee1a63c73bf77fe9ecf03bcbfd2ac55cc73899a33c2c80c50deef(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f0a3947da1bdccb78be78c5e73ba6a761b9581cfdb6fde618a0c2e2cc24e62e6(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__79081d3da496e49f8054cf224d3c19c14084df9686495715d7c13deb2b01f4e5(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e5ff64cf2723b6c321a7dae00772c6657abff46b53f326cb7ef2461494ecaead(
    value: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__87d38159ba1fcdcd6a78891e84e79fef3b2492c5066559f8f91cd5cc6191efe4(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9e4efe8d2b5f3164478497385240c6eecce420e07f634572b7fac929a357ad5f(
    *,
    resource_policy: typing.Any,
    table_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6346a05fb3e021dceca566705037999fa06de23c2e117b37dcdd3e46838b7bc6(
    *,
    namespace: builtins.str,
    open_table_format: builtins.str,
    table_bucket_arn: builtins.str,
    table_name: builtins.str,
    compaction: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.CompactionProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    iceberg_metadata: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.IcebergMetadataProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    snapshot_management: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.SnapshotManagementProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    storage_class_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnTable.StorageClassConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    without_metadata: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass
