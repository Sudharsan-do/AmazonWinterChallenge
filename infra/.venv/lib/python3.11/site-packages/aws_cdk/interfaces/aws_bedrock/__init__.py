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
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.AgentAliasReference",
    jsii_struct_bases=[],
    name_mapping={
        "agent_alias_arn": "agentAliasArn",
        "agent_alias_id": "agentAliasId",
        "agent_id": "agentId",
    },
)
class AgentAliasReference:
    def __init__(
        self,
        *,
        agent_alias_arn: builtins.str,
        agent_alias_id: builtins.str,
        agent_id: builtins.str,
    ) -> None:
        '''A reference to a AgentAlias resource.

        :param agent_alias_arn: The ARN of the AgentAlias resource.
        :param agent_alias_id: The AgentAliasId of the AgentAlias resource.
        :param agent_id: The AgentId of the AgentAlias resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            agent_alias_reference = interfaces_bedrock.AgentAliasReference(
                agent_alias_arn="agentAliasArn",
                agent_alias_id="agentAliasId",
                agent_id="agentId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b7863ca07ea79b188f977c72e03ff9119313dd3281bfea1fdc780c42e1e66684)
            check_type(argname="argument agent_alias_arn", value=agent_alias_arn, expected_type=type_hints["agent_alias_arn"])
            check_type(argname="argument agent_alias_id", value=agent_alias_id, expected_type=type_hints["agent_alias_id"])
            check_type(argname="argument agent_id", value=agent_id, expected_type=type_hints["agent_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "agent_alias_arn": agent_alias_arn,
            "agent_alias_id": agent_alias_id,
            "agent_id": agent_id,
        }

    @builtins.property
    def agent_alias_arn(self) -> builtins.str:
        '''The ARN of the AgentAlias resource.'''
        result = self._values.get("agent_alias_arn")
        assert result is not None, "Required property 'agent_alias_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def agent_alias_id(self) -> builtins.str:
        '''The AgentAliasId of the AgentAlias resource.'''
        result = self._values.get("agent_alias_id")
        assert result is not None, "Required property 'agent_alias_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def agent_id(self) -> builtins.str:
        '''The AgentId of the AgentAlias resource.'''
        result = self._values.get("agent_id")
        assert result is not None, "Required property 'agent_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AgentAliasReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.AgentReference",
    jsii_struct_bases=[],
    name_mapping={"agent_arn": "agentArn", "agent_id": "agentId"},
)
class AgentReference:
    def __init__(self, *, agent_arn: builtins.str, agent_id: builtins.str) -> None:
        '''A reference to a Agent resource.

        :param agent_arn: The ARN of the Agent resource.
        :param agent_id: The AgentId of the Agent resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            agent_reference = interfaces_bedrock.AgentReference(
                agent_arn="agentArn",
                agent_id="agentId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aea3cfbcffff2ed7540a46c8063a2135275d1028bbdec6bdbd46f8d6317f5907)
            check_type(argname="argument agent_arn", value=agent_arn, expected_type=type_hints["agent_arn"])
            check_type(argname="argument agent_id", value=agent_id, expected_type=type_hints["agent_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "agent_arn": agent_arn,
            "agent_id": agent_id,
        }

    @builtins.property
    def agent_arn(self) -> builtins.str:
        '''The ARN of the Agent resource.'''
        result = self._values.get("agent_arn")
        assert result is not None, "Required property 'agent_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def agent_id(self) -> builtins.str:
        '''The AgentId of the Agent resource.'''
        result = self._values.get("agent_id")
        assert result is not None, "Required property 'agent_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AgentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.ApplicationInferenceProfileReference",
    jsii_struct_bases=[],
    name_mapping={"inference_profile_identifier": "inferenceProfileIdentifier"},
)
class ApplicationInferenceProfileReference:
    def __init__(self, *, inference_profile_identifier: builtins.str) -> None:
        '''A reference to a ApplicationInferenceProfile resource.

        :param inference_profile_identifier: The InferenceProfileIdentifier of the ApplicationInferenceProfile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            application_inference_profile_reference = interfaces_bedrock.ApplicationInferenceProfileReference(
                inference_profile_identifier="inferenceProfileIdentifier"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4a9312f77d90c2991e17437afdee91a2a8e231ad7ed8db9d5b592a11c0bafb31)
            check_type(argname="argument inference_profile_identifier", value=inference_profile_identifier, expected_type=type_hints["inference_profile_identifier"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "inference_profile_identifier": inference_profile_identifier,
        }

    @builtins.property
    def inference_profile_identifier(self) -> builtins.str:
        '''The InferenceProfileIdentifier of the ApplicationInferenceProfile resource.'''
        result = self._values.get("inference_profile_identifier")
        assert result is not None, "Required property 'inference_profile_identifier' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApplicationInferenceProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.AutomatedReasoningPolicyReference",
    jsii_struct_bases=[],
    name_mapping={"policy_arn": "policyArn"},
)
class AutomatedReasoningPolicyReference:
    def __init__(self, *, policy_arn: builtins.str) -> None:
        '''A reference to a AutomatedReasoningPolicy resource.

        :param policy_arn: The PolicyArn of the AutomatedReasoningPolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            automated_reasoning_policy_reference = interfaces_bedrock.AutomatedReasoningPolicyReference(
                policy_arn="policyArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8ddf668bf79c1411180f49e3b2f2491ea0caf68d4e73da779e6e8289bb0a346b)
            check_type(argname="argument policy_arn", value=policy_arn, expected_type=type_hints["policy_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "policy_arn": policy_arn,
        }

    @builtins.property
    def policy_arn(self) -> builtins.str:
        '''The PolicyArn of the AutomatedReasoningPolicy resource.'''
        result = self._values.get("policy_arn")
        assert result is not None, "Required property 'policy_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AutomatedReasoningPolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.AutomatedReasoningPolicyVersionReference",
    jsii_struct_bases=[],
    name_mapping={"policy_arn": "policyArn", "version": "version"},
)
class AutomatedReasoningPolicyVersionReference:
    def __init__(self, *, policy_arn: builtins.str, version: builtins.str) -> None:
        '''A reference to a AutomatedReasoningPolicyVersion resource.

        :param policy_arn: The PolicyArn of the AutomatedReasoningPolicyVersion resource.
        :param version: The Version of the AutomatedReasoningPolicyVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            automated_reasoning_policy_version_reference = interfaces_bedrock.AutomatedReasoningPolicyVersionReference(
                policy_arn="policyArn",
                version="version"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__178718377c8c6e20e87dd12c80145195f71cc3a95b298c70f47ca3e4f10989a6)
            check_type(argname="argument policy_arn", value=policy_arn, expected_type=type_hints["policy_arn"])
            check_type(argname="argument version", value=version, expected_type=type_hints["version"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "policy_arn": policy_arn,
            "version": version,
        }

    @builtins.property
    def policy_arn(self) -> builtins.str:
        '''The PolicyArn of the AutomatedReasoningPolicyVersion resource.'''
        result = self._values.get("policy_arn")
        assert result is not None, "Required property 'policy_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def version(self) -> builtins.str:
        '''The Version of the AutomatedReasoningPolicyVersion resource.'''
        result = self._values.get("version")
        assert result is not None, "Required property 'version' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AutomatedReasoningPolicyVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.BlueprintReference",
    jsii_struct_bases=[],
    name_mapping={"blueprint_arn": "blueprintArn"},
)
class BlueprintReference:
    def __init__(self, *, blueprint_arn: builtins.str) -> None:
        '''A reference to a Blueprint resource.

        :param blueprint_arn: The BlueprintArn of the Blueprint resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            blueprint_reference = interfaces_bedrock.BlueprintReference(
                blueprint_arn="blueprintArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8c467920c18d9ab11612b085e024f0c8d31837c54bb58d9a67f667e297a91090)
            check_type(argname="argument blueprint_arn", value=blueprint_arn, expected_type=type_hints["blueprint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "blueprint_arn": blueprint_arn,
        }

    @builtins.property
    def blueprint_arn(self) -> builtins.str:
        '''The BlueprintArn of the Blueprint resource.'''
        result = self._values.get("blueprint_arn")
        assert result is not None, "Required property 'blueprint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "BlueprintReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.DataAutomationLibraryReference",
    jsii_struct_bases=[],
    name_mapping={"library_arn": "libraryArn"},
)
class DataAutomationLibraryReference:
    def __init__(self, *, library_arn: builtins.str) -> None:
        '''A reference to a DataAutomationLibrary resource.

        :param library_arn: The LibraryArn of the DataAutomationLibrary resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            data_automation_library_reference = interfaces_bedrock.DataAutomationLibraryReference(
                library_arn="libraryArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d8325aba537bc268aa9e11d252f99d88a31d70632b47f7b645d5f89a6982460e)
            check_type(argname="argument library_arn", value=library_arn, expected_type=type_hints["library_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "library_arn": library_arn,
        }

    @builtins.property
    def library_arn(self) -> builtins.str:
        '''The LibraryArn of the DataAutomationLibrary resource.'''
        result = self._values.get("library_arn")
        assert result is not None, "Required property 'library_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DataAutomationLibraryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.DataAutomationProjectReference",
    jsii_struct_bases=[],
    name_mapping={"project_arn": "projectArn"},
)
class DataAutomationProjectReference:
    def __init__(self, *, project_arn: builtins.str) -> None:
        '''A reference to a DataAutomationProject resource.

        :param project_arn: The ProjectArn of the DataAutomationProject resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            data_automation_project_reference = interfaces_bedrock.DataAutomationProjectReference(
                project_arn="projectArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__203506f3f388f0173acfcb73d107f5a4214bb61fda1a5934e4815e50677e3398)
            check_type(argname="argument project_arn", value=project_arn, expected_type=type_hints["project_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "project_arn": project_arn,
        }

    @builtins.property
    def project_arn(self) -> builtins.str:
        '''The ProjectArn of the DataAutomationProject resource.'''
        result = self._values.get("project_arn")
        assert result is not None, "Required property 'project_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DataAutomationProjectReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.DataSourceReference",
    jsii_struct_bases=[],
    name_mapping={
        "data_source_id": "dataSourceId",
        "knowledge_base_id": "knowledgeBaseId",
    },
)
class DataSourceReference:
    def __init__(
        self,
        *,
        data_source_id: builtins.str,
        knowledge_base_id: builtins.str,
    ) -> None:
        '''A reference to a DataSource resource.

        :param data_source_id: The DataSourceId of the DataSource resource.
        :param knowledge_base_id: The KnowledgeBaseId of the DataSource resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            data_source_reference = interfaces_bedrock.DataSourceReference(
                data_source_id="dataSourceId",
                knowledge_base_id="knowledgeBaseId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e0bf2d83e4541e1c43cb719782e1cec816e4258b1bd773390292a218ebdb85e3)
            check_type(argname="argument data_source_id", value=data_source_id, expected_type=type_hints["data_source_id"])
            check_type(argname="argument knowledge_base_id", value=knowledge_base_id, expected_type=type_hints["knowledge_base_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "data_source_id": data_source_id,
            "knowledge_base_id": knowledge_base_id,
        }

    @builtins.property
    def data_source_id(self) -> builtins.str:
        '''The DataSourceId of the DataSource resource.'''
        result = self._values.get("data_source_id")
        assert result is not None, "Required property 'data_source_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def knowledge_base_id(self) -> builtins.str:
        '''The KnowledgeBaseId of the DataSource resource.'''
        result = self._values.get("knowledge_base_id")
        assert result is not None, "Required property 'knowledge_base_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DataSourceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.EnforcedGuardrailConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"config_id": "configId"},
)
class EnforcedGuardrailConfigurationReference:
    def __init__(self, *, config_id: builtins.str) -> None:
        '''A reference to a EnforcedGuardrailConfiguration resource.

        :param config_id: The ConfigId of the EnforcedGuardrailConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            enforced_guardrail_configuration_reference = interfaces_bedrock.EnforcedGuardrailConfigurationReference(
                config_id="configId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e6b6e39b764d1f392b946ac8eecf3bd356bf238c7e0baf7aa49a9f780071f243)
            check_type(argname="argument config_id", value=config_id, expected_type=type_hints["config_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "config_id": config_id,
        }

    @builtins.property
    def config_id(self) -> builtins.str:
        '''The ConfigId of the EnforcedGuardrailConfiguration resource.'''
        result = self._values.get("config_id")
        assert result is not None, "Required property 'config_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EnforcedGuardrailConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.FlowAliasReference",
    jsii_struct_bases=[],
    name_mapping={"flow_alias_arn": "flowAliasArn", "flow_arn": "flowArn"},
)
class FlowAliasReference:
    def __init__(self, *, flow_alias_arn: builtins.str, flow_arn: builtins.str) -> None:
        '''A reference to a FlowAlias resource.

        :param flow_alias_arn: The Arn of the FlowAlias resource.
        :param flow_arn: The FlowArn of the FlowAlias resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            flow_alias_reference = interfaces_bedrock.FlowAliasReference(
                flow_alias_arn="flowAliasArn",
                flow_arn="flowArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cd4ba560709dca470a071df17cea02681b0a31fe31bb8cb4f206c48e66d1c751)
            check_type(argname="argument flow_alias_arn", value=flow_alias_arn, expected_type=type_hints["flow_alias_arn"])
            check_type(argname="argument flow_arn", value=flow_arn, expected_type=type_hints["flow_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "flow_alias_arn": flow_alias_arn,
            "flow_arn": flow_arn,
        }

    @builtins.property
    def flow_alias_arn(self) -> builtins.str:
        '''The Arn of the FlowAlias resource.'''
        result = self._values.get("flow_alias_arn")
        assert result is not None, "Required property 'flow_alias_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def flow_arn(self) -> builtins.str:
        '''The FlowArn of the FlowAlias resource.'''
        result = self._values.get("flow_arn")
        assert result is not None, "Required property 'flow_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FlowAliasReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.FlowReference",
    jsii_struct_bases=[],
    name_mapping={"flow_arn": "flowArn"},
)
class FlowReference:
    def __init__(self, *, flow_arn: builtins.str) -> None:
        '''A reference to a Flow resource.

        :param flow_arn: The Arn of the Flow resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            flow_reference = interfaces_bedrock.FlowReference(
                flow_arn="flowArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3ca1977b41f714c0366a9f6787636edbc6785719f675f1716baea9155bd130bb)
            check_type(argname="argument flow_arn", value=flow_arn, expected_type=type_hints["flow_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "flow_arn": flow_arn,
        }

    @builtins.property
    def flow_arn(self) -> builtins.str:
        '''The Arn of the Flow resource.'''
        result = self._values.get("flow_arn")
        assert result is not None, "Required property 'flow_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FlowReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.FlowVersionReference",
    jsii_struct_bases=[],
    name_mapping={"flow_arn": "flowArn", "version": "version"},
)
class FlowVersionReference:
    def __init__(self, *, flow_arn: builtins.str, version: builtins.str) -> None:
        '''A reference to a FlowVersion resource.

        :param flow_arn: The FlowArn of the FlowVersion resource.
        :param version: The Version of the FlowVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            flow_version_reference = interfaces_bedrock.FlowVersionReference(
                flow_arn="flowArn",
                version="version"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2874419298b6a77a2646ece3a5825bb09b6b15912b8586919219403a05350598)
            check_type(argname="argument flow_arn", value=flow_arn, expected_type=type_hints["flow_arn"])
            check_type(argname="argument version", value=version, expected_type=type_hints["version"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "flow_arn": flow_arn,
            "version": version,
        }

    @builtins.property
    def flow_arn(self) -> builtins.str:
        '''The FlowArn of the FlowVersion resource.'''
        result = self._values.get("flow_arn")
        assert result is not None, "Required property 'flow_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def version(self) -> builtins.str:
        '''The Version of the FlowVersion resource.'''
        result = self._values.get("version")
        assert result is not None, "Required property 'version' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FlowVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.GuardrailReference",
    jsii_struct_bases=[],
    name_mapping={"guardrail_arn": "guardrailArn"},
)
class GuardrailReference:
    def __init__(self, *, guardrail_arn: builtins.str) -> None:
        '''A reference to a Guardrail resource.

        :param guardrail_arn: The GuardrailArn of the Guardrail resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            guardrail_reference = interfaces_bedrock.GuardrailReference(
                guardrail_arn="guardrailArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e2665c2aac3057a56a72b5390eb1e2eb341665446d4bf813819b0eee3accc12b)
            check_type(argname="argument guardrail_arn", value=guardrail_arn, expected_type=type_hints["guardrail_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "guardrail_arn": guardrail_arn,
        }

    @builtins.property
    def guardrail_arn(self) -> builtins.str:
        '''The GuardrailArn of the Guardrail resource.'''
        result = self._values.get("guardrail_arn")
        assert result is not None, "Required property 'guardrail_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GuardrailReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.GuardrailVersionReference",
    jsii_struct_bases=[],
    name_mapping={"guardrail_id": "guardrailId", "version": "version"},
)
class GuardrailVersionReference:
    def __init__(self, *, guardrail_id: builtins.str, version: builtins.str) -> None:
        '''A reference to a GuardrailVersion resource.

        :param guardrail_id: The GuardrailId of the GuardrailVersion resource.
        :param version: The Version of the GuardrailVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            guardrail_version_reference = interfaces_bedrock.GuardrailVersionReference(
                guardrail_id="guardrailId",
                version="version"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d6a893f9decc690a69a3826bfbca36059edb95fc2a7868258aaef41e61af6d40)
            check_type(argname="argument guardrail_id", value=guardrail_id, expected_type=type_hints["guardrail_id"])
            check_type(argname="argument version", value=version, expected_type=type_hints["version"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "guardrail_id": guardrail_id,
            "version": version,
        }

    @builtins.property
    def guardrail_id(self) -> builtins.str:
        '''The GuardrailId of the GuardrailVersion resource.'''
        result = self._values.get("guardrail_id")
        assert result is not None, "Required property 'guardrail_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def version(self) -> builtins.str:
        '''The Version of the GuardrailVersion resource.'''
        result = self._values.get("version")
        assert result is not None, "Required property 'version' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "GuardrailVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IAgentAliasRef")
class IAgentAliasRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AgentAlias.'''

    @builtins.property
    @jsii.member(jsii_name="agentAliasRef")
    def agent_alias_ref(self) -> "AgentAliasReference":
        '''A reference to a AgentAlias resource.'''
        ...


class _IAgentAliasRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AgentAlias.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IAgentAliasRef"

    @builtins.property
    @jsii.member(jsii_name="agentAliasRef")
    def agent_alias_ref(self) -> "AgentAliasReference":
        '''A reference to a AgentAlias resource.'''
        return typing.cast("AgentAliasReference", jsii.get(self, "agentAliasRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAgentAliasRef).__jsii_proxy_class__ = lambda : _IAgentAliasRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IAgentRef")
class IAgentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Agent.'''

    @builtins.property
    @jsii.member(jsii_name="agentRef")
    def agent_ref(self) -> "AgentReference":
        '''A reference to a Agent resource.'''
        ...


class _IAgentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Agent.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IAgentRef"

    @builtins.property
    @jsii.member(jsii_name="agentRef")
    def agent_ref(self) -> "AgentReference":
        '''A reference to a Agent resource.'''
        return typing.cast("AgentReference", jsii.get(self, "agentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAgentRef).__jsii_proxy_class__ = lambda : _IAgentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IApplicationInferenceProfileRef"
)
class IApplicationInferenceProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ApplicationInferenceProfile.'''

    @builtins.property
    @jsii.member(jsii_name="applicationInferenceProfileRef")
    def application_inference_profile_ref(
        self,
    ) -> "ApplicationInferenceProfileReference":
        '''A reference to a ApplicationInferenceProfile resource.'''
        ...


class _IApplicationInferenceProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ApplicationInferenceProfile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IApplicationInferenceProfileRef"

    @builtins.property
    @jsii.member(jsii_name="applicationInferenceProfileRef")
    def application_inference_profile_ref(
        self,
    ) -> "ApplicationInferenceProfileReference":
        '''A reference to a ApplicationInferenceProfile resource.'''
        return typing.cast("ApplicationInferenceProfileReference", jsii.get(self, "applicationInferenceProfileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApplicationInferenceProfileRef).__jsii_proxy_class__ = lambda : _IApplicationInferenceProfileRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IAutomatedReasoningPolicyRef"
)
class IAutomatedReasoningPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AutomatedReasoningPolicy.'''

    @builtins.property
    @jsii.member(jsii_name="automatedReasoningPolicyRef")
    def automated_reasoning_policy_ref(self) -> "AutomatedReasoningPolicyReference":
        '''A reference to a AutomatedReasoningPolicy resource.'''
        ...


class _IAutomatedReasoningPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AutomatedReasoningPolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IAutomatedReasoningPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="automatedReasoningPolicyRef")
    def automated_reasoning_policy_ref(self) -> "AutomatedReasoningPolicyReference":
        '''A reference to a AutomatedReasoningPolicy resource.'''
        return typing.cast("AutomatedReasoningPolicyReference", jsii.get(self, "automatedReasoningPolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAutomatedReasoningPolicyRef).__jsii_proxy_class__ = lambda : _IAutomatedReasoningPolicyRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IAutomatedReasoningPolicyVersionRef"
)
class IAutomatedReasoningPolicyVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AutomatedReasoningPolicyVersion.'''

    @builtins.property
    @jsii.member(jsii_name="automatedReasoningPolicyVersionRef")
    def automated_reasoning_policy_version_ref(
        self,
    ) -> "AutomatedReasoningPolicyVersionReference":
        '''A reference to a AutomatedReasoningPolicyVersion resource.'''
        ...


class _IAutomatedReasoningPolicyVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AutomatedReasoningPolicyVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IAutomatedReasoningPolicyVersionRef"

    @builtins.property
    @jsii.member(jsii_name="automatedReasoningPolicyVersionRef")
    def automated_reasoning_policy_version_ref(
        self,
    ) -> "AutomatedReasoningPolicyVersionReference":
        '''A reference to a AutomatedReasoningPolicyVersion resource.'''
        return typing.cast("AutomatedReasoningPolicyVersionReference", jsii.get(self, "automatedReasoningPolicyVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAutomatedReasoningPolicyVersionRef).__jsii_proxy_class__ = lambda : _IAutomatedReasoningPolicyVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IBlueprintRef")
class IBlueprintRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Blueprint.'''

    @builtins.property
    @jsii.member(jsii_name="blueprintRef")
    def blueprint_ref(self) -> "BlueprintReference":
        '''A reference to a Blueprint resource.'''
        ...


class _IBlueprintRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Blueprint.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IBlueprintRef"

    @builtins.property
    @jsii.member(jsii_name="blueprintRef")
    def blueprint_ref(self) -> "BlueprintReference":
        '''A reference to a Blueprint resource.'''
        return typing.cast("BlueprintReference", jsii.get(self, "blueprintRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IBlueprintRef).__jsii_proxy_class__ = lambda : _IBlueprintRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IDataAutomationLibraryRef"
)
class IDataAutomationLibraryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DataAutomationLibrary.'''

    @builtins.property
    @jsii.member(jsii_name="dataAutomationLibraryRef")
    def data_automation_library_ref(self) -> "DataAutomationLibraryReference":
        '''A reference to a DataAutomationLibrary resource.'''
        ...


class _IDataAutomationLibraryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DataAutomationLibrary.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IDataAutomationLibraryRef"

    @builtins.property
    @jsii.member(jsii_name="dataAutomationLibraryRef")
    def data_automation_library_ref(self) -> "DataAutomationLibraryReference":
        '''A reference to a DataAutomationLibrary resource.'''
        return typing.cast("DataAutomationLibraryReference", jsii.get(self, "dataAutomationLibraryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDataAutomationLibraryRef).__jsii_proxy_class__ = lambda : _IDataAutomationLibraryRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IDataAutomationProjectRef"
)
class IDataAutomationProjectRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DataAutomationProject.'''

    @builtins.property
    @jsii.member(jsii_name="dataAutomationProjectRef")
    def data_automation_project_ref(self) -> "DataAutomationProjectReference":
        '''A reference to a DataAutomationProject resource.'''
        ...


class _IDataAutomationProjectRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DataAutomationProject.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IDataAutomationProjectRef"

    @builtins.property
    @jsii.member(jsii_name="dataAutomationProjectRef")
    def data_automation_project_ref(self) -> "DataAutomationProjectReference":
        '''A reference to a DataAutomationProject resource.'''
        return typing.cast("DataAutomationProjectReference", jsii.get(self, "dataAutomationProjectRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDataAutomationProjectRef).__jsii_proxy_class__ = lambda : _IDataAutomationProjectRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IDataSourceRef")
class IDataSourceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DataSource.'''

    @builtins.property
    @jsii.member(jsii_name="dataSourceRef")
    def data_source_ref(self) -> "DataSourceReference":
        '''A reference to a DataSource resource.'''
        ...


class _IDataSourceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DataSource.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IDataSourceRef"

    @builtins.property
    @jsii.member(jsii_name="dataSourceRef")
    def data_source_ref(self) -> "DataSourceReference":
        '''A reference to a DataSource resource.'''
        return typing.cast("DataSourceReference", jsii.get(self, "dataSourceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDataSourceRef).__jsii_proxy_class__ = lambda : _IDataSourceRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IEnforcedGuardrailConfigurationRef"
)
class IEnforcedGuardrailConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EnforcedGuardrailConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="enforcedGuardrailConfigurationRef")
    def enforced_guardrail_configuration_ref(
        self,
    ) -> "EnforcedGuardrailConfigurationReference":
        '''A reference to a EnforcedGuardrailConfiguration resource.'''
        ...


class _IEnforcedGuardrailConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EnforcedGuardrailConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IEnforcedGuardrailConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="enforcedGuardrailConfigurationRef")
    def enforced_guardrail_configuration_ref(
        self,
    ) -> "EnforcedGuardrailConfigurationReference":
        '''A reference to a EnforcedGuardrailConfiguration resource.'''
        return typing.cast("EnforcedGuardrailConfigurationReference", jsii.get(self, "enforcedGuardrailConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEnforcedGuardrailConfigurationRef).__jsii_proxy_class__ = lambda : _IEnforcedGuardrailConfigurationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IFlowAliasRef")
class IFlowAliasRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a FlowAlias.'''

    @builtins.property
    @jsii.member(jsii_name="flowAliasRef")
    def flow_alias_ref(self) -> "FlowAliasReference":
        '''A reference to a FlowAlias resource.'''
        ...


class _IFlowAliasRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a FlowAlias.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IFlowAliasRef"

    @builtins.property
    @jsii.member(jsii_name="flowAliasRef")
    def flow_alias_ref(self) -> "FlowAliasReference":
        '''A reference to a FlowAlias resource.'''
        return typing.cast("FlowAliasReference", jsii.get(self, "flowAliasRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFlowAliasRef).__jsii_proxy_class__ = lambda : _IFlowAliasRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IFlowRef")
class IFlowRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Flow.'''

    @builtins.property
    @jsii.member(jsii_name="flowRef")
    def flow_ref(self) -> "FlowReference":
        '''A reference to a Flow resource.'''
        ...


class _IFlowRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Flow.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IFlowRef"

    @builtins.property
    @jsii.member(jsii_name="flowRef")
    def flow_ref(self) -> "FlowReference":
        '''A reference to a Flow resource.'''
        return typing.cast("FlowReference", jsii.get(self, "flowRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFlowRef).__jsii_proxy_class__ = lambda : _IFlowRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IFlowVersionRef")
class IFlowVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a FlowVersion.'''

    @builtins.property
    @jsii.member(jsii_name="flowVersionRef")
    def flow_version_ref(self) -> "FlowVersionReference":
        '''A reference to a FlowVersion resource.'''
        ...


class _IFlowVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a FlowVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IFlowVersionRef"

    @builtins.property
    @jsii.member(jsii_name="flowVersionRef")
    def flow_version_ref(self) -> "FlowVersionReference":
        '''A reference to a FlowVersion resource.'''
        return typing.cast("FlowVersionReference", jsii.get(self, "flowVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFlowVersionRef).__jsii_proxy_class__ = lambda : _IFlowVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IGuardrailRef")
class IGuardrailRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Guardrail.'''

    @builtins.property
    @jsii.member(jsii_name="guardrailRef")
    def guardrail_ref(self) -> "GuardrailReference":
        '''A reference to a Guardrail resource.'''
        ...


class _IGuardrailRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Guardrail.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IGuardrailRef"

    @builtins.property
    @jsii.member(jsii_name="guardrailRef")
    def guardrail_ref(self) -> "GuardrailReference":
        '''A reference to a Guardrail resource.'''
        return typing.cast("GuardrailReference", jsii.get(self, "guardrailRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGuardrailRef).__jsii_proxy_class__ = lambda : _IGuardrailRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IGuardrailVersionRef")
class IGuardrailVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a GuardrailVersion.'''

    @builtins.property
    @jsii.member(jsii_name="guardrailVersionRef")
    def guardrail_version_ref(self) -> "GuardrailVersionReference":
        '''A reference to a GuardrailVersion resource.'''
        ...


class _IGuardrailVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a GuardrailVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IGuardrailVersionRef"

    @builtins.property
    @jsii.member(jsii_name="guardrailVersionRef")
    def guardrail_version_ref(self) -> "GuardrailVersionReference":
        '''A reference to a GuardrailVersion resource.'''
        return typing.cast("GuardrailVersionReference", jsii.get(self, "guardrailVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IGuardrailVersionRef).__jsii_proxy_class__ = lambda : _IGuardrailVersionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IIntelligentPromptRouterRef"
)
class IIntelligentPromptRouterRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a IntelligentPromptRouter.'''

    @builtins.property
    @jsii.member(jsii_name="intelligentPromptRouterRef")
    def intelligent_prompt_router_ref(self) -> "IntelligentPromptRouterReference":
        '''A reference to a IntelligentPromptRouter resource.'''
        ...


class _IIntelligentPromptRouterRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a IntelligentPromptRouter.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IIntelligentPromptRouterRef"

    @builtins.property
    @jsii.member(jsii_name="intelligentPromptRouterRef")
    def intelligent_prompt_router_ref(self) -> "IntelligentPromptRouterReference":
        '''A reference to a IntelligentPromptRouter resource.'''
        return typing.cast("IntelligentPromptRouterReference", jsii.get(self, "intelligentPromptRouterRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IIntelligentPromptRouterRef).__jsii_proxy_class__ = lambda : _IIntelligentPromptRouterRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IKnowledgeBasePolicyRef")
class IKnowledgeBasePolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a KnowledgeBasePolicy.'''

    @builtins.property
    @jsii.member(jsii_name="knowledgeBasePolicyRef")
    def knowledge_base_policy_ref(self) -> "KnowledgeBasePolicyReference":
        '''A reference to a KnowledgeBasePolicy resource.'''
        ...


class _IKnowledgeBasePolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a KnowledgeBasePolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IKnowledgeBasePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="knowledgeBasePolicyRef")
    def knowledge_base_policy_ref(self) -> "KnowledgeBasePolicyReference":
        '''A reference to a KnowledgeBasePolicy resource.'''
        return typing.cast("KnowledgeBasePolicyReference", jsii.get(self, "knowledgeBasePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IKnowledgeBasePolicyRef).__jsii_proxy_class__ = lambda : _IKnowledgeBasePolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IKnowledgeBaseRef")
class IKnowledgeBaseRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a KnowledgeBase.'''

    @builtins.property
    @jsii.member(jsii_name="knowledgeBaseRef")
    def knowledge_base_ref(self) -> "KnowledgeBaseReference":
        '''A reference to a KnowledgeBase resource.'''
        ...


class _IKnowledgeBaseRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a KnowledgeBase.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IKnowledgeBaseRef"

    @builtins.property
    @jsii.member(jsii_name="knowledgeBaseRef")
    def knowledge_base_ref(self) -> "KnowledgeBaseReference":
        '''A reference to a KnowledgeBase resource.'''
        return typing.cast("KnowledgeBaseReference", jsii.get(self, "knowledgeBaseRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IKnowledgeBaseRef).__jsii_proxy_class__ = lambda : _IKnowledgeBaseRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IPromptRef")
class IPromptRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Prompt.'''

    @builtins.property
    @jsii.member(jsii_name="promptRef")
    def prompt_ref(self) -> "PromptReference":
        '''A reference to a Prompt resource.'''
        ...


class _IPromptRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Prompt.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IPromptRef"

    @builtins.property
    @jsii.member(jsii_name="promptRef")
    def prompt_ref(self) -> "PromptReference":
        '''A reference to a Prompt resource.'''
        return typing.cast("PromptReference", jsii.get(self, "promptRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPromptRef).__jsii_proxy_class__ = lambda : _IPromptRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IPromptVersionRef")
class IPromptVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PromptVersion.'''

    @builtins.property
    @jsii.member(jsii_name="promptVersionRef")
    def prompt_version_ref(self) -> "PromptVersionReference":
        '''A reference to a PromptVersion resource.'''
        ...


class _IPromptVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PromptVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IPromptVersionRef"

    @builtins.property
    @jsii.member(jsii_name="promptVersionRef")
    def prompt_version_ref(self) -> "PromptVersionReference":
        '''A reference to a PromptVersion resource.'''
        return typing.cast("PromptVersionReference", jsii.get(self, "promptVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPromptVersionRef).__jsii_proxy_class__ = lambda : _IPromptVersionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IResourcePolicyRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IResourcePolicyRef"

    @builtins.property
    @jsii.member(jsii_name="resourcePolicyRef")
    def resource_policy_ref(self) -> "ResourcePolicyReference":
        '''A reference to a ResourcePolicy resource.'''
        return typing.cast("ResourcePolicyReference", jsii.get(self, "resourcePolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IResourcePolicyRef).__jsii_proxy_class__ = lambda : _IResourcePolicyRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IRetrievalInstructionRef"
)
class IRetrievalInstructionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RetrievalInstruction.'''

    @builtins.property
    @jsii.member(jsii_name="retrievalInstructionRef")
    def retrieval_instruction_ref(self) -> "RetrievalInstructionReference":
        '''A reference to a RetrievalInstruction resource.'''
        ...


class _IRetrievalInstructionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RetrievalInstruction.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.IRetrievalInstructionRef"

    @builtins.property
    @jsii.member(jsii_name="retrievalInstructionRef")
    def retrieval_instruction_ref(self) -> "RetrievalInstructionReference":
        '''A reference to a RetrievalInstruction resource.'''
        return typing.cast("RetrievalInstructionReference", jsii.get(self, "retrievalInstructionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRetrievalInstructionRef).__jsii_proxy_class__ = lambda : _IRetrievalInstructionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_bedrock.ISessionRef")
class ISessionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Session.'''

    @builtins.property
    @jsii.member(jsii_name="sessionRef")
    def session_ref(self) -> "SessionReference":
        '''A reference to a Session resource.'''
        ...


class _ISessionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Session.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_bedrock.ISessionRef"

    @builtins.property
    @jsii.member(jsii_name="sessionRef")
    def session_ref(self) -> "SessionReference":
        '''A reference to a Session resource.'''
        return typing.cast("SessionReference", jsii.get(self, "sessionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISessionRef).__jsii_proxy_class__ = lambda : _ISessionRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.IntelligentPromptRouterReference",
    jsii_struct_bases=[],
    name_mapping={"prompt_router_arn": "promptRouterArn"},
)
class IntelligentPromptRouterReference:
    def __init__(self, *, prompt_router_arn: builtins.str) -> None:
        '''A reference to a IntelligentPromptRouter resource.

        :param prompt_router_arn: The PromptRouterArn of the IntelligentPromptRouter resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            intelligent_prompt_router_reference = interfaces_bedrock.IntelligentPromptRouterReference(
                prompt_router_arn="promptRouterArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__38a40ff6e0abe9dc6f7aade274b0120c2e6f40eee77f6758ec3f0558d176e782)
            check_type(argname="argument prompt_router_arn", value=prompt_router_arn, expected_type=type_hints["prompt_router_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "prompt_router_arn": prompt_router_arn,
        }

    @builtins.property
    def prompt_router_arn(self) -> builtins.str:
        '''The PromptRouterArn of the IntelligentPromptRouter resource.'''
        result = self._values.get("prompt_router_arn")
        assert result is not None, "Required property 'prompt_router_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "IntelligentPromptRouterReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.KnowledgeBasePolicyReference",
    jsii_struct_bases=[],
    name_mapping={"knowledge_base_id": "knowledgeBaseId"},
)
class KnowledgeBasePolicyReference:
    def __init__(self, *, knowledge_base_id: builtins.str) -> None:
        '''A reference to a KnowledgeBasePolicy resource.

        :param knowledge_base_id: The KnowledgeBaseId of the KnowledgeBasePolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            knowledge_base_policy_reference = interfaces_bedrock.KnowledgeBasePolicyReference(
                knowledge_base_id="knowledgeBaseId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__27cdecb28f0b4e0486de8a40f76b425eae7d8f34678b405aad2315f9c459552f)
            check_type(argname="argument knowledge_base_id", value=knowledge_base_id, expected_type=type_hints["knowledge_base_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "knowledge_base_id": knowledge_base_id,
        }

    @builtins.property
    def knowledge_base_id(self) -> builtins.str:
        '''The KnowledgeBaseId of the KnowledgeBasePolicy resource.'''
        result = self._values.get("knowledge_base_id")
        assert result is not None, "Required property 'knowledge_base_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "KnowledgeBasePolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.KnowledgeBaseReference",
    jsii_struct_bases=[],
    name_mapping={
        "knowledge_base_arn": "knowledgeBaseArn",
        "knowledge_base_id": "knowledgeBaseId",
    },
)
class KnowledgeBaseReference:
    def __init__(
        self,
        *,
        knowledge_base_arn: builtins.str,
        knowledge_base_id: builtins.str,
    ) -> None:
        '''A reference to a KnowledgeBase resource.

        :param knowledge_base_arn: The ARN of the KnowledgeBase resource.
        :param knowledge_base_id: The KnowledgeBaseId of the KnowledgeBase resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            knowledge_base_reference = interfaces_bedrock.KnowledgeBaseReference(
                knowledge_base_arn="knowledgeBaseArn",
                knowledge_base_id="knowledgeBaseId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b94f3e512cb504adcdb57798a5a24eb1317d023c697a912239afbe89bab2685a)
            check_type(argname="argument knowledge_base_arn", value=knowledge_base_arn, expected_type=type_hints["knowledge_base_arn"])
            check_type(argname="argument knowledge_base_id", value=knowledge_base_id, expected_type=type_hints["knowledge_base_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "knowledge_base_arn": knowledge_base_arn,
            "knowledge_base_id": knowledge_base_id,
        }

    @builtins.property
    def knowledge_base_arn(self) -> builtins.str:
        '''The ARN of the KnowledgeBase resource.'''
        result = self._values.get("knowledge_base_arn")
        assert result is not None, "Required property 'knowledge_base_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def knowledge_base_id(self) -> builtins.str:
        '''The KnowledgeBaseId of the KnowledgeBase resource.'''
        result = self._values.get("knowledge_base_id")
        assert result is not None, "Required property 'knowledge_base_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "KnowledgeBaseReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.PromptReference",
    jsii_struct_bases=[],
    name_mapping={"prompt_arn": "promptArn"},
)
class PromptReference:
    def __init__(self, *, prompt_arn: builtins.str) -> None:
        '''A reference to a Prompt resource.

        :param prompt_arn: The Arn of the Prompt resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            prompt_reference = interfaces_bedrock.PromptReference(
                prompt_arn="promptArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__824c4b5df0dd7a9ba3a74d15b7e6c36f15575e13a951b91dfe44fa9357bdf1a7)
            check_type(argname="argument prompt_arn", value=prompt_arn, expected_type=type_hints["prompt_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "prompt_arn": prompt_arn,
        }

    @builtins.property
    def prompt_arn(self) -> builtins.str:
        '''The Arn of the Prompt resource.'''
        result = self._values.get("prompt_arn")
        assert result is not None, "Required property 'prompt_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PromptReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.PromptVersionReference",
    jsii_struct_bases=[],
    name_mapping={"prompt_version_arn": "promptVersionArn"},
)
class PromptVersionReference:
    def __init__(self, *, prompt_version_arn: builtins.str) -> None:
        '''A reference to a PromptVersion resource.

        :param prompt_version_arn: The Arn of the PromptVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            prompt_version_reference = interfaces_bedrock.PromptVersionReference(
                prompt_version_arn="promptVersionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ac6e1c09d9b0c0069246f971a0e480a42b0dbc077e6ec81b3c8390956134b6be)
            check_type(argname="argument prompt_version_arn", value=prompt_version_arn, expected_type=type_hints["prompt_version_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "prompt_version_arn": prompt_version_arn,
        }

    @builtins.property
    def prompt_version_arn(self) -> builtins.str:
        '''The Arn of the PromptVersion resource.'''
        result = self._values.get("prompt_version_arn")
        assert result is not None, "Required property 'prompt_version_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PromptVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.ResourcePolicyReference",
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
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            resource_policy_reference = interfaces_bedrock.ResourcePolicyReference(
                resource_arn="resourceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c4f45192684c2f8bfe0b8c4c31aa059da7faa64670a744f854a64688eadc5b37)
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
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.RetrievalInstructionReference",
    jsii_struct_bases=[],
    name_mapping={"retrieval_instruction_arn": "retrievalInstructionArn"},
)
class RetrievalInstructionReference:
    def __init__(self, *, retrieval_instruction_arn: builtins.str) -> None:
        '''A reference to a RetrievalInstruction resource.

        :param retrieval_instruction_arn: The Arn of the RetrievalInstruction resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            retrieval_instruction_reference = interfaces_bedrock.RetrievalInstructionReference(
                retrieval_instruction_arn="retrievalInstructionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__951062e4a217875ffd2d5676c24793835ba7d2971749f63f50fd9ef0d1781550)
            check_type(argname="argument retrieval_instruction_arn", value=retrieval_instruction_arn, expected_type=type_hints["retrieval_instruction_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "retrieval_instruction_arn": retrieval_instruction_arn,
        }

    @builtins.property
    def retrieval_instruction_arn(self) -> builtins.str:
        '''The Arn of the RetrievalInstruction resource.'''
        result = self._values.get("retrieval_instruction_arn")
        assert result is not None, "Required property 'retrieval_instruction_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RetrievalInstructionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_bedrock.SessionReference",
    jsii_struct_bases=[],
    name_mapping={"session_arn": "sessionArn"},
)
class SessionReference:
    def __init__(self, *, session_arn: builtins.str) -> None:
        '''A reference to a Session resource.

        :param session_arn: The SessionArn of the Session resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_bedrock as interfaces_bedrock
            
            session_reference = interfaces_bedrock.SessionReference(
                session_arn="sessionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6a9c22e6dec0c465ad0b4942d2e71470a54cb68b3bfb87b5c14357007dc81c01)
            check_type(argname="argument session_arn", value=session_arn, expected_type=type_hints["session_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "session_arn": session_arn,
        }

    @builtins.property
    def session_arn(self) -> builtins.str:
        '''The SessionArn of the Session resource.'''
        result = self._values.get("session_arn")
        assert result is not None, "Required property 'session_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SessionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AgentAliasReference",
    "AgentReference",
    "ApplicationInferenceProfileReference",
    "AutomatedReasoningPolicyReference",
    "AutomatedReasoningPolicyVersionReference",
    "BlueprintReference",
    "DataAutomationLibraryReference",
    "DataAutomationProjectReference",
    "DataSourceReference",
    "EnforcedGuardrailConfigurationReference",
    "FlowAliasReference",
    "FlowReference",
    "FlowVersionReference",
    "GuardrailReference",
    "GuardrailVersionReference",
    "IAgentAliasRef",
    "IAgentRef",
    "IApplicationInferenceProfileRef",
    "IAutomatedReasoningPolicyRef",
    "IAutomatedReasoningPolicyVersionRef",
    "IBlueprintRef",
    "IDataAutomationLibraryRef",
    "IDataAutomationProjectRef",
    "IDataSourceRef",
    "IEnforcedGuardrailConfigurationRef",
    "IFlowAliasRef",
    "IFlowRef",
    "IFlowVersionRef",
    "IGuardrailRef",
    "IGuardrailVersionRef",
    "IIntelligentPromptRouterRef",
    "IKnowledgeBasePolicyRef",
    "IKnowledgeBaseRef",
    "IPromptRef",
    "IPromptVersionRef",
    "IResourcePolicyRef",
    "IRetrievalInstructionRef",
    "ISessionRef",
    "IntelligentPromptRouterReference",
    "KnowledgeBasePolicyReference",
    "KnowledgeBaseReference",
    "PromptReference",
    "PromptVersionReference",
    "ResourcePolicyReference",
    "RetrievalInstructionReference",
    "SessionReference",
]

publication.publish()

def _typecheckingstub__b7863ca07ea79b188f977c72e03ff9119313dd3281bfea1fdc780c42e1e66684(
    *,
    agent_alias_arn: builtins.str,
    agent_alias_id: builtins.str,
    agent_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aea3cfbcffff2ed7540a46c8063a2135275d1028bbdec6bdbd46f8d6317f5907(
    *,
    agent_arn: builtins.str,
    agent_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4a9312f77d90c2991e17437afdee91a2a8e231ad7ed8db9d5b592a11c0bafb31(
    *,
    inference_profile_identifier: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8ddf668bf79c1411180f49e3b2f2491ea0caf68d4e73da779e6e8289bb0a346b(
    *,
    policy_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__178718377c8c6e20e87dd12c80145195f71cc3a95b298c70f47ca3e4f10989a6(
    *,
    policy_arn: builtins.str,
    version: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8c467920c18d9ab11612b085e024f0c8d31837c54bb58d9a67f667e297a91090(
    *,
    blueprint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d8325aba537bc268aa9e11d252f99d88a31d70632b47f7b645d5f89a6982460e(
    *,
    library_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__203506f3f388f0173acfcb73d107f5a4214bb61fda1a5934e4815e50677e3398(
    *,
    project_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e0bf2d83e4541e1c43cb719782e1cec816e4258b1bd773390292a218ebdb85e3(
    *,
    data_source_id: builtins.str,
    knowledge_base_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e6b6e39b764d1f392b946ac8eecf3bd356bf238c7e0baf7aa49a9f780071f243(
    *,
    config_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cd4ba560709dca470a071df17cea02681b0a31fe31bb8cb4f206c48e66d1c751(
    *,
    flow_alias_arn: builtins.str,
    flow_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3ca1977b41f714c0366a9f6787636edbc6785719f675f1716baea9155bd130bb(
    *,
    flow_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2874419298b6a77a2646ece3a5825bb09b6b15912b8586919219403a05350598(
    *,
    flow_arn: builtins.str,
    version: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e2665c2aac3057a56a72b5390eb1e2eb341665446d4bf813819b0eee3accc12b(
    *,
    guardrail_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d6a893f9decc690a69a3826bfbca36059edb95fc2a7868258aaef41e61af6d40(
    *,
    guardrail_id: builtins.str,
    version: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__38a40ff6e0abe9dc6f7aade274b0120c2e6f40eee77f6758ec3f0558d176e782(
    *,
    prompt_router_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__27cdecb28f0b4e0486de8a40f76b425eae7d8f34678b405aad2315f9c459552f(
    *,
    knowledge_base_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b94f3e512cb504adcdb57798a5a24eb1317d023c697a912239afbe89bab2685a(
    *,
    knowledge_base_arn: builtins.str,
    knowledge_base_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__824c4b5df0dd7a9ba3a74d15b7e6c36f15575e13a951b91dfe44fa9357bdf1a7(
    *,
    prompt_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ac6e1c09d9b0c0069246f971a0e480a42b0dbc077e6ec81b3c8390956134b6be(
    *,
    prompt_version_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c4f45192684c2f8bfe0b8c4c31aa059da7faa64670a744f854a64688eadc5b37(
    *,
    resource_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__951062e4a217875ffd2d5676c24793835ba7d2971749f63f50fd9ef0d1781550(
    *,
    retrieval_instruction_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a9c22e6dec0c465ad0b4942d2e71470a54cb68b3bfb87b5c14357007dc81c01(
    *,
    session_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAgentAliasRef, IAgentRef, IApplicationInferenceProfileRef, IAutomatedReasoningPolicyRef, IAutomatedReasoningPolicyVersionRef, IBlueprintRef, IDataAutomationLibraryRef, IDataAutomationProjectRef, IDataSourceRef, IEnforcedGuardrailConfigurationRef, IFlowAliasRef, IFlowRef, IFlowVersionRef, IGuardrailRef, IGuardrailVersionRef, IIntelligentPromptRouterRef, IKnowledgeBasePolicyRef, IKnowledgeBaseRef, IPromptRef, IPromptVersionRef, IResourcePolicyRef, IRetrievalInstructionRef, ISessionRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
