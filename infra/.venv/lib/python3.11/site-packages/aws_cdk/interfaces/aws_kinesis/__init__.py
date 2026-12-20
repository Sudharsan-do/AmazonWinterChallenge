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
    jsii_type="aws-cdk-lib.interfaces.aws_kinesis.ChannelReference",
    jsii_struct_bases=[],
    name_mapping={"channel_arn": "channelArn"},
)
class ChannelReference:
    def __init__(self, *, channel_arn: builtins.str) -> None:
        '''A reference to a Channel resource.

        :param channel_arn: The ChannelARN of the Channel resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesis as interfaces_kinesis
            
            channel_reference = interfaces_kinesis.ChannelReference(
                channel_arn="channelArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8214020f685a753f1cc8c7c918d94b664c13ac7c5d79d74c3ac27f3c5389f530)
            check_type(argname="argument channel_arn", value=channel_arn, expected_type=type_hints["channel_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "channel_arn": channel_arn,
        }

    @builtins.property
    def channel_arn(self) -> builtins.str:
        '''The ChannelARN of the Channel resource.'''
        result = self._values.get("channel_arn")
        assert result is not None, "Required property 'channel_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ChannelReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_kinesis.IChannelRef")
class IChannelRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Channel.'''

    @builtins.property
    @jsii.member(jsii_name="channelRef")
    def channel_ref(self) -> "ChannelReference":
        '''A reference to a Channel resource.'''
        ...


