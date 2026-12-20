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


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cassandra.IKeyspaceRef")
class IKeyspaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Keyspace.'''

    @builtins.property
    @jsii.member(jsii_name="keyspaceRef")
    def keyspace_ref(self) -> "KeyspaceReference":
        '''A reference to a Keyspace resource.'''
        ...


class _IKeyspaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Keyspace.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cassandra.IKeyspaceRef"

    @builtins.property
    @jsii.member(jsii_name="keyspaceRef")
    def keyspace_ref(self) -> "KeyspaceReference":
        '''A reference to a Keyspace resource.'''
        return typing.cast("KeyspaceReference", jsii.get(self, "keyspaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IKeyspaceRef).__jsii_proxy_class__ = lambda : _IKeyspaceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cassandra.ITableRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cassandra.ITableRef"

    @builtins.property
    @jsii.member(jsii_name="tableRef")
    def table_ref(self) -> "TableReference":
        '''A reference to a Table resource.'''
        return typing.cast("TableReference", jsii.get(self, "tableRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITableRef).__jsii_proxy_class__ = lambda : _ITableRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_cassandra.ITypeRef")
class ITypeRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Type.'''

    @builtins.property
    @jsii.member(jsii_name="typeRef")
    def type_ref(self) -> "TypeReference":
        '''A reference to a Type resource.'''
        ...


class _ITypeRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Type.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_cassandra.ITypeRef"

    @builtins.property
    @jsii.member(jsii_name="typeRef")
    def type_ref(self) -> "TypeReference":
        '''A reference to a Type resource.'''
        return typing.cast("TypeReference", jsii.get(self, "typeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITypeRef).__jsii_proxy_class__ = lambda : _ITypeRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cassandra.KeyspaceReference",
    jsii_struct_bases=[],
    name_mapping={"keyspace_name": "keyspaceName"},
)
class KeyspaceReference:
    def __init__(self, *, keyspace_name: builtins.str) -> None:
        '''A reference to a Keyspace resource.

        :param keyspace_name: The KeyspaceName of the Keyspace resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cassandra as interfaces_cassandra
            
            keyspace_reference = interfaces_cassandra.KeyspaceReference(
                keyspace_name="keyspaceName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fc0d753836cd041e1b05ee95877283f6b5b750f64e052cdef38fb1696ddc1f71)
            check_type(argname="argument keyspace_name", value=keyspace_name, expected_type=type_hints["keyspace_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "keyspace_name": keyspace_name,
        }

    @builtins.property
    def keyspace_name(self) -> builtins.str:
        '''The KeyspaceName of the Keyspace resource.'''
        result = self._values.get("keyspace_name")
        assert result is not None, "Required property 'keyspace_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "KeyspaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cassandra.TableReference",
    jsii_struct_bases=[],
    name_mapping={"keyspace_name": "keyspaceName", "table_name": "tableName"},
)
class TableReference:
    def __init__(
        self,
        *,
        keyspace_name: builtins.str,
        table_name: builtins.str,
    ) -> None:
        '''A reference to a Table resource.

        :param keyspace_name: The KeyspaceName of the Table resource.
        :param table_name: The TableName of the Table resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cassandra as interfaces_cassandra
            
            table_reference = interfaces_cassandra.TableReference(
                keyspace_name="keyspaceName",
                table_name="tableName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0d9110ed91ad7506d3d63c21f49e4f422ab7dfc099f42a7a3ed964067e567abc)
            check_type(argname="argument keyspace_name", value=keyspace_name, expected_type=type_hints["keyspace_name"])
            check_type(argname="argument table_name", value=table_name, expected_type=type_hints["table_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "keyspace_name": keyspace_name,
            "table_name": table_name,
        }

    @builtins.property
    def keyspace_name(self) -> builtins.str:
        '''The KeyspaceName of the Table resource.'''
        result = self._values.get("keyspace_name")
        assert result is not None, "Required property 'keyspace_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def table_name(self) -> builtins.str:
        '''The TableName of the Table resource.'''
        result = self._values.get("table_name")
        assert result is not None, "Required property 'table_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TableReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_cassandra.TypeReference",
    jsii_struct_bases=[],
    name_mapping={"keyspace_name": "keyspaceName", "type_name": "typeName"},
)
class TypeReference:
    def __init__(self, *, keyspace_name: builtins.str, type_name: builtins.str) -> None:
        '''A reference to a Type resource.

        :param keyspace_name: The KeyspaceName of the Type resource.
        :param type_name: The TypeName of the Type resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_cassandra as interfaces_cassandra
            
            type_reference = interfaces_cassandra.TypeReference(
                keyspace_name="keyspaceName",
                type_name="typeName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6a94f1d1b9cf43e51c9c314f470a36db3a2060e9c64df91318dd46ed316ba5d0)
            check_type(argname="argument keyspace_name", value=keyspace_name, expected_type=type_hints["keyspace_name"])
            check_type(argname="argument type_name", value=type_name, expected_type=type_hints["type_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "keyspace_name": keyspace_name,
            "type_name": type_name,
        }

    @builtins.property
    def keyspace_name(self) -> builtins.str:
        '''The KeyspaceName of the Type resource.'''
        result = self._values.get("keyspace_name")
        assert result is not None, "Required property 'keyspace_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def type_name(self) -> builtins.str:
        '''The TypeName of the Type resource.'''
        result = self._values.get("type_name")
        assert result is not None, "Required property 'type_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TypeReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "IKeyspaceRef",
    "ITableRef",
    "ITypeRef",
    "KeyspaceReference",
    "TableReference",
    "TypeReference",
]

publication.publish()

def _typecheckingstub__fc0d753836cd041e1b05ee95877283f6b5b750f64e052cdef38fb1696ddc1f71(
    *,
    keyspace_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0d9110ed91ad7506d3d63c21f49e4f422ab7dfc099f42a7a3ed964067e567abc(
    *,
    keyspace_name: builtins.str,
    table_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a94f1d1b9cf43e51c9c314f470a36db3a2060e9c64df91318dd46ed316ba5d0(
    *,
    keyspace_name: builtins.str,
    type_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IKeyspaceRef, ITableRef, ITypeRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
