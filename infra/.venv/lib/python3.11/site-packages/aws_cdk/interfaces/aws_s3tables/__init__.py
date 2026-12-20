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


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.INamespaceRef")
class INamespaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Namespace.'''

    @builtins.property
    @jsii.member(jsii_name="namespaceRef")
    def namespace_ref(self) -> "NamespaceReference":
        '''A reference to a Namespace resource.'''
        ...


class _INamespaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Namespace.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.INamespaceRef"

    @builtins.property
    @jsii.member(jsii_name="namespaceRef")
    def namespace_ref(self) -> "NamespaceReference":
        '''A reference to a Namespace resource.'''
        return typing.cast("NamespaceReference", jsii.get(self, "namespaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INamespaceRef).__jsii_proxy_class__ = lambda : _INamespaceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.IStorageLensRef")
class IStorageLensRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a StorageLens.'''

    @builtins.property
    @jsii.member(jsii_name="storageLensRef")
    def storage_lens_ref(self) -> "StorageLensReference":
        '''A reference to a StorageLens resource.'''
        ...


class _IStorageLensRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a StorageLens.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.IStorageLensRef"

    @builtins.property
    @jsii.member(jsii_name="storageLensRef")
    def storage_lens_ref(self) -> "StorageLensReference":
        '''A reference to a StorageLens resource.'''
        return typing.cast("StorageLensReference", jsii.get(self, "storageLensRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStorageLensRef).__jsii_proxy_class__ = lambda : _IStorageLensRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.ITableBucketPolicyRef")
class ITableBucketPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a TableBucketPolicy.'''

    @builtins.property
    @jsii.member(jsii_name="tableBucketPolicyRef")
    def table_bucket_policy_ref(self) -> "TableBucketPolicyReference":
        '''A reference to a TableBucketPolicy resource.'''
        ...


class _ITableBucketPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a TableBucketPolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.ITableBucketPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="tableBucketPolicyRef")
    def table_bucket_policy_ref(self) -> "TableBucketPolicyReference":
        '''A reference to a TableBucketPolicy resource.'''
        return typing.cast("TableBucketPolicyReference", jsii.get(self, "tableBucketPolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITableBucketPolicyRef).__jsii_proxy_class__ = lambda : _ITableBucketPolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.ITableBucketRef")
class ITableBucketRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a TableBucket.'''

    @builtins.property
    @jsii.member(jsii_name="tableBucketRef")
    def table_bucket_ref(self) -> "TableBucketReference":
        '''A reference to a TableBucket resource.'''
        ...


class _ITableBucketRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a TableBucket.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.ITableBucketRef"

    @builtins.property
    @jsii.member(jsii_name="tableBucketRef")
    def table_bucket_ref(self) -> "TableBucketReference":
        '''A reference to a TableBucket resource.'''
        return typing.cast("TableBucketReference", jsii.get(self, "tableBucketRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITableBucketRef).__jsii_proxy_class__ = lambda : _ITableBucketRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.ITablePolicyRef")
class ITablePolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a TablePolicy.'''

    @builtins.property
    @jsii.member(jsii_name="tablePolicyRef")
    def table_policy_ref(self) -> "TablePolicyReference":
        '''A reference to a TablePolicy resource.'''
        ...


class _ITablePolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a TablePolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.ITablePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="tablePolicyRef")
    def table_policy_ref(self) -> "TablePolicyReference":
        '''A reference to a TablePolicy resource.'''
        return typing.cast("TablePolicyReference", jsii.get(self, "tablePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITablePolicyRef).__jsii_proxy_class__ = lambda : _ITablePolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_s3tables.ITableRef")
class ITableRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Table.'''

    @builtins.property
    @jsii.member(jsii_name="tableRef")
    def table_ref(self) -> "TableReference":
        '''A reference to a Table resource.'''
        ...


class _ITableRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Table.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_s3tables.ITableRef"

    @builtins.property
    @jsii.member(jsii_name="tableRef")
    def table_ref(self) -> "TableReference":
        '''A reference to a Table resource.'''
        return typing.cast("TableReference", jsii.get(self, "tableRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITableRef).__jsii_proxy_class__ = lambda : _ITableRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.NamespaceReference",
    jsii_struct_bases=[],
    name_mapping={"namespace": "namespace", "table_bucket_arn": "tableBucketArn"},
)
class NamespaceReference:
    def __init__(
        self,
        *,
        namespace: builtins.str,
        table_bucket_arn: builtins.str,
    ) -> None:
        '''A reference to a Namespace resource.

        :param namespace: The Namespace of the Namespace resource.
        :param table_bucket_arn: The TableBucketARN of the Namespace resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            namespace_reference = interfaces_s3tables.NamespaceReference(
                namespace="namespace",
                table_bucket_arn="tableBucketArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__769c2eb3c2914dbd75fc67980d6fd8dc4704fe32d9503bb3d89c0052dc522e22)
            check_type(argname="argument namespace", value=namespace, expected_type=type_hints["namespace"])
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "namespace": namespace,
            "table_bucket_arn": table_bucket_arn,
        }

    @builtins.property
    def namespace(self) -> builtins.str:
        '''The Namespace of the Namespace resource.'''
        result = self._values.get("namespace")
        assert result is not None, "Required property 'namespace' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The TableBucketARN of the Namespace resource.'''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NamespaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.StorageLensReference",
    jsii_struct_bases=[],
    name_mapping={"storage_lens_arn": "storageLensArn"},
)
class StorageLensReference:
    def __init__(self, *, storage_lens_arn: builtins.str) -> None:
        '''A reference to a StorageLens resource.

        :param storage_lens_arn: The StorageLensArn of the StorageLens resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            storage_lens_reference = interfaces_s3tables.StorageLensReference(
                storage_lens_arn="storageLensArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0878a80c9672727568589d5a3910f4998dc3aa573ba02d0ea1cfa85e24b13ae5)
            check_type(argname="argument storage_lens_arn", value=storage_lens_arn, expected_type=type_hints["storage_lens_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "storage_lens_arn": storage_lens_arn,
        }

    @builtins.property
    def storage_lens_arn(self) -> builtins.str:
        '''The StorageLensArn of the StorageLens resource.'''
        result = self._values.get("storage_lens_arn")
        assert result is not None, "Required property 'storage_lens_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StorageLensReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.TableBucketPolicyReference",
    jsii_struct_bases=[],
    name_mapping={"table_bucket_arn": "tableBucketArn"},
)
class TableBucketPolicyReference:
    def __init__(self, *, table_bucket_arn: builtins.str) -> None:
        '''A reference to a TableBucketPolicy resource.

        :param table_bucket_arn: The TableBucketARN of the TableBucketPolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            table_bucket_policy_reference = interfaces_s3tables.TableBucketPolicyReference(
                table_bucket_arn="tableBucketArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ac3df4e653a51813567ce9a1405bcbffaaab69af66c1bdd8a4ff9e5759c4ef47)
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "table_bucket_arn": table_bucket_arn,
        }

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The TableBucketARN of the TableBucketPolicy resource.'''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TableBucketPolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.TableBucketReference",
    jsii_struct_bases=[],
    name_mapping={"table_bucket_arn": "tableBucketArn"},
)
class TableBucketReference:
    def __init__(self, *, table_bucket_arn: builtins.str) -> None:
        '''A reference to a TableBucket resource.

        :param table_bucket_arn: The TableBucketARN of the TableBucket resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            table_bucket_reference = interfaces_s3tables.TableBucketReference(
                table_bucket_arn="tableBucketArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ab47e4b70198d3821edeaa467fb3b68145e801287014631d803d69036d4647bf)
            check_type(argname="argument table_bucket_arn", value=table_bucket_arn, expected_type=type_hints["table_bucket_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "table_bucket_arn": table_bucket_arn,
        }

    @builtins.property
    def table_bucket_arn(self) -> builtins.str:
        '''The TableBucketARN of the TableBucket resource.'''
        result = self._values.get("table_bucket_arn")
        assert result is not None, "Required property 'table_bucket_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TableBucketReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.TablePolicyReference",
    jsii_struct_bases=[],
    name_mapping={"table_arn": "tableArn"},
)
class TablePolicyReference:
    def __init__(self, *, table_arn: builtins.str) -> None:
        '''A reference to a TablePolicy resource.

        :param table_arn: The TableARN of the TablePolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            table_policy_reference = interfaces_s3tables.TablePolicyReference(
                table_arn="tableArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__42326fef6bef2084b71f2902b0cc9888ea9338c0e1c16e36a9a255fbf3c3d98e)
            check_type(argname="argument table_arn", value=table_arn, expected_type=type_hints["table_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "table_arn": table_arn,
        }

    @builtins.property
    def table_arn(self) -> builtins.str:
        '''The TableARN of the TablePolicy resource.'''
        result = self._values.get("table_arn")
        assert result is not None, "Required property 'table_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TablePolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_s3tables.TableReference",
    jsii_struct_bases=[],
    name_mapping={"table_arn": "tableArn"},
)
class TableReference:
    def __init__(self, *, table_arn: builtins.str) -> None:
        '''A reference to a Table resource.

        :param table_arn: The TableARN of the Table resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_s3tables as interfaces_s3tables
            
            table_reference = interfaces_s3tables.TableReference(
                table_arn="tableArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2df438cc32b11b0de6320fbbdc2453915a1766092e7471e03d5d8fc7b0dd698b)
            check_type(argname="argument table_arn", value=table_arn, expected_type=type_hints["table_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "table_arn": table_arn,
        }

    @builtins.property
    def table_arn(self) -> builtins.str:
        '''The TableARN of the Table resource.'''
        result = self._values.get("table_arn")
        assert result is not None, "Required property 'table_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TableReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "INamespaceRef",
    "IStorageLensRef",
    "ITableBucketPolicyRef",
    "ITableBucketRef",
    "ITablePolicyRef",
    "ITableRef",
    "NamespaceReference",
    "StorageLensReference",
    "TableBucketPolicyReference",
    "TableBucketReference",
    "TablePolicyReference",
    "TableReference",
]

publication.publish()

def _typecheckingstub__769c2eb3c2914dbd75fc67980d6fd8dc4704fe32d9503bb3d89c0052dc522e22(
    *,
    namespace: builtins.str,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0878a80c9672727568589d5a3910f4998dc3aa573ba02d0ea1cfa85e24b13ae5(
    *,
    storage_lens_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ac3df4e653a51813567ce9a1405bcbffaaab69af66c1bdd8a4ff9e5759c4ef47(
    *,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ab47e4b70198d3821edeaa467fb3b68145e801287014631d803d69036d4647bf(
    *,
    table_bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__42326fef6bef2084b71f2902b0cc9888ea9338c0e1c16e36a9a255fbf3c3d98e(
    *,
    table_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2df438cc32b11b0de6320fbbdc2453915a1766092e7471e03d5d8fc7b0dd698b(
    *,
    table_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [INamespaceRef, IStorageLensRef, ITableBucketPolicyRef, ITableBucketRef, ITablePolicyRef, ITableRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
