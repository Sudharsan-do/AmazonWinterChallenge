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
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.CalculatedAttributeDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={
        "calculated_attribute_name": "calculatedAttributeName",
        "domain_name": "domainName",
    },
)
class CalculatedAttributeDefinitionReference:
    def __init__(
        self,
        *,
        calculated_attribute_name: builtins.str,
        domain_name: builtins.str,
    ) -> None:
        '''A reference to a CalculatedAttributeDefinition resource.

        :param calculated_attribute_name: The CalculatedAttributeName of the CalculatedAttributeDefinition resource.
        :param domain_name: The DomainName of the CalculatedAttributeDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            calculated_attribute_definition_reference = interfaces_customerprofiles.CalculatedAttributeDefinitionReference(
                calculated_attribute_name="calculatedAttributeName",
                domain_name="domainName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__69c9f928479930b4b44080f25dd85b476623eec3824c328993708294648462b1)
            check_type(argname="argument calculated_attribute_name", value=calculated_attribute_name, expected_type=type_hints["calculated_attribute_name"])
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "calculated_attribute_name": calculated_attribute_name,
            "domain_name": domain_name,
        }

    @builtins.property
    def calculated_attribute_name(self) -> builtins.str:
        '''The CalculatedAttributeName of the CalculatedAttributeDefinition resource.'''
        result = self._values.get("calculated_attribute_name")
        assert result is not None, "Required property 'calculated_attribute_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the CalculatedAttributeDefinition resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CalculatedAttributeDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.DomainObjectTypeReference",
    jsii_struct_bases=[],
    name_mapping={"domain_name": "domainName", "object_type_name": "objectTypeName"},
)
class DomainObjectTypeReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        object_type_name: builtins.str,
    ) -> None:
        '''A reference to a DomainObjectType resource.

        :param domain_name: The DomainName of the DomainObjectType resource.
        :param object_type_name: The ObjectTypeName of the DomainObjectType resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            domain_object_type_reference = interfaces_customerprofiles.DomainObjectTypeReference(
                domain_name="domainName",
                object_type_name="objectTypeName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2f3e71ba7f93ac45d9f086fdb183490a2cf37929f784dbd03e381f61157bfac8)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument object_type_name", value=object_type_name, expected_type=type_hints["object_type_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "object_type_name": object_type_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the DomainObjectType resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def object_type_name(self) -> builtins.str:
        '''The ObjectTypeName of the DomainObjectType resource.'''
        result = self._values.get("object_type_name")
        assert result is not None, "Required property 'object_type_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainObjectTypeReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.DomainReference",
    jsii_struct_bases=[],
    name_mapping={"domain_name": "domainName"},
)
class DomainReference:
    def __init__(self, *, domain_name: builtins.str) -> None:
        '''A reference to a Domain resource.

        :param domain_name: The DomainName of the Domain resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            domain_reference = interfaces_customerprofiles.DomainReference(
                domain_name="domainName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__085431f7ef067509a28b7dcfd8d0009bde06b147b2e50777fc5636a355898a85)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the Domain resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DomainReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.EventStreamReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_name": "domainName",
        "event_stream_arn": "eventStreamArn",
        "event_stream_name": "eventStreamName",
    },
)
class EventStreamReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        event_stream_arn: builtins.str,
        event_stream_name: builtins.str,
    ) -> None:
        '''A reference to a EventStream resource.

        :param domain_name: The DomainName of the EventStream resource.
        :param event_stream_arn: The ARN of the EventStream resource.
        :param event_stream_name: The EventStreamName of the EventStream resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            event_stream_reference = interfaces_customerprofiles.EventStreamReference(
                domain_name="domainName",
                event_stream_arn="eventStreamArn",
                event_stream_name="eventStreamName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f85d0947924869d1226fd3a731b5037d6538589e1a7a8c514366dc5156e00a23)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument event_stream_arn", value=event_stream_arn, expected_type=type_hints["event_stream_arn"])
            check_type(argname="argument event_stream_name", value=event_stream_name, expected_type=type_hints["event_stream_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "event_stream_arn": event_stream_arn,
            "event_stream_name": event_stream_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the EventStream resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def event_stream_arn(self) -> builtins.str:
        '''The ARN of the EventStream resource.'''
        result = self._values.get("event_stream_arn")
        assert result is not None, "Required property 'event_stream_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def event_stream_name(self) -> builtins.str:
        '''The EventStreamName of the EventStream resource.'''
        result = self._values.get("event_stream_name")
        assert result is not None, "Required property 'event_stream_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EventStreamReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.EventTriggerReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_name": "domainName",
        "event_trigger_name": "eventTriggerName",
    },
)
class EventTriggerReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        event_trigger_name: builtins.str,
    ) -> None:
        '''A reference to a EventTrigger resource.

        :param domain_name: The DomainName of the EventTrigger resource.
        :param event_trigger_name: The EventTriggerName of the EventTrigger resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            event_trigger_reference = interfaces_customerprofiles.EventTriggerReference(
                domain_name="domainName",
                event_trigger_name="eventTriggerName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__84611b6f2bbd585ebcc9429b7fcf0cc74a8710c38b133dc685a584140c6db520)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument event_trigger_name", value=event_trigger_name, expected_type=type_hints["event_trigger_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "event_trigger_name": event_trigger_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the EventTrigger resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def event_trigger_name(self) -> builtins.str:
        '''The EventTriggerName of the EventTrigger resource.'''
        result = self._values.get("event_trigger_name")
        assert result is not None, "Required property 'event_trigger_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EventTriggerReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.ICalculatedAttributeDefinitionRef"
)
class ICalculatedAttributeDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CalculatedAttributeDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="calculatedAttributeDefinitionRef")
    def calculated_attribute_definition_ref(
        self,
    ) -> "CalculatedAttributeDefinitionReference":
        '''A reference to a CalculatedAttributeDefinition resource.'''
        ...


class _ICalculatedAttributeDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CalculatedAttributeDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.ICalculatedAttributeDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="calculatedAttributeDefinitionRef")
    def calculated_attribute_definition_ref(
        self,
    ) -> "CalculatedAttributeDefinitionReference":
        '''A reference to a CalculatedAttributeDefinition resource.'''
        return typing.cast("CalculatedAttributeDefinitionReference", jsii.get(self, "calculatedAttributeDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICalculatedAttributeDefinitionRef).__jsii_proxy_class__ = lambda : _ICalculatedAttributeDefinitionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IDomainObjectTypeRef"
)
class IDomainObjectTypeRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DomainObjectType.'''

    @builtins.property
    @jsii.member(jsii_name="domainObjectTypeRef")
    def domain_object_type_ref(self) -> "DomainObjectTypeReference":
        '''A reference to a DomainObjectType resource.'''
        ...


