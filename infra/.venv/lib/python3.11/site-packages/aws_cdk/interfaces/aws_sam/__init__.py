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
    jsii_type="aws-cdk-lib.interfaces.aws_sam.ApiReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class ApiReference:
    def __init__(self) -> None:
        '''A reference to a Api resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            api_reference = interfaces_sam.ApiReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApiReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.ApplicationReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class ApplicationReference:
    def __init__(self) -> None:
        '''A reference to a Application resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            application_reference = interfaces_sam.ApplicationReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApplicationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.FunctionReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class FunctionReference:
    def __init__(self) -> None:
        '''A reference to a Function resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            function_reference = interfaces_sam.FunctionReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FunctionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.HttpApiReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class HttpApiReference:
    def __init__(self) -> None:
        '''A reference to a HttpApi resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            http_api_reference = interfaces_sam.HttpApiReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HttpApiReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.IApiRef")
class IApiRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Api.'''

    @builtins.property
    @jsii.member(jsii_name="apiRef")
    def api_ref(self) -> "ApiReference":
        '''A reference to a Api resource.'''
        ...


class _IApiRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Api.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.IApiRef"

    @builtins.property
    @jsii.member(jsii_name="apiRef")
    def api_ref(self) -> "ApiReference":
        '''A reference to a Api resource.'''
        return typing.cast("ApiReference", jsii.get(self, "apiRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApiRef).__jsii_proxy_class__ = lambda : _IApiRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.IApplicationRef")
class IApplicationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Application.'''

    @builtins.property
    @jsii.member(jsii_name="applicationRef")
    def application_ref(self) -> "ApplicationReference":
        '''A reference to a Application resource.'''
        ...


class _IApplicationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Application.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.IApplicationRef"

    @builtins.property
    @jsii.member(jsii_name="applicationRef")
    def application_ref(self) -> "ApplicationReference":
        '''A reference to a Application resource.'''
        return typing.cast("ApplicationReference", jsii.get(self, "applicationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApplicationRef).__jsii_proxy_class__ = lambda : _IApplicationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.IFunctionRef")
class IFunctionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Function.'''

    @builtins.property
    @jsii.member(jsii_name="functionRef")
    def function_ref(self) -> "FunctionReference":
        '''A reference to a Function resource.'''
        ...


class _IFunctionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Function.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.IFunctionRef"

    @builtins.property
    @jsii.member(jsii_name="functionRef")
    def function_ref(self) -> "FunctionReference":
        '''A reference to a Function resource.'''
        return typing.cast("FunctionReference", jsii.get(self, "functionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFunctionRef).__jsii_proxy_class__ = lambda : _IFunctionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.IHttpApiRef")
class IHttpApiRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a HttpApi.'''

    @builtins.property
    @jsii.member(jsii_name="httpApiRef")
    def http_api_ref(self) -> "HttpApiReference":
        '''A reference to a HttpApi resource.'''
        ...


class _IHttpApiRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a HttpApi.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.IHttpApiRef"

    @builtins.property
    @jsii.member(jsii_name="httpApiRef")
    def http_api_ref(self) -> "HttpApiReference":
        '''A reference to a HttpApi resource.'''
        return typing.cast("HttpApiReference", jsii.get(self, "httpApiRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHttpApiRef).__jsii_proxy_class__ = lambda : _IHttpApiRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.ILayerVersionRef")
class ILayerVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a LayerVersion.'''

    @builtins.property
    @jsii.member(jsii_name="layerVersionRef")
    def layer_version_ref(self) -> "LayerVersionReference":
        '''A reference to a LayerVersion resource.'''
        ...


class _ILayerVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a LayerVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.ILayerVersionRef"

    @builtins.property
    @jsii.member(jsii_name="layerVersionRef")
    def layer_version_ref(self) -> "LayerVersionReference":
        '''A reference to a LayerVersion resource.'''
        return typing.cast("LayerVersionReference", jsii.get(self, "layerVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ILayerVersionRef).__jsii_proxy_class__ = lambda : _ILayerVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.ISimpleTableRef")
class ISimpleTableRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a SimpleTable.'''

    @builtins.property
    @jsii.member(jsii_name="simpleTableRef")
    def simple_table_ref(self) -> "SimpleTableReference":
        '''A reference to a SimpleTable resource.'''
        ...


class _ISimpleTableRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a SimpleTable.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.ISimpleTableRef"

    @builtins.property
    @jsii.member(jsii_name="simpleTableRef")
    def simple_table_ref(self) -> "SimpleTableReference":
        '''A reference to a SimpleTable resource.'''
        return typing.cast("SimpleTableReference", jsii.get(self, "simpleTableRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISimpleTableRef).__jsii_proxy_class__ = lambda : _ISimpleTableRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sam.IStateMachineRef")
class IStateMachineRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a StateMachine.'''

    @builtins.property
    @jsii.member(jsii_name="stateMachineRef")
    def state_machine_ref(self) -> "StateMachineReference":
        '''A reference to a StateMachine resource.'''
        ...


class _IStateMachineRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a StateMachine.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sam.IStateMachineRef"

    @builtins.property
    @jsii.member(jsii_name="stateMachineRef")
    def state_machine_ref(self) -> "StateMachineReference":
        '''A reference to a StateMachine resource.'''
        return typing.cast("StateMachineReference", jsii.get(self, "stateMachineRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStateMachineRef).__jsii_proxy_class__ = lambda : _IStateMachineRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.LayerVersionReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class LayerVersionReference:
    def __init__(self) -> None:
        '''A reference to a LayerVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            layer_version_reference = interfaces_sam.LayerVersionReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "LayerVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.SimpleTableReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class SimpleTableReference:
    def __init__(self) -> None:
        '''A reference to a SimpleTable resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            simple_table_reference = interfaces_sam.SimpleTableReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SimpleTableReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sam.StateMachineReference",
    jsii_struct_bases=[],
    name_mapping={},
)
class StateMachineReference:
    def __init__(self) -> None:
        '''A reference to a StateMachine resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sam as interfaces_sam
            
            state_machine_reference = interfaces_sam.StateMachineReference()
        '''
        self._values: typing.Dict[builtins.str, typing.Any] = {}

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StateMachineReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ApiReference",
    "ApplicationReference",
    "FunctionReference",
    "HttpApiReference",
    "IApiRef",
    "IApplicationRef",
    "IFunctionRef",
    "IHttpApiRef",
    "ILayerVersionRef",
    "ISimpleTableRef",
    "IStateMachineRef",
    "LayerVersionReference",
    "SimpleTableReference",
    "StateMachineReference",
]

publication.publish()

for cls in [IApiRef, IApplicationRef, IFunctionRef, IHttpApiRef, ILayerVersionRef, ISimpleTableRef, IStateMachineRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
