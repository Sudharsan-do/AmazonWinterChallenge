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


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.alexa_ask.ISkillRef")
class ISkillRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Skill.'''

    @builtins.property
    @jsii.member(jsii_name="skillRef")
    def skill_ref(self) -> "SkillReference":
        '''A reference to a Skill resource.'''
        ...


class _ISkillRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Skill.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.alexa_ask.ISkillRef"

    @builtins.property
    @jsii.member(jsii_name="skillRef")
    def skill_ref(self) -> "SkillReference":
        '''A reference to a Skill resource.'''
        return typing.cast("SkillReference", jsii.get(self, "skillRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISkillRef).__jsii_proxy_class__ = lambda : _ISkillRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.alexa_ask.SkillReference",
    jsii_struct_bases=[],
    name_mapping={"skill_id": "skillId"},
)
class SkillReference:
    def __init__(self, *, skill_id: builtins.str) -> None:
        '''A reference to a Skill resource.

        :param skill_id: The Id of the Skill resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import alexa_ask as interfaces_alexa_ask
            
            skill_reference = interfaces_alexa_ask.SkillReference(
                skill_id="skillId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4a2105d94d669bb27a84d58b9b064f01439b0647288f66769d4b889a788c79a1)
            check_type(argname="argument skill_id", value=skill_id, expected_type=type_hints["skill_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "skill_id": skill_id,
        }

    @builtins.property
    def skill_id(self) -> builtins.str:
        '''The Id of the Skill resource.'''
        result = self._values.get("skill_id")
        assert result is not None, "Required property 'skill_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SkillReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ISkillRef",
    "SkillReference",
]

publication.publish()

def _typecheckingstub__4a2105d94d669bb27a84d58b9b064f01439b0647288f66769d4b889a788c79a1(
    *,
    skill_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [ISkillRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
