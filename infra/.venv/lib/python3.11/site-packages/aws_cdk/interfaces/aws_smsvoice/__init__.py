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
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.ConfigurationSetReference",
    jsii_struct_bases=[],
    name_mapping={
        "configuration_set_arn": "configurationSetArn",
        "configuration_set_name": "configurationSetName",
    },
)
class ConfigurationSetReference:
    def __init__(
        self,
        *,
        configuration_set_arn: builtins.str,
        configuration_set_name: builtins.str,
    ) -> None:
        '''A reference to a ConfigurationSet resource.

        :param configuration_set_arn: The ARN of the ConfigurationSet resource.
        :param configuration_set_name: The ConfigurationSetName of the ConfigurationSet resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            configuration_set_reference = interfaces_smsvoice.ConfigurationSetReference(
                configuration_set_arn="configurationSetArn",
                configuration_set_name="configurationSetName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bfb39e554f6e12d2e0f782656ac6a33ba83d6aeeaeb2487ee28801dbe15f558d)
            check_type(argname="argument configuration_set_arn", value=configuration_set_arn, expected_type=type_hints["configuration_set_arn"])
            check_type(argname="argument configuration_set_name", value=configuration_set_name, expected_type=type_hints["configuration_set_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "configuration_set_arn": configuration_set_arn,
            "configuration_set_name": configuration_set_name,
        }

    @builtins.property
    def configuration_set_arn(self) -> builtins.str:
        '''The ARN of the ConfigurationSet resource.'''
        result = self._values.get("configuration_set_arn")
        assert result is not None, "Required property 'configuration_set_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def configuration_set_name(self) -> builtins.str:
        '''The ConfigurationSetName of the ConfigurationSet resource.'''
        result = self._values.get("configuration_set_name")
        assert result is not None, "Required property 'configuration_set_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigurationSetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IConfigurationSetRef")
class IConfigurationSetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigurationSet.'''

    @builtins.property
    @jsii.member(jsii_name="configurationSetRef")
    def configuration_set_ref(self) -> "ConfigurationSetReference":
        '''A reference to a ConfigurationSet resource.'''
        ...


class _IConfigurationSetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigurationSet.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IConfigurationSetRef"

    @builtins.property
    @jsii.member(jsii_name="configurationSetRef")
    def configuration_set_ref(self) -> "ConfigurationSetReference":
        '''A reference to a ConfigurationSet resource.'''
        return typing.cast("ConfigurationSetReference", jsii.get(self, "configurationSetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigurationSetRef).__jsii_proxy_class__ = lambda : _IConfigurationSetRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.INotifyConfigurationRef"
)
class INotifyConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a NotifyConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="notifyConfigurationRef")
    def notify_configuration_ref(self) -> "NotifyConfigurationReference":
        '''A reference to a NotifyConfiguration resource.'''
        ...