class _IChannelRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Channel.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesis.IChannelRef"

    @builtins.property
    @jsii.member(jsii_name="channelRef")
    def channel_ref(self) -> "ChannelReference":
        '''A reference to a Channel resource.'''
        return typing.cast("ChannelReference", jsii.get(self, "channelRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IChannelRef).__jsii_proxy_class__ = lambda : _IChannelRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_kinesis.IQueueRef")
class IQueueRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Queue.'''

    @builtins.property
    @jsii.member(jsii_name="queueRef")
    def queue_ref(self) -> "QueueReference":
        '''A reference to a Queue resource.'''
        ...


class _IQueueRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Queue.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesis.IQueueRef"

    @builtins.property
    @jsii.member(jsii_name="queueRef")
    def queue_ref(self) -> "QueueReference":
        '''A reference to a Queue resource.'''
        return typing.cast("QueueReference", jsii.get(self, "queueRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IQueueRef).__jsii_proxy_class__ = lambda : _IQueueRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_kinesis.IResourcePolicyRef")
class IResourcePolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ResourcePolicy.'''

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        ...


class _IResourcePolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ResourcePolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesis.IResourcePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        return typing.cast("ResourcePolicyReference", jsii.get(self, "resourcePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourcePolicyRef).__jsii_proxy_class__ = lambda : _IResourcePolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_kinesis.IStreamConsumerRef")
class IStreamConsumerRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a StreamConsumer.'''

    @builtins.property
    @jsii.member(jsii_name="streamConsumerRef")
    def stream_consumer_ref(self) -> "StreamConsumerReference":
        '''A reference to a StreamConsumer resource.'''
        ...


class _IStreamConsumerRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a StreamConsumer.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesis.IStreamConsumerRef"

    @builtins.property
    @jsii.member(jsii_name="streamConsumerRef")
    def stream_consumer_ref(self) -> "StreamConsumerReference":
        '''A reference to a StreamConsumer resource.'''
        return typing.cast("StreamConsumerReference", jsii.get(self, "streamConsumerRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStreamConsumerRef).__jsii_proxy_class__ = lambda : _IStreamConsumerRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_kinesis.IStreamRef")
class IStreamRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Stream.'''

    @builtins.property
    @jsii.member(jsii_name="streamRef")
    def stream_ref(self) -> "StreamReference":
        '''A reference to a Stream resource.'''
        ...


class _IStreamRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Stream.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesis.IStreamRef"

    @builtins.property
    @jsii.member(jsii_name="streamRef")
    def stream_ref(self) -> "StreamReference":
        '''A reference to a Stream resource.'''
        return typing.cast("StreamReference", jsii.get(self, "streamRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStreamRef).__jsii_proxy_class__ = lambda : _IStreamRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_kinesis.QueueReference",
    jsii_struct_bases=[],
    name_mapping={"queue_arn": "queueArn"},
)
class QueueReference:
    def __init__(self, *, queue_arn: builtins.str) -> None:
        '''A reference to a Queue resource.

        :param queue_arn: The QueueARN of the Queue resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesis as interfaces_kinesis
            
            queue_reference = interfaces_kinesis.QueueReference(
                queue_arn="queueArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8a3a32cf81bc2af515ef1c25c72a82fa3b9cad060a8d0daed5a64485adde96b8)
            check_type(argname="argument queue_arn", value=queue_arn, expected_type=type_hints["queue_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "queue_arn": queue_arn,
        }

    @builtins.property
    def queue_arn(self) -> builtins.str:
        '''The QueueARN of the Queue resource.'''
        result = self._values.get("queue_arn")
        assert result is not None, "Required property 'queue_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "QueueReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_kinesis.ResourcePolicyReference",
    jsii_struct_bases=[],
    name_mapping={"resource_arn": "resourceArn"},
)
class ResourcePolicyReference:
    def __init__(self, *, resource_arn: builtins.str) -> None:
        '''A reference to a ResourcePolicy resource.

        :param resource_arn: The ResourceArn of the ResourcePolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesis as interfaces_kinesis
            
            resource_policy_reference = interfaces_kinesis.ResourcePolicyReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fc8b8026038243f2a82e78ac417c2745222bcec45406ef7cd33042584c0499dd)
            check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "resource_arn": resource_arn,
        }

    @builtins.property
    def resource_arn(self) -> builtins.str:
        '''The ResourceArn of the ResourcePolicy resource.'''
        result = self._values.get("resource_arn")
        assert result is not None, "Required property 'resource_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ResourcePolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_kinesis.StreamConsumerReference",
    jsii_struct_bases=[],
    name_mapping={"consumer_arn": "consumerArn"},
)
class StreamConsumerReference:
    def __init__(self, *, consumer_arn: builtins.str) -> None:
        '''A reference to a StreamConsumer resource.

        :param consumer_arn: The ConsumerARN of the StreamConsumer resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesis as interfaces_kinesis
            
            stream_consumer_reference = interfaces_kinesis.StreamConsumerReference(
                consumer_arn="consumerArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4ddde013fbaae2b35c3b65e40d19fc082d5fbb082ebd16269678ff8ab218e7b8)
            check_type(argname="argument consumer_arn", value=consumer_arn, expected_type=type_hints["consumer_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "consumer_arn": consumer_arn,
        }

    @builtins.property
    def consumer_arn(self) -> builtins.str:
        '''The ConsumerARN of the StreamConsumer resource.'''
        result = self._values.get("consumer_arn")
        assert result is not None, "Required property 'consumer_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StreamConsumerReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_kinesis.StreamReference",
    jsii_struct_bases=[],
    name_mapping={"stream_arn": "streamArn", "stream_name": "streamName"},
)
class StreamReference:
    def __init__(self, *, stream_arn: builtins.str, stream_name: builtins.str) -> None:
        '''A reference to a Stream resource.

        :param stream_arn: The ARN of the Stream resource.
        :param stream_name: The Name of the Stream resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesis as interfaces_kinesis
            
            stream_reference = interfaces_kinesis.StreamReference(
                stream_arn="streamArn",
                stream_name="streamName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a89c24e0df4bcb2183d6d3bcf92b9d89d9bab43c08e28b678309d4dab937f9b4)
            check_type(argname="argument stream_arn", value=stream_arn, expected_type=type_hints["stream_arn"])
            check_type(argname="argument stream_name", value=stream_name, expected_type=type_hints["stream_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "stream_arn": stream_arn,
            "stream_name": stream_name,
        }

    @builtins.property
    def stream_arn(self) -> builtins.str:
        '''The ARN of the Stream resource.'''
        result = self._values.get("stream_arn")
        assert result is not None, "Required property 'stream_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def stream_name(self) -> builtins.str:
        '''The Name of the Stream resource.'''
        result = self._values.get("stream_name")
        assert result is not None, "Required property 'stream_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StreamReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ChannelReference",
    "IChannelRef",
    "IQueueRef",
    "IResourcePolicyRef",
    "IStreamConsumerRef",
    "IStreamRef",
    "QueueReference",
    "ResourcePolicyReference",
    "StreamConsumerReference",
    "StreamReference",
]

publication.publish()

def _typecheckingstub__8214020f685a753f1cc8c7c918d94b664c13ac7c5d79d74c3ac27f3c5389f530(
    *,
    channel_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8a3a32cf81bc2af515ef1c25c72a82fa3b9cad060a8d0daed5a64485adde96b8(
    *,
    queue_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fc8b8026038243f2a82e78ac417c2745222bcec45406ef7cd33042584c0499dd(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4ddde013fbaae2b35c3b65e40d19fc082d5fbb082ebd16269678ff8ab218e7b8(
    *,
    consumer_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a89c24e0df4bcb2183d6d3bcf92b9d89d9bab43c08e28b678309d4dab937f9b4(
    *,
    stream_arn: builtins.str,
    stream_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IChannelRef, IQueueRef, IResourcePolicyRef, IStreamConsumerRef, IStreamRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