class _IDomainObjectTypeRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DomainObjectType.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IDomainObjectTypeRef"

    @builtins.property
    @jsii.member(jsii_name="domainObjectTypeRef")
    def domain_object_type_ref(self) -> "DomainObjectTypeReference":
        '''A reference to a DomainObjectType resource.'''
        return typing.cast("DomainObjectTypeReference", jsii.get(self, "domainObjectTypeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainObjectTypeRef).__jsii_proxy_class__ = lambda : _IDomainObjectTypeRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IDomainRef")
class IDomainRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Domain.'''

    @builtins.property
    @jsii.member(jsii_name="domainRef")
    def domain_ref(self) -> "DomainReference":
        '''A reference to a Domain resource.'''
        ...


class _IDomainRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Domain.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IDomainRef"

    @builtins.property
    @jsii.member(jsii_name="domainRef")
    def domain_ref(self) -> "DomainReference":
        '''A reference to a Domain resource.'''
        return typing.cast("DomainReference", jsii.get(self, "domainRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainRef).__jsii_proxy_class__ = lambda : _IDomainRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IEventStreamRef"
)
class IEventStreamRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EventStream.'''

    @builtins.property
    @jsii.member(jsii_name="eventStreamRef")
    def event_stream_ref(self) -> "EventStreamReference":
        '''A reference to a EventStream resource.'''
        ...


class _IEventStreamRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EventStream.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IEventStreamRef"

    @builtins.property
    @jsii.member(jsii_name="eventStreamRef")
    def event_stream_ref(self) -> "EventStreamReference":
        '''A reference to a EventStream resource.'''
        return typing.cast("EventStreamReference", jsii.get(self, "eventStreamRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEventStreamRef).__jsii_proxy_class__ = lambda : _IEventStreamRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IEventTriggerRef"
)
class IEventTriggerRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EventTrigger.'''

    @builtins.property
    @jsii.member(jsii_name="eventTriggerRef")
    def event_trigger_ref(self) -> "EventTriggerReference":
        '''A reference to a EventTrigger resource.'''
        ...


class _IEventTriggerRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EventTrigger.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IEventTriggerRef"

    @builtins.property
    @jsii.member(jsii_name="eventTriggerRef")
    def event_trigger_ref(self) -> "EventTriggerReference":
        '''A reference to a EventTrigger resource.'''
        return typing.cast("EventTriggerReference", jsii.get(self, "eventTriggerRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEventTriggerRef).__jsii_proxy_class__ = lambda : _IEventTriggerRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IIntegrationRef"
)
class IIntegrationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Integration.'''

    @builtins.property
    @jsii.member(jsii_name="integrationRef")
    def integration_ref(self) -> "IntegrationReference":
        '''A reference to a Integration resource.'''
        ...


class _IIntegrationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Integration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IIntegrationRef"

    @builtins.property
    @jsii.member(jsii_name="integrationRef")
    def integration_ref(self) -> "IntegrationReference":
        '''A reference to a Integration resource.'''
        return typing.cast("IntegrationReference", jsii.get(self, "integrationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IIntegrationRef).__jsii_proxy_class__ = lambda : _IIntegrationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IObjectTypeRef")
class IObjectTypeRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ObjectType.'''

    @builtins.property
    @jsii.member(jsii_name="objectTypeRef")
    def object_type_ref(self) -> "ObjectTypeReference":
        '''A reference to a ObjectType resource.'''
        ...


class _IObjectTypeRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ObjectType.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IObjectTypeRef"

    @builtins.property
    @jsii.member(jsii_name="objectTypeRef")
    def object_type_ref(self) -> "ObjectTypeReference":
        '''A reference to a ObjectType resource.'''
        return typing.cast("ObjectTypeReference", jsii.get(self, "objectTypeRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IObjectTypeRef).__jsii_proxy_class__ = lambda : _IObjectTypeRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderFilterRef"
)
class IRecommenderFilterRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RecommenderFilter.'''

    @builtins.property
    @jsii.member(jsii_name="recommenderFilterRef")
    def recommender_filter_ref(self) -> "RecommenderFilterReference":
        '''A reference to a RecommenderFilter resource.'''
        ...


class _IRecommenderFilterRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RecommenderFilter.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderFilterRef"

    @builtins.property
    @jsii.member(jsii_name="recommenderFilterRef")
    def recommender_filter_ref(self) -> "RecommenderFilterReference":
        '''A reference to a RecommenderFilter resource.'''
        return typing.cast("RecommenderFilterReference", jsii.get(self, "recommenderFilterRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRecommenderFilterRef).__jsii_proxy_class__ = lambda : _IRecommenderFilterRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderRef"
)
class IRecommenderRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Recommender.'''

    @builtins.property
    @jsii.member(jsii_name="recommenderRef")
    def recommender_ref(self) -> "RecommenderReference":
        '''A reference to a Recommender resource.'''
        ...


class _IRecommenderRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Recommender.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderRef"

    @builtins.property
    @jsii.member(jsii_name="recommenderRef")
    def recommender_ref(self) -> "RecommenderReference":
        '''A reference to a Recommender resource.'''
        return typing.cast("RecommenderReference", jsii.get(self, "recommenderRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRecommenderRef).__jsii_proxy_class__ = lambda : _IRecommenderRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderSchemaRef"
)
class IRecommenderSchemaRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RecommenderSchema.'''

    @builtins.property
    @jsii.member(jsii_name="recommenderSchemaRef")
    def recommender_schema_ref(self) -> "RecommenderSchemaReference":
        '''A reference to a RecommenderSchema resource.'''
        ...


class _IRecommenderSchemaRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RecommenderSchema.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.IRecommenderSchemaRef"

    @builtins.property
    @jsii.member(jsii_name="recommenderSchemaRef")
    def recommender_schema_ref(self) -> "RecommenderSchemaReference":
        '''A reference to a RecommenderSchema resource.'''
        return typing.cast("RecommenderSchemaReference", jsii.get(self, "recommenderSchemaRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRecommenderSchemaRef).__jsii_proxy_class__ = lambda : _IRecommenderSchemaRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.ISegmentDefinitionRef"
)
class ISegmentDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a SegmentDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="segmentDefinitionRef")
    def segment_definition_ref(self) -> "SegmentDefinitionReference":
        '''A reference to a SegmentDefinition resource.'''
        ...


class _ISegmentDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a SegmentDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_customerprofiles.ISegmentDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="segmentDefinitionRef")
    def segment_definition_ref(self) -> "SegmentDefinitionReference":
        '''A reference to a SegmentDefinition resource.'''
        return typing.cast("SegmentDefinitionReference", jsii.get(self, "segmentDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISegmentDefinitionRef).__jsii_proxy_class__ = lambda : _ISegmentDefinitionRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.IntegrationReference",
    jsii_struct_bases=[],
    name_mapping={"domain_name": "domainName", "uri": "uri"},
)
class IntegrationReference:
    def __init__(self, *, domain_name: builtins.str, uri: builtins.str) -> None:
        '''A reference to a Integration resource.

        :param domain_name: The DomainName of the Integration resource.
        :param uri: The Uri of the Integration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            integration_reference = interfaces_customerprofiles.IntegrationReference(
                domain_name="domainName",
                uri="uri"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__94eec83ed0b43d1237d9672aa6820fc456e2f4bf8d1743901aaa16e7d122586d)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument uri", value=uri, expected_type=type_hints["uri"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "uri": uri,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the Integration resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def uri(self) -> builtins.str:
        '''The Uri of the Integration resource.'''
        result = self._values.get("uri")
        assert result is not None, "Required property 'uri' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "IntegrationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.ObjectTypeReference",
    jsii_struct_bases=[],
    name_mapping={"domain_name": "domainName", "object_type_name": "objectTypeName"},
)
class ObjectTypeReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        object_type_name: builtins.str,
    ) -> None:
        '''A reference to a ObjectType resource.

        :param domain_name: The DomainName of the ObjectType resource.
        :param object_type_name: The ObjectTypeName of the ObjectType resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            object_type_reference = interfaces_customerprofiles.ObjectTypeReference(
                domain_name="domainName",
                object_type_name="objectTypeName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__dcdfa1e22cd22dc7400da7632968be09334b8baeadcbbfcdcedf890b2e396cf1)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument object_type_name", value=object_type_name, expected_type=type_hints["object_type_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "object_type_name": object_type_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the ObjectType resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def object_type_name(self) -> builtins.str:
        '''The ObjectTypeName of the ObjectType resource.'''
        result = self._values.get("object_type_name")
        assert result is not None, "Required property 'object_type_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ObjectTypeReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.RecommenderFilterReference",
    jsii_struct_bases=[],
    name_mapping={"recommender_filter_arn": "recommenderFilterArn"},
)
class RecommenderFilterReference:
    def __init__(self, *, recommender_filter_arn: builtins.str) -> None:
        '''A reference to a RecommenderFilter resource.

        :param recommender_filter_arn: The RecommenderFilterArn of the RecommenderFilter resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            recommender_filter_reference = interfaces_customerprofiles.RecommenderFilterReference(
                recommender_filter_arn="recommenderFilterArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7d1422e0b636d2f0044ebd825d9ea1b767be94d0be9fdad33c1d8ee13bb84270)
            check_type(argname="argument recommender_filter_arn", value=recommender_filter_arn, expected_type=type_hints["recommender_filter_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "recommender_filter_arn": recommender_filter_arn,
        }

    @builtins.property
    def recommender_filter_arn(self) -> builtins.str:
        '''The RecommenderFilterArn of the RecommenderFilter resource.'''
        result = self._values.get("recommender_filter_arn")
        assert result is not None, "Required property 'recommender_filter_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RecommenderFilterReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.RecommenderReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_name": "domainName",
        "recommender_arn": "recommenderArn",
        "recommender_name": "recommenderName",
    },
)
class RecommenderReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        recommender_arn: builtins.str,
        recommender_name: builtins.str,
    ) -> None:
        '''A reference to a Recommender resource.

        :param domain_name: The DomainName of the Recommender resource.
        :param recommender_arn: The ARN of the Recommender resource.
        :param recommender_name: The RecommenderName of the Recommender resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            recommender_reference = interfaces_customerprofiles.RecommenderReference(
                domain_name="domainName",
                recommender_arn="recommenderArn",
                recommender_name="recommenderName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__880f1b8ece67b6b9b370ab6527bad59ca1de36c60efe95075558badcc1b3c919)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument recommender_arn", value=recommender_arn, expected_type=type_hints["recommender_arn"])
            check_type(argname="argument recommender_name", value=recommender_name, expected_type=type_hints["recommender_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "recommender_arn": recommender_arn,
            "recommender_name": recommender_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the Recommender resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def recommender_arn(self) -> builtins.str:
        '''The ARN of the Recommender resource.'''
        result = self._values.get("recommender_arn")
        assert result is not None, "Required property 'recommender_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def recommender_name(self) -> builtins.str:
        '''The RecommenderName of the Recommender resource.'''
        result = self._values.get("recommender_name")
        assert result is not None, "Required property 'recommender_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RecommenderReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.RecommenderSchemaReference",
    jsii_struct_bases=[],
    name_mapping={"recommender_schema_arn": "recommenderSchemaArn"},
)
class RecommenderSchemaReference:
    def __init__(self, *, recommender_schema_arn: builtins.str) -> None:
        '''A reference to a RecommenderSchema resource.

        :param recommender_schema_arn: The Arn of the RecommenderSchema resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            recommender_schema_reference = interfaces_customerprofiles.RecommenderSchemaReference(
                recommender_schema_arn="recommenderSchemaArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ca3aa567d7b7dee2509b918c3cd81af9429f9545048e1ee853d4268eaa47c631)
            check_type(argname="argument recommender_schema_arn", value=recommender_schema_arn, expected_type=type_hints["recommender_schema_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "recommender_schema_arn": recommender_schema_arn,
        }

    @builtins.property
    def recommender_schema_arn(self) -> builtins.str:
        '''The Arn of the RecommenderSchema resource.'''
        result = self._values.get("recommender_schema_arn")
        assert result is not None, "Required property 'recommender_schema_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RecommenderSchemaReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_customerprofiles.SegmentDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_name": "domainName",
        "segment_definition_arn": "segmentDefinitionArn",
        "segment_definition_name": "segmentDefinitionName",
    },
)
class SegmentDefinitionReference:
    def __init__(
        self,
        *,
        domain_name: builtins.str,
        segment_definition_arn: builtins.str,
        segment_definition_name: builtins.str,
    ) -> None:
        '''A reference to a SegmentDefinition resource.

        :param domain_name: The DomainName of the SegmentDefinition resource.
        :param segment_definition_arn: The ARN of the SegmentDefinition resource.
        :param segment_definition_name: The SegmentDefinitionName of the SegmentDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_customerprofiles as interfaces_customerprofiles
            
            segment_definition_reference = interfaces_customerprofiles.SegmentDefinitionReference(
                domain_name="domainName",
                segment_definition_arn="segmentDefinitionArn",
                segment_definition_name="segmentDefinitionName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5e30c09a37c8a79e5b1574fa33f089f6b93ba58323998bc89f415eb9d8f457d6)
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument segment_definition_arn", value=segment_definition_arn, expected_type=type_hints["segment_definition_arn"])
            check_type(argname="argument segment_definition_name", value=segment_definition_name, expected_type=type_hints["segment_definition_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_name": domain_name,
            "segment_definition_arn": segment_definition_arn,
            "segment_definition_name": segment_definition_name,
        }

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The DomainName of the SegmentDefinition resource.'''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def segment_definition_arn(self) -> builtins.str:
        '''The ARN of the SegmentDefinition resource.'''
        result = self._values.get("segment_definition_arn")
        assert result is not None, "Required property 'segment_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def segment_definition_name(self) -> builtins.str:
        '''The SegmentDefinitionName of the SegmentDefinition resource.'''
        result = self._values.get("segment_definition_name")
        assert result is not None, "Required property 'segment_definition_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SegmentDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CalculatedAttributeDefinitionReference",
    "DomainObjectTypeReference",
    "DomainReference",
    "EventStreamReference",
    "EventTriggerReference",
    "ICalculatedAttributeDefinitionRef",
    "IDomainObjectTypeRef",
    "IDomainRef",
    "IEventStreamRef",
    "IEventTriggerRef",
    "IIntegrationRef",
    "IObjectTypeRef",
    "IRecommenderFilterRef",
    "IRecommenderRef",
    "IRecommenderSchemaRef",
    "ISegmentDefinitionRef",
    "IntegrationReference",
    "ObjectTypeReference",
    "RecommenderFilterReference",
    "RecommenderReference",
    "RecommenderSchemaReference",
    "SegmentDefinitionReference",
]

publication.publish()

def _typecheckingstub__69c9f928479930b4b44080f25dd85b476623eec3824c328993708294648462b1(
    *,
    calculated_attribute_name: builtins.str,
    domain_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2f3e71ba7f93ac45d9f086fdb183490a2cf37929f784dbd03e381f61157bfac8(
    *,
    domain_name: builtins.str,
    object_type_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__085431f7ef067509a28b7dcfd8d0009bde06b147b2e50777fc5636a355898a85(
    *,
    domain_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f85d0947924869d1226fd3a731b5037d6538589e1a7a8c514366dc5156e00a23(
    *,
    domain_name: builtins.str,
    event_stream_arn: builtins.str,
    event_stream_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__84611b6f2bbd585ebcc9429b7fcf0cc74a8710c38b133dc685a584140c6db520(
    *,
    domain_name: builtins.str,
    event_trigger_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__94eec83ed0b43d1237d9672aa6820fc456e2f4bf8d1743901aaa16e7d122586d(
    *,
    domain_name: builtins.str,
    uri: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dcdfa1e22cd22dc7400da7632968be09334b8baeadcbbfcdcedf890b2e396cf1(
    *,
    domain_name: builtins.str,
    object_type_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d1422e0b636d2f0044ebd825d9ea1b767be94d0be9fdad33c1d8ee13bb84270(
    *,
    recommender_filter_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__880f1b8ece67b6b9b370ab6527bad59ca1de36c60efe95075558badcc1b3c919(
    *,
    domain_name: builtins.str,
    recommender_arn: builtins.str,
    recommender_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ca3aa567d7b7dee2509b918c3cd81af9429f9545048e1ee853d4268eaa47c631(
    *,
    recommender_schema_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5e30c09a37c8a79e5b1574fa33f089f6b93ba58323998bc89f415eb9d8f457d6(
    *,
    domain_name: builtins.str,
    segment_definition_arn: builtins.str,
    segment_definition_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [ICalculatedAttributeDefinitionRef, IDomainObjectTypeRef, IDomainRef, IEventStreamRef, IEventTriggerRef, IIntegrationRef, IObjectTypeRef, IRecommenderFilterRef, IRecommenderRef, IRecommenderSchemaRef, ISegmentDefinitionRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