class _INotifyConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a NotifyConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.INotifyConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="notifyConfigurationRef")
    def notify_configuration_ref(self) -> "NotifyConfigurationReference":
        '''A reference to a NotifyConfiguration resource.'''
        return typing.cast("NotifyConfigurationReference", jsii.get(self, "notifyConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INotifyConfigurationRef).__jsii_proxy_class__ = lambda : _INotifyConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IOptOutListRef")
class IOptOutListRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a OptOutList.'''

    @builtins.property
    @jsii.member(jsii_name="optOutListRef")
    def opt_out_list_ref(self) -> "OptOutListReference":
        '''A reference to a OptOutList resource.'''
        ...


class _IOptOutListRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a OptOutList.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IOptOutListRef"

    @builtins.property
    @jsii.member(jsii_name="optOutListRef")
    def opt_out_list_ref(self) -> "OptOutListReference":
        '''A reference to a OptOutList resource.'''
        return typing.cast("OptOutListReference", jsii.get(self, "optOutListRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IOptOutListRef).__jsii_proxy_class__ = lambda : _IOptOutListRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IPhoneNumberRef")
class IPhoneNumberRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PhoneNumber.'''

    @builtins.property
    @jsii.member(jsii_name="phoneNumberRef")
    def phone_number_ref(self) -> "PhoneNumberReference":
        '''A reference to a PhoneNumber resource.'''
        ...


class _IPhoneNumberRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PhoneNumber.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IPhoneNumberRef"

    @builtins.property
    @jsii.member(jsii_name="phoneNumberRef")
    def phone_number_ref(self) -> "PhoneNumberReference":
        '''A reference to a PhoneNumber resource.'''
        return typing.cast("PhoneNumberReference", jsii.get(self, "phoneNumberRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPhoneNumberRef).__jsii_proxy_class__ = lambda : _IPhoneNumberRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IPoolRef")
class IPoolRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Pool.'''

    @builtins.property
    @jsii.member(jsii_name="poolRef")
    def pool_ref(self) -> "PoolReference":
        '''A reference to a Pool resource.'''
        ...


class _IPoolRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Pool.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IPoolRef"

    @builtins.property
    @jsii.member(jsii_name="poolRef")
    def pool_ref(self) -> "PoolReference":
        '''A reference to a Pool resource.'''
        return typing.cast("PoolReference", jsii.get(self, "poolRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPoolRef).__jsii_proxy_class__ = lambda : _IPoolRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IProtectConfigurationRef"
)
class IProtectConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProtectConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="protectConfigurationRef")
    def protect_configuration_ref(self) -> "ProtectConfigurationReference":
        '''A reference to a ProtectConfiguration resource.'''
        ...


class _IProtectConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProtectConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IProtectConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="protectConfigurationRef")
    def protect_configuration_ref(self) -> "ProtectConfigurationReference":
        '''A reference to a ProtectConfiguration resource.'''
        return typing.cast("ProtectConfigurationReference", jsii.get(self, "protectConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProtectConfigurationRef).__jsii_proxy_class__ = lambda : _IProtectConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IRcsAgentRef")
class IRcsAgentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RcsAgent.'''

    @builtins.property
    @jsii.member(jsii_name="rcsAgentRef")
    def rcs_agent_ref(self) -> "RcsAgentReference":
        '''A reference to a RcsAgent resource.'''
        ...


class _IRcsAgentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RcsAgent.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IRcsAgentRef"

    @builtins.property
    @jsii.member(jsii_name="rcsAgentRef")
    def rcs_agent_ref(self) -> "RcsAgentReference":
        '''A reference to a RcsAgent resource.'''
        return typing.cast("RcsAgentReference", jsii.get(self, "rcsAgentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRcsAgentRef).__jsii_proxy_class__ = lambda : _IRcsAgentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IRegistrationAttachmentRef"
)
class IRegistrationAttachmentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RegistrationAttachment.'''

    @builtins.property
    @jsii.member(jsii_name="registrationAttachmentRef")
    def registration_attachment_ref(self) -> "RegistrationAttachmentReference":
        '''A reference to a RegistrationAttachment resource.'''
        ...


class _IRegistrationAttachmentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RegistrationAttachment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IRegistrationAttachmentRef"

    @builtins.property
    @jsii.member(jsii_name="registrationAttachmentRef")
    def registration_attachment_ref(self) -> "RegistrationAttachmentReference":
        '''A reference to a RegistrationAttachment resource.'''
        return typing.cast("RegistrationAttachmentReference", jsii.get(self, "registrationAttachmentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRegistrationAttachmentRef).__jsii_proxy_class__ = lambda : _IRegistrationAttachmentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IRegistrationRef")
class IRegistrationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Registration.'''

    @builtins.property
    @jsii.member(jsii_name="registrationRef")
    def registration_ref(self) -> "RegistrationReference":
        '''A reference to a Registration resource.'''
        ...


class _IRegistrationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Registration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IRegistrationRef"

    @builtins.property
    @jsii.member(jsii_name="registrationRef")
    def registration_ref(self) -> "RegistrationReference":
        '''A reference to a Registration resource.'''
        return typing.cast("RegistrationReference", jsii.get(self, "registrationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRegistrationRef).__jsii_proxy_class__ = lambda : _IRegistrationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IResourcePolicyRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IResourcePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        return typing.cast("ResourcePolicyReference", jsii.get(self, "resourcePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourcePolicyRef).__jsii_proxy_class__ = lambda : _IResourcePolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.ISenderIdRef")
class ISenderIdRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a SenderId.'''

    @builtins.property
    @jsii.member(jsii_name="senderIdRef")
    def sender_id_ref(self) -> "SenderIdReference":
        '''A reference to a SenderId resource.'''
        ...


class _ISenderIdRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a SenderId.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.ISenderIdRef"

    @builtins.property
    @jsii.member(jsii_name="senderIdRef")
    def sender_id_ref(self) -> "SenderIdReference":
        '''A reference to a SenderId resource.'''
        return typing.cast("SenderIdReference", jsii.get(self, "senderIdRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISenderIdRef).__jsii_proxy_class__ = lambda : _ISenderIdRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.IVerifiedDestinationNumberRef"
)
class IVerifiedDestinationNumberRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a VerifiedDestinationNumber.'''

    @builtins.property
    @jsii.member(jsii_name="verifiedDestinationNumberRef")
    def verified_destination_number_ref(self) -> "VerifiedDestinationNumberReference":
        '''A reference to a VerifiedDestinationNumber resource.'''
        ...


class _IVerifiedDestinationNumberRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a VerifiedDestinationNumber.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_smsvoice.IVerifiedDestinationNumberRef"

    @builtins.property
    @jsii.member(jsii_name="verifiedDestinationNumberRef")
    def verified_destination_number_ref(self) -> "VerifiedDestinationNumberReference":
        '''A reference to a VerifiedDestinationNumber resource.'''
        return typing.cast("VerifiedDestinationNumberReference", jsii.get(self, "verifiedDestinationNumberRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IVerifiedDestinationNumberRef).__jsii_proxy_class__ = lambda : _IVerifiedDestinationNumberRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.NotifyConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"notify_configuration_arn": "notifyConfigurationArn"},
)
class NotifyConfigurationReference:
    def __init__(self, *, notify_configuration_arn: builtins.str) -> None:
        '''A reference to a NotifyConfiguration resource.

        :param notify_configuration_arn: The NotifyConfigurationArn of the NotifyConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            notify_configuration_reference = interfaces_smsvoice.NotifyConfigurationReference(
                notify_configuration_arn="notifyConfigurationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ccb6aa4d2ac8171ff0ab9ef9e6e48ef2fc96583d7abad65c481f046cf04a3113)
            check_type(argname="argument notify_configuration_arn", value=notify_configuration_arn, expected_type=type_hints["notify_configuration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "notify_configuration_arn": notify_configuration_arn,
        }

    @builtins.property
    def notify_configuration_arn(self) -> builtins.str:
        '''The NotifyConfigurationArn of the NotifyConfiguration resource.'''
        result = self._values.get("notify_configuration_arn")
        assert result is not None, "Required property 'notify_configuration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NotifyConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.OptOutListReference",
    jsii_struct_bases=[],
    name_mapping={
        "opt_out_list_arn": "optOutListArn",
        "opt_out_list_name": "optOutListName",
    },
)
class OptOutListReference:
    def __init__(
        self,
        *,
        opt_out_list_arn: builtins.str,
        opt_out_list_name: builtins.str,
    ) -> None:
        '''A reference to a OptOutList resource.

        :param opt_out_list_arn: The ARN of the OptOutList resource.
        :param opt_out_list_name: The OptOutListName of the OptOutList resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            opt_out_list_reference = interfaces_smsvoice.OptOutListReference(
                opt_out_list_arn="optOutListArn",
                opt_out_list_name="optOutListName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__43cbbd6644494d6e6917995b076d6eff7e0a8fae16fd1c29e2cb4a0769850cf9)
            check_type(argname="argument opt_out_list_arn", value=opt_out_list_arn, expected_type=type_hints["opt_out_list_arn"])
            check_type(argname="argument opt_out_list_name", value=opt_out_list_name, expected_type=type_hints["opt_out_list_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "opt_out_list_arn": opt_out_list_arn,
            "opt_out_list_name": opt_out_list_name,
        }

    @builtins.property
    def opt_out_list_arn(self) -> builtins.str:
        '''The ARN of the OptOutList resource.'''
        result = self._values.get("opt_out_list_arn")
        assert result is not None, "Required property 'opt_out_list_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def opt_out_list_name(self) -> builtins.str:
        '''The OptOutListName of the OptOutList resource.'''
        result = self._values.get("opt_out_list_name")
        assert result is not None, "Required property 'opt_out_list_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "OptOutListReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.PhoneNumberReference",
    jsii_struct_bases=[],
    name_mapping={
        "phone_number_arn": "phoneNumberArn",
        "phone_number_id": "phoneNumberId",
    },
)
class PhoneNumberReference:
    def __init__(
        self,
        *,
        phone_number_arn: builtins.str,
        phone_number_id: builtins.str,
    ) -> None:
        '''A reference to a PhoneNumber resource.

        :param phone_number_arn: The ARN of the PhoneNumber resource.
        :param phone_number_id: The PhoneNumberId of the PhoneNumber resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            phone_number_reference = interfaces_smsvoice.PhoneNumberReference(
                phone_number_arn="phoneNumberArn",
                phone_number_id="phoneNumberId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__453bd7ec7d509a3524a273a39756f965d62e5f124510d71db14e4c0eca91888b)
            check_type(argname="argument phone_number_arn", value=phone_number_arn, expected_type=type_hints["phone_number_arn"])
            check_type(argname="argument phone_number_id", value=phone_number_id, expected_type=type_hints["phone_number_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "phone_number_arn": phone_number_arn,
            "phone_number_id": phone_number_id,
        }

    @builtins.property
    def phone_number_arn(self) -> builtins.str:
        '''The ARN of the PhoneNumber resource.'''
        result = self._values.get("phone_number_arn")
        assert result is not None, "Required property 'phone_number_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def phone_number_id(self) -> builtins.str:
        '''The PhoneNumberId of the PhoneNumber resource.'''
        result = self._values.get("phone_number_id")
        assert result is not None, "Required property 'phone_number_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PhoneNumberReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.PoolReference",
    jsii_struct_bases=[],
    name_mapping={"pool_arn": "poolArn", "pool_id": "poolId"},
)
class PoolReference:
    def __init__(self, *, pool_arn: builtins.str, pool_id: builtins.str) -> None:
        '''A reference to a Pool resource.

        :param pool_arn: The ARN of the Pool resource.
        :param pool_id: The PoolId of the Pool resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            pool_reference = interfaces_smsvoice.PoolReference(
                pool_arn="poolArn",
                pool_id="poolId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3a18e0245425fe1d0408a83f73186ebf7f8da155158cc1a6fa8ad9d52335023e)
            check_type(argname="argument pool_arn", value=pool_arn, expected_type=type_hints["pool_arn"])
            check_type(argname="argument pool_id", value=pool_id, expected_type=type_hints["pool_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "pool_arn": pool_arn,
            "pool_id": pool_id,
        }

    @builtins.property
    def pool_arn(self) -> builtins.str:
        '''The ARN of the Pool resource.'''
        result = self._values.get("pool_arn")
        assert result is not None, "Required property 'pool_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def pool_id(self) -> builtins.str:
        '''The PoolId of the Pool resource.'''
        result = self._values.get("pool_id")
        assert result is not None, "Required property 'pool_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PoolReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.ProtectConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={
        "protect_configuration_arn": "protectConfigurationArn",
        "protect_configuration_id": "protectConfigurationId",
    },
)
class ProtectConfigurationReference:
    def __init__(
        self,
        *,
        protect_configuration_arn: builtins.str,
        protect_configuration_id: builtins.str,
    ) -> None:
        '''A reference to a ProtectConfiguration resource.

        :param protect_configuration_arn: The ARN of the ProtectConfiguration resource.
        :param protect_configuration_id: The ProtectConfigurationId of the ProtectConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            protect_configuration_reference = interfaces_smsvoice.ProtectConfigurationReference(
                protect_configuration_arn="protectConfigurationArn",
                protect_configuration_id="protectConfigurationId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d7a573c31ffa2a3dbcab67f8fc27bcefd307f49af5d533c3d96ed3f9e17288f5)
            check_type(argname="argument protect_configuration_arn", value=protect_configuration_arn, expected_type=type_hints["protect_configuration_arn"])
            check_type(argname="argument protect_configuration_id", value=protect_configuration_id, expected_type=type_hints["protect_configuration_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "protect_configuration_arn": protect_configuration_arn,
            "protect_configuration_id": protect_configuration_id,
        }

    @builtins.property
    def protect_configuration_arn(self) -> builtins.str:
        '''The ARN of the ProtectConfiguration resource.'''
        result = self._values.get("protect_configuration_arn")
        assert result is not None, "Required property 'protect_configuration_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def protect_configuration_id(self) -> builtins.str:
        '''The ProtectConfigurationId of the ProtectConfiguration resource.'''
        result = self._values.get("protect_configuration_id")
        assert result is not None, "Required property 'protect_configuration_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProtectConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.RcsAgentReference",
    jsii_struct_bases=[],
    name_mapping={"rcs_agent_arn": "rcsAgentArn"},
)
class RcsAgentReference:
    def __init__(self, *, rcs_agent_arn: builtins.str) -> None:
        '''A reference to a RcsAgent resource.

        :param rcs_agent_arn: The RcsAgentArn of the RcsAgent resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            rcs_agent_reference = interfaces_smsvoice.RcsAgentReference(
                rcs_agent_arn="rcsAgentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4b88a3adebb811047157227cb02f1a7fc4072cae9c55a334376243199139e772)
            check_type(argname="argument rcs_agent_arn", value=rcs_agent_arn, expected_type=type_hints["rcs_agent_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "rcs_agent_arn": rcs_agent_arn,
        }

    @builtins.property
    def rcs_agent_arn(self) -> builtins.str:
        '''The RcsAgentArn of the RcsAgent resource.'''
        result = self._values.get("rcs_agent_arn")
        assert result is not None, "Required property 'rcs_agent_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RcsAgentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.RegistrationAttachmentReference",
    jsii_struct_bases=[],
    name_mapping={"registration_attachment_arn": "registrationAttachmentArn"},
)
class RegistrationAttachmentReference:
    def __init__(self, *, registration_attachment_arn: builtins.str) -> None:
        '''A reference to a RegistrationAttachment resource.

        :param registration_attachment_arn: The RegistrationAttachmentArn of the RegistrationAttachment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            registration_attachment_reference = interfaces_smsvoice.RegistrationAttachmentReference(
                registration_attachment_arn="registrationAttachmentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c5c8a4c5317b8ec50063adb5014114123125bfcbe569ecfcecec2e6e53f602f4)
            check_type(argname="argument registration_attachment_arn", value=registration_attachment_arn, expected_type=type_hints["registration_attachment_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registration_attachment_arn": registration_attachment_arn,
        }

    @builtins.property
    def registration_attachment_arn(self) -> builtins.str:
        '''The RegistrationAttachmentArn of the RegistrationAttachment resource.'''
        result = self._values.get("registration_attachment_arn")
        assert result is not None, "Required property 'registration_attachment_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RegistrationAttachmentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.RegistrationReference",
    jsii_struct_bases=[],
    name_mapping={"registration_arn": "registrationArn"},
)
class RegistrationReference:
    def __init__(self, *, registration_arn: builtins.str) -> None:
        '''A reference to a Registration resource.

        :param registration_arn: The RegistrationArn of the Registration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            registration_reference = interfaces_smsvoice.RegistrationReference(
                registration_arn="registrationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__84b4597d7f74520c0d8bacd6314c62e1208992066bbb5e3631c3c302c0f9eb8c)
            check_type(argname="argument registration_arn", value=registration_arn, expected_type=type_hints["registration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registration_arn": registration_arn,
        }

    @builtins.property
    def registration_arn(self) -> builtins.str:
        '''The RegistrationArn of the Registration resource.'''
        result = self._values.get("registration_arn")
        assert result is not None, "Required property 'registration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RegistrationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.ResourcePolicyReference",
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
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            resource_policy_reference = interfaces_smsvoice.ResourcePolicyReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b4e3f8cc42e17b187443815800b2d641d17f0860df1f5ec19e3aeb16b4072509)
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
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.SenderIdReference",
    jsii_struct_bases=[],
    name_mapping={
        "iso_country_code": "isoCountryCode",
        "sender_id": "senderId",
        "sender_id_arn": "senderIdArn",
    },
)
class SenderIdReference:
    def __init__(
        self,
        *,
        iso_country_code: builtins.str,
        sender_id: builtins.str,
        sender_id_arn: builtins.str,
    ) -> None:
        '''A reference to a SenderId resource.

        :param iso_country_code: The IsoCountryCode of the SenderId resource.
        :param sender_id: The SenderId of the SenderId resource.
        :param sender_id_arn: The ARN of the SenderId resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            sender_id_reference = interfaces_smsvoice.SenderIdReference(
                iso_country_code="isoCountryCode",
                sender_id="senderId",
                sender_id_arn="senderIdArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0ba8d95c82cd8ae22b8aa29f3c0b6b9b02e4d8ffd2e2cf690bd27ab2e3d024f4)
            check_type(argname="argument iso_country_code", value=iso_country_code, expected_type=type_hints["iso_country_code"])
            check_type(argname="argument sender_id", value=sender_id, expected_type=type_hints["sender_id"])
            check_type(argname="argument sender_id_arn", value=sender_id_arn, expected_type=type_hints["sender_id_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "iso_country_code": iso_country_code,
            "sender_id": sender_id,
            "sender_id_arn": sender_id_arn,
        }

    @builtins.property
    def iso_country_code(self) -> builtins.str:
        '''The IsoCountryCode of the SenderId resource.'''
        result = self._values.get("iso_country_code")
        assert result is not None, "Required property 'iso_country_code' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def sender_id(self) -> builtins.str:
        '''The SenderId of the SenderId resource.'''
        result = self._values.get("sender_id")
        assert result is not None, "Required property 'sender_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def sender_id_arn(self) -> builtins.str:
        '''The ARN of the SenderId resource.'''
        result = self._values.get("sender_id_arn")
        assert result is not None, "Required property 'sender_id_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SenderIdReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_smsvoice.VerifiedDestinationNumberReference",
    jsii_struct_bases=[],
    name_mapping={"verified_destination_number_arn": "verifiedDestinationNumberArn"},
)
class VerifiedDestinationNumberReference:
    def __init__(self, *, verified_destination_number_arn: builtins.str) -> None:
        '''A reference to a VerifiedDestinationNumber resource.

        :param verified_destination_number_arn: The VerifiedDestinationNumberArn of the VerifiedDestinationNumber resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_smsvoice as interfaces_smsvoice
            
            verified_destination_number_reference = interfaces_smsvoice.VerifiedDestinationNumberReference(
                verified_destination_number_arn="verifiedDestinationNumberArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e61aa8d8c74e179af124003f4de54b0f3cc9332f35bded7c3a45a1bda6df0f0a)
            check_type(argname="argument verified_destination_number_arn", value=verified_destination_number_arn, expected_type=type_hints["verified_destination_number_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "verified_destination_number_arn": verified_destination_number_arn,
        }

    @builtins.property
    def verified_destination_number_arn(self) -> builtins.str:
        '''The VerifiedDestinationNumberArn of the VerifiedDestinationNumber resource.'''
        result = self._values.get("verified_destination_number_arn")
        assert result is not None, "Required property 'verified_destination_number_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "VerifiedDestinationNumberReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "ConfigurationSetReference",
    "IConfigurationSetRef",
    "INotifyConfigurationRef",
    "IOptOutListRef",
    "IPhoneNumberRef",
    "IPoolRef",
    "IProtectConfigurationRef",
    "IRcsAgentRef",
    "IRegistrationAttachmentRef",
    "IRegistrationRef",
    "IResourcePolicyRef",
    "ISenderIdRef",
    "IVerifiedDestinationNumberRef",
    "NotifyConfigurationReference",
    "OptOutListReference",
    "PhoneNumberReference",
    "PoolReference",
    "ProtectConfigurationReference",
    "RcsAgentReference",
    "RegistrationAttachmentReference",
    "RegistrationReference",
    "ResourcePolicyReference",
    "SenderIdReference",
    "VerifiedDestinationNumberReference",
]

publication.publish()

def _typecheckingstub__bfb39e554f6e12d2e0f782656ac6a33ba83d6aeeaeb2487ee28801dbe15f558d(
    *,
    configuration_set_arn: builtins.str,
    configuration_set_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ccb6aa4d2ac8171ff0ab9ef9e6e48ef2fc96583d7abad65c481f046cf04a3113(
    *,
    notify_configuration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__43cbbd6644494d6e6917995b076d6eff7e0a8fae16fd1c29e2cb4a0769850cf9(
    *,
    opt_out_list_arn: builtins.str,
    opt_out_list_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__453bd7ec7d509a3524a273a39756f965d62e5f124510d71db14e4c0eca91888b(
    *,
    phone_number_arn: builtins.str,
    phone_number_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3a18e0245425fe1d0408a83f73186ebf7f8da155158cc1a6fa8ad9d52335023e(
    *,
    pool_arn: builtins.str,
    pool_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d7a573c31ffa2a3dbcab67f8fc27bcefd307f49af5d533c3d96ed3f9e17288f5(
    *,
    protect_configuration_arn: builtins.str,
    protect_configuration_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4b88a3adebb811047157227cb02f1a7fc4072cae9c55a334376243199139e772(
    *,
    rcs_agent_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c5c8a4c5317b8ec50063adb5014114123125bfcbe569ecfcecec2e6e53f602f4(
    *,
    registration_attachment_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__84b4597d7f74520c0d8bacd6314c62e1208992066bbb5e3631c3c302c0f9eb8c(
    *,
    registration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b4e3f8cc42e17b187443815800b2d641d17f0860df1f5ec19e3aeb16b4072509(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0ba8d95c82cd8ae22b8aa29f3c0b6b9b02e4d8ffd2e2cf690bd27ab2e3d024f4(
    *,
    iso_country_code: builtins.str,
    sender_id: builtins.str,
    sender_id_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e61aa8d8c74e179af124003f4de54b0f3cc9332f35bded7c3a45a1bda6df0f0a(
    *,
    verified_destination_number_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IConfigurationSetRef, INotifyConfigurationRef, IOptOutListRef, IPhoneNumberRef, IPoolRef, IProtectConfigurationRef, IRcsAgentRef, IRegistrationAttachmentRef, IRegistrationRef, IResourcePolicyRef, ISenderIdRef, IVerifiedDestinationNumberRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
