r'''
# AWS::OpenSearchMemory Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_opensearchmemory as opensearchmemory
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for OpenSearchMemory construct libraries](https://constructs.dev/search?q=opensearchmemory)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::OpenSearchMemory resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_OpenSearchMemory.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::OpenSearchMemory](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_OpenSearchMemory.html).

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
    import aws_cdk.interfaces.aws_opensearchmemory as _aws_opensearchmemory_f9e4db46
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_opensearchmemory_f9e4db46 = _LazyImport("aws_cdk.interfaces.aws_opensearchmemory")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_opensearchmemory_f9e4db46.ISpaceRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnSpace(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_opensearchmemory.CfnSpace",
):
    '''Resource Type definition for AWS::OpenSearchMemory::Space.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html
    :cloudformationResource: AWS::OpenSearchMemory::Space
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_opensearchmemory as opensearchmemory
        
        cfn_space = opensearchmemory.CfnSpace(self, "MyCfnSpace",
            name="name",
        
            # the properties below are optional
            encryption_configuration=opensearchmemory.CfnSpace.EncryptionConfigurationProperty(
                kms_key_arn="kmsKeyArn"
            ),
            event_expiry_days=123,
            extraction_model_id="extractionModelId",
            memory_expiry_days=123,
            memory_strategies=[opensearchmemory.CfnSpace.MemoryStrategyProperty(
                name="name",
                type="type",
        
                # the properties below are optional
                configuration=opensearchmemory.CfnSpace.MemoryStrategyConfigurationProperty(
                    consolidation_enabled=False,
                    extract_every_n_messages=123,
                    extract_every_n_tokens=123,
                    extraction_prompt="extractionPrompt",
                    extraction_seed_recent_n=123,
                    extraction_seed_top_k=123,
                    idle_timeout_seconds=123
                ),
                description="description"
            )],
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
        name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnSpace.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        event_expiry_days: typing.Optional[jsii.Number] = None,
        extraction_model_id: typing.Optional[builtins.str] = None,
        memory_expiry_days: typing.Optional[jsii.Number] = None,
        memory_strategies: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnSpace.MemoryStrategyProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::OpenSearchMemory::Space``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param name: 
        :param encryption_configuration: 
        :param event_expiry_days: 
        :param extraction_model_id: 
        :param memory_expiry_days: 
        :param memory_strategies: 
        :param tags: An array of key-value pairs to apply to this resource.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e41c9471f598df1e79af76690c1df2cb8aa7d54cb2ad6be67cc98bb03497c55e)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnSpaceProps(
            name=name,
            encryption_configuration=encryption_configuration,
            event_expiry_days=event_expiry_days,
            extraction_model_id=extraction_model_id,
            memory_expiry_days=memory_expiry_days,
            memory_strategies=memory_strategies,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForSpace")
    @builtins.classmethod
    def arn_for_space(
        cls,
        resource: "_aws_opensearchmemory_f9e4db46.ISpaceRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bada804df24f8ce2bc1bb2254a36e45bd704c9e7c8bacb0807d6932f31c6eb21)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForSpace", [resource]))

    @jsii.member(jsii_name="isCfnSpace")
    @builtins.classmethod
    def is_cfn_space(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnSpace.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0282cb31cb0901906d0dc1f98d71341e4ce7711a932943b62e815efab8dbe7cc)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnSpace", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9cc998e8b37f5c3e03a870f57ed683f7b99a5cdfbc3083fa42365639bbada99b)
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
            type_hints = cached_type_hints(_typecheckingstub__9f7a3f3220321b735b409ac94ce26d9d52086b9328c6adf7794841c5a80396d4)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrArn")
    def attr_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the resource.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''
        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrSpaceId")
    def attr_space_id(self) -> builtins.str:
        '''
        :cloudformationAttribute: SpaceId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrSpaceId"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''
        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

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
    @jsii.member(jsii_name="spaceRef")
    def space_ref(self) -> "_aws_opensearchmemory_f9e4db46.SpaceReference":
        '''A reference to a Space resource.'''
        return typing.cast("_aws_opensearchmemory_f9e4db46.SpaceReference", jsii.get(self, "spaceRef"))

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> builtins.str:
        return typing.cast(builtins.str, jsii.get(self, "name"))

    @name.setter
    def name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__05219463e62456987eca9d3418ba4b109bd27a41e8a8c9c547ee6da9a73e0deb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="encryptionConfiguration")
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.EncryptionConfigurationProperty"]]:
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.EncryptionConfigurationProperty"]], jsii.get(self, "encryptionConfiguration"))

    @encryption_configuration.setter
    def encryption_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.EncryptionConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cbbf9ed5a0da2a4204c1af92fbc15ef0cddd33e0d0ba5389c5b1130c21be67da)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "encryptionConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="eventExpiryDays")
    def event_expiry_days(self) -> typing.Optional[jsii.Number]:
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "eventExpiryDays"))

    @event_expiry_days.setter
    def event_expiry_days(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__14f0e7a8f41ad8cc16745ec95e86c28b3fef6c1db76b2255845b64606ab7927c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "eventExpiryDays", value)

    @builtins.property
    @jsii.member(jsii_name="extractionModelId")
    def extraction_model_id(self) -> typing.Optional[builtins.str]:
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "extractionModelId"))

    @extraction_model_id.setter
    def extraction_model_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0f479ff0471d442e0bc07a947ca840ab0990575575d94e97701cd70a338b6b21)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "extractionModelId", value)

    @builtins.property
    @jsii.member(jsii_name="memoryExpiryDays")
    def memory_expiry_days(self) -> typing.Optional[jsii.Number]:
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "memoryExpiryDays"))

    @memory_expiry_days.setter
    def memory_expiry_days(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__400d8c9d658cec7a8e9346aea55e85264f162f8229587471d050c7deabf7214b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "memoryExpiryDays", value)

    @builtins.property
    @jsii.member(jsii_name="memoryStrategies")
    def memory_strategies(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyProperty"]]]]:
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyProperty"]]]], jsii.get(self, "memoryStrategies"))

    @memory_strategies.setter
    def memory_strategies(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fb473d1d6760e6d5ad4308cee75c61277afb1a3ed3ecc8f5f80b0b7b77801706)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "memoryStrategies", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bb81fe288d318e70bd7d4ef9e14addd5dc65321201303d833c40d7e22935168f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_opensearchmemory.CfnSpace.EncryptionConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"kms_key_arn": "kmsKeyArn"},
    )
    class EncryptionConfigurationProperty:
        def __init__(
            self,
            *,
            kms_key_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param kms_key_arn: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-encryptionconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_opensearchmemory as opensearchmemory
                
                encryption_configuration_property = opensearchmemory.CfnSpace.EncryptionConfigurationProperty(
                    kms_key_arn="kmsKeyArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__656a21c72a7a1dab498c2a2f256f5cef7d42264e1b17b46ee053a1219f561949)
                check_type(argname="argument kms_key_arn", value=kms_key_arn, expected_type=type_hints["kms_key_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if kms_key_arn is not None:
                self._values["kms_key_arn"] = kms_key_arn

        @builtins.property
        def kms_key_arn(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-encryptionconfiguration.html#cfn-opensearchmemory-space-encryptionconfiguration-kmskeyarn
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
        jsii_type="aws-cdk-lib.aws_opensearchmemory.CfnSpace.MemoryStrategyConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "consolidation_enabled": "consolidationEnabled",
            "extract_every_n_messages": "extractEveryNMessages",
            "extract_every_n_tokens": "extractEveryNTokens",
            "extraction_prompt": "extractionPrompt",
            "extraction_seed_recent_n": "extractionSeedRecentN",
            "extraction_seed_top_k": "extractionSeedTopK",
            "idle_timeout_seconds": "idleTimeoutSeconds",
        },
    )
    class MemoryStrategyConfigurationProperty:
        def __init__(
            self,
            *,
            consolidation_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            extract_every_n_messages: typing.Optional[jsii.Number] = None,
            extract_every_n_tokens: typing.Optional[jsii.Number] = None,
            extraction_prompt: typing.Optional[builtins.str] = None,
            extraction_seed_recent_n: typing.Optional[jsii.Number] = None,
            extraction_seed_top_k: typing.Optional[jsii.Number] = None,
            idle_timeout_seconds: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''
            :param consolidation_enabled: 
            :param extract_every_n_messages: 
            :param extract_every_n_tokens: 
            :param extraction_prompt: 
            :param extraction_seed_recent_n: 
            :param extraction_seed_top_k: 
            :param idle_timeout_seconds: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_opensearchmemory as opensearchmemory
                
                memory_strategy_configuration_property = opensearchmemory.CfnSpace.MemoryStrategyConfigurationProperty(
                    consolidation_enabled=False,
                    extract_every_n_messages=123,
                    extract_every_n_tokens=123,
                    extraction_prompt="extractionPrompt",
                    extraction_seed_recent_n=123,
                    extraction_seed_top_k=123,
                    idle_timeout_seconds=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ab3b54c43daea3aa5dc73127f321ca94ea286805779e3d444205dd2e51b31cf2)
                check_type(argname="argument consolidation_enabled", value=consolidation_enabled, expected_type=type_hints["consolidation_enabled"])
                check_type(argname="argument extract_every_n_messages", value=extract_every_n_messages, expected_type=type_hints["extract_every_n_messages"])
                check_type(argname="argument extract_every_n_tokens", value=extract_every_n_tokens, expected_type=type_hints["extract_every_n_tokens"])
                check_type(argname="argument extraction_prompt", value=extraction_prompt, expected_type=type_hints["extraction_prompt"])
                check_type(argname="argument extraction_seed_recent_n", value=extraction_seed_recent_n, expected_type=type_hints["extraction_seed_recent_n"])
                check_type(argname="argument extraction_seed_top_k", value=extraction_seed_top_k, expected_type=type_hints["extraction_seed_top_k"])
                check_type(argname="argument idle_timeout_seconds", value=idle_timeout_seconds, expected_type=type_hints["idle_timeout_seconds"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if consolidation_enabled is not None:
                self._values["consolidation_enabled"] = consolidation_enabled
            if extract_every_n_messages is not None:
                self._values["extract_every_n_messages"] = extract_every_n_messages
            if extract_every_n_tokens is not None:
                self._values["extract_every_n_tokens"] = extract_every_n_tokens
            if extraction_prompt is not None:
                self._values["extraction_prompt"] = extraction_prompt
            if extraction_seed_recent_n is not None:
                self._values["extraction_seed_recent_n"] = extraction_seed_recent_n
            if extraction_seed_top_k is not None:
                self._values["extraction_seed_top_k"] = extraction_seed_top_k
            if idle_timeout_seconds is not None:
                self._values["idle_timeout_seconds"] = idle_timeout_seconds

        @builtins.property
        def consolidation_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-consolidationenabled
            '''
            result = self._values.get("consolidation_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def extract_every_n_messages(self) -> typing.Optional[jsii.Number]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-extracteverynmessages
            '''
            result = self._values.get("extract_every_n_messages")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def extract_every_n_tokens(self) -> typing.Optional[jsii.Number]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-extracteveryntokens
            '''
            result = self._values.get("extract_every_n_tokens")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def extraction_prompt(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-extractionprompt
            '''
            result = self._values.get("extraction_prompt")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def extraction_seed_recent_n(self) -> typing.Optional[jsii.Number]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-extractionseedrecentn
            '''
            result = self._values.get("extraction_seed_recent_n")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def extraction_seed_top_k(self) -> typing.Optional[jsii.Number]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-extractionseedtopk
            '''
            result = self._values.get("extraction_seed_top_k")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def idle_timeout_seconds(self) -> typing.Optional[jsii.Number]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategyconfiguration.html#cfn-opensearchmemory-space-memorystrategyconfiguration-idletimeoutseconds
            '''
            result = self._values.get("idle_timeout_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MemoryStrategyConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_opensearchmemory.CfnSpace.MemoryStrategyProperty",
        jsii_struct_bases=[],
        name_mapping={
            "name": "name",
            "type": "type",
            "configuration": "configuration",
            "description": "description",
        },
    )
    class MemoryStrategyProperty:
        def __init__(
            self,
            *,
            name: builtins.str,
            type: builtins.str,
            configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnSpace.MemoryStrategyConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            description: typing.Optional[builtins.str] = None,
        ) -> None:
            '''
            :param name: 
            :param type: 
            :param configuration: 
            :param description: 

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategy.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_opensearchmemory as opensearchmemory
                
                memory_strategy_property = opensearchmemory.CfnSpace.MemoryStrategyProperty(
                    name="name",
                    type="type",
                
                    # the properties below are optional
                    configuration=opensearchmemory.CfnSpace.MemoryStrategyConfigurationProperty(
                        consolidation_enabled=False,
                        extract_every_n_messages=123,
                        extract_every_n_tokens=123,
                        extraction_prompt="extractionPrompt",
                        extraction_seed_recent_n=123,
                        extraction_seed_top_k=123,
                        idle_timeout_seconds=123
                    ),
                    description="description"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__13564a964b546c40b48b3c132efe3c6f5c761e5b4daaca8771a6ed1c4a9bff39)
                check_type(argname="argument name", value=name, expected_type=type_hints["name"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument configuration", value=configuration, expected_type=type_hints["configuration"])
                check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "name": name,
                "type": type,
            }
            if configuration is not None:
                self._values["configuration"] = configuration
            if description is not None:
                self._values["description"] = description

        @builtins.property
        def name(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategy.html#cfn-opensearchmemory-space-memorystrategy-name
            '''
            result = self._values.get("name")
            assert result is not None, "Required property 'name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def type(self) -> builtins.str:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategy.html#cfn-opensearchmemory-space-memorystrategy-type
            '''
            result = self._values.get("type")
            assert result is not None, "Required property 'type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def configuration(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyConfigurationProperty"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategy.html#cfn-opensearchmemory-space-memorystrategy-configuration
            '''
            result = self._values.get("configuration")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyConfigurationProperty"]], result)

        @builtins.property
        def description(self) -> typing.Optional[builtins.str]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-opensearchmemory-space-memorystrategy.html#cfn-opensearchmemory-space-memorystrategy-description
            '''
            result = self._values.get("description")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MemoryStrategyProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_opensearchmemory.CfnSpaceProps",
    jsii_struct_bases=[],
    name_mapping={
        "name": "name",
        "encryption_configuration": "encryptionConfiguration",
        "event_expiry_days": "eventExpiryDays",
        "extraction_model_id": "extractionModelId",
        "memory_expiry_days": "memoryExpiryDays",
        "memory_strategies": "memoryStrategies",
        "tags": "tags",
    },
)
class CfnSpaceProps:
    def __init__(
        self,
        *,
        name: builtins.str,
        encryption_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnSpace.EncryptionConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        event_expiry_days: typing.Optional[jsii.Number] = None,
        extraction_model_id: typing.Optional[builtins.str] = None,
        memory_expiry_days: typing.Optional[jsii.Number] = None,
        memory_strategies: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnSpace.MemoryStrategyProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnSpace``.

        :param name: 
        :param encryption_configuration: 
        :param event_expiry_days: 
        :param extraction_model_id: 
        :param memory_expiry_days: 
        :param memory_strategies: 
        :param tags: An array of key-value pairs to apply to this resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_opensearchmemory as opensearchmemory
            
            cfn_space_props = opensearchmemory.CfnSpaceProps(
                name="name",
            
                # the properties below are optional
                encryption_configuration=opensearchmemory.CfnSpace.EncryptionConfigurationProperty(
                    kms_key_arn="kmsKeyArn"
                ),
                event_expiry_days=123,
                extraction_model_id="extractionModelId",
                memory_expiry_days=123,
                memory_strategies=[opensearchmemory.CfnSpace.MemoryStrategyProperty(
                    name="name",
                    type="type",
            
                    # the properties below are optional
                    configuration=opensearchmemory.CfnSpace.MemoryStrategyConfigurationProperty(
                        consolidation_enabled=False,
                        extract_every_n_messages=123,
                        extract_every_n_tokens=123,
                        extraction_prompt="extractionPrompt",
                        extraction_seed_recent_n=123,
                        extraction_seed_top_k=123,
                        idle_timeout_seconds=123
                    ),
                    description="description"
                )],
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d2c5855c0c35031e2a4c7c921be4abaeb70f47f0ba304441f8508ad82236d5bb)
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument encryption_configuration", value=encryption_configuration, expected_type=type_hints["encryption_configuration"])
            check_type(argname="argument event_expiry_days", value=event_expiry_days, expected_type=type_hints["event_expiry_days"])
            check_type(argname="argument extraction_model_id", value=extraction_model_id, expected_type=type_hints["extraction_model_id"])
            check_type(argname="argument memory_expiry_days", value=memory_expiry_days, expected_type=type_hints["memory_expiry_days"])
            check_type(argname="argument memory_strategies", value=memory_strategies, expected_type=type_hints["memory_strategies"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "name": name,
        }
        if encryption_configuration is not None:
            self._values["encryption_configuration"] = encryption_configuration
        if event_expiry_days is not None:
            self._values["event_expiry_days"] = event_expiry_days
        if extraction_model_id is not None:
            self._values["extraction_model_id"] = extraction_model_id
        if memory_expiry_days is not None:
            self._values["memory_expiry_days"] = memory_expiry_days
        if memory_strategies is not None:
            self._values["memory_strategies"] = memory_strategies
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def name(self) -> builtins.str:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-name
        '''
        result = self._values.get("name")
        assert result is not None, "Required property 'name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def encryption_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.EncryptionConfigurationProperty"]]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-encryptionconfiguration
        '''
        result = self._values.get("encryption_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.EncryptionConfigurationProperty"]], result)

    @builtins.property
    def event_expiry_days(self) -> typing.Optional[jsii.Number]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-eventexpirydays
        '''
        result = self._values.get("event_expiry_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def extraction_model_id(self) -> typing.Optional[builtins.str]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-extractionmodelid
        '''
        result = self._values.get("extraction_model_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def memory_expiry_days(self) -> typing.Optional[jsii.Number]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-memoryexpirydays
        '''
        result = self._values.get("memory_expiry_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def memory_strategies(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyProperty"]]]]:
        '''
        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-memorystrategies
        '''
        result = self._values.get("memory_strategies")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnSpace.MemoryStrategyProperty"]]]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''An array of key-value pairs to apply to this resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-opensearchmemory-space.html#cfn-opensearchmemory-space-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnSpaceProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnSpace",
    "CfnSpaceProps",
]

