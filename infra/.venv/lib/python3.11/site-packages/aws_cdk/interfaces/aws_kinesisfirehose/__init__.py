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
    jsii_type="aws-cdk-lib.interfaces.aws_kinesisfirehose.DeliveryStreamReference",
    jsii_struct_bases=[],
    name_mapping={
        "delivery_stream_arn": "deliveryStreamArn",
        "delivery_stream_name": "deliveryStreamName",
    },
)
class DeliveryStreamReference:
    def __init__(
        self,
        *,
        delivery_stream_arn: builtins.str,
        delivery_stream_name: builtins.str,
    ) -> None:
        '''A reference to a DeliveryStream resource.

        :param delivery_stream_arn: The ARN of the DeliveryStream resource.
        :param delivery_stream_name: The DeliveryStreamName of the DeliveryStream resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_kinesisfirehose as interfaces_kinesisfirehose
            
            delivery_stream_reference = interfaces_kinesisfirehose.DeliveryStreamReference(
                delivery_stream_arn="deliveryStreamArn",
                delivery_stream_name="deliveryStreamName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f067c56f25fa525ea834d9b7e5531147bcecdb28339803d134d281e9f9215ae0)
            check_type(argname="argument delivery_stream_arn", value=delivery_stream_arn, expected_type=type_hints["delivery_stream_arn"])
            check_type(argname="argument delivery_stream_name", value=delivery_stream_name, expected_type=type_hints["delivery_stream_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "delivery_stream_arn": delivery_stream_arn,
            "delivery_stream_name": delivery_stream_name,
        }

    @builtins.property
    def delivery_stream_arn(self) -> builtins.str:
        '''The ARN of the DeliveryStream resource.'''
        result = self._values.get("delivery_stream_arn")
        assert result is not None, "Required property 'delivery_stream_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def delivery_stream_name(self) -> builtins.str:
        '''The DeliveryStreamName of the DeliveryStream resource.'''
        result = self._values.get("delivery_stream_name")
        assert result is not None, "Required property 'delivery_stream_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeliveryStreamReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_kinesisfirehose.IDeliveryStreamRef"
)
class IDeliveryStreamRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DeliveryStream.'''

    @builtins.property
    @jsii.member(jsii_name="deliveryStreamRef")
    def delivery_stream_ref(self) -> "DeliveryStreamReference":
        '''A reference to a DeliveryStream resource.'''
        ...


class _IDeliveryStreamRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DeliveryStream.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_kinesisfirehose.IDeliveryStreamRef"

    @builtins.property
    @jsii.member(jsii_name="deliveryStreamRef")
    def delivery_stream_ref(self) -> "DeliveryStreamReference":
        '''A reference to a DeliveryStream resource.'''
        return typing.cast("DeliveryStreamReference", jsii.get(self, "deliveryStreamRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeliveryStreamRef).__jsii_proxy_class__ = lambda : _IDeliveryStreamRefProxy


__all__ = [
    "DeliveryStreamReference",
    "IDeliveryStreamRef",
]

publication.publish()

def _typecheckingstub__f067c56f25fa525ea834d9b7e5531147bcecdb28339803d134d281e9f9215ae0(
    *,
    delivery_stream_arn: builtins.str,
    delivery_stream_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IDeliveryStreamRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