publication.publish()

def _typecheckingstub__e41c9471f598df1e79af76690c1df2cb8aa7d54cb2ad6be67cc98bb03497c55e(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnSpace.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    event_expiry_days: typing.Optional[jsii.Number] = None,
    extraction_model_id: typing.Optional[builtins.str] = None,
    memory_expiry_days: typing.Optional[jsii.Number] = None,
    memory_strategies: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnSpace.MemoryStrategyProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bada804df24f8ce2bc1bb2254a36e45bd704c9e7c8bacb0807d6932f31c6eb21(
    resource: _aws_opensearchmemory_f9e4db46.ISpaceRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0282cb31cb0901906d0dc1f98d71341e4ce7711a932943b62e815efab8dbe7cc(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9cc998e8b37f5c3e03a870f57ed683f7b99a5cdfbc3083fa42365639bbada99b(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9f7a3f3220321b735b409ac94ce26d9d52086b9328c6adf7794841c5a80396d4(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__05219463e62456987eca9d3418ba4b109bd27a41e8a8c9c547ee6da9a73e0deb(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cbbf9ed5a0da2a4204c1af92fbc15ef0cddd33e0d0ba5389c5b1130c21be67da(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnSpace.EncryptionConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__14f0e7a8f41ad8cc16745ec95e86c28b3fef6c1db76b2255845b64606ab7927c(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f479ff0471d442e0bc07a947ca840ab0990575575d94e97701cd70a338b6b21(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__400d8c9d658cec7a8e9346aea55e85264f162f8229587471d050c7deabf7214b(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fb473d1d6760e6d5ad4308cee75c61277afb1a3ed3ecc8f5f80b0b7b77801706(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnSpace.MemoryStrategyProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bb81fe288d318e70bd7d4ef9e14addd5dc65321201303d833c40d7e22935168f(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__656a21c72a7a1dab498c2a2f256f5cef7d42264e1b17b46ee053a1219f561949(
    *,
    kms_key_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ab3b54c43daea3aa5dc73127f321ca94ea286805779e3d444205dd2e51b31cf2(
    *,
    consolidation_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    extract_every_n_messages: typing.Optional[jsii.Number] = None,
    extract_every_n_tokens: typing.Optional[jsii.Number] = None,
    extraction_prompt: typing.Optional[builtins.str] = None,
    extraction_seed_recent_n: typing.Optional[jsii.Number] = None,
    extraction_seed_top_k: typing.Optional[jsii.Number] = None,
    idle_timeout_seconds: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__13564a964b546c40b48b3c132efe3c6f5c761e5b4daaca8771a6ed1c4a9bff39(
    *,
    name: builtins.str,
    type: builtins.str,
    configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnSpace.MemoryStrategyConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    description: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d2c5855c0c35031e2a4c7c921be4abaeb70f47f0ba304441f8508ad82236d5bb(
    *,
    name: builtins.str,
    encryption_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnSpace.EncryptionConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    event_expiry_days: typing.Optional[jsii.Number] = None,
    extraction_model_id: typing.Optional[builtins.str] = None,
    memory_expiry_days: typing.Optional[jsii.Number] = None,
    memory_strategies: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnSpace.MemoryStrategyProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
