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
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.AIWorkloadConfigReference",
    jsii_struct_bases=[],
    name_mapping={"ai_workload_config_arn": "aiWorkloadConfigArn"},
)
class AIWorkloadConfigReference:
    def __init__(self, *, ai_workload_config_arn: builtins.str) -> None:
        '''A reference to a AIWorkloadConfig resource.

        :param ai_workload_config_arn: The AIWorkloadConfigArn of the AIWorkloadConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            a_i_workload_config_reference = interfaces_sagemaker.AIWorkloadConfigReference(
                ai_workload_config_arn="aiWorkloadConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c18450b198ee74c4ee0c05981d8e3ee1b02b8f0f2db995b34b5fe2585d55fbaf)
            check_type(argname="argument ai_workload_config_arn", value=ai_workload_config_arn, expected_type=type_hints["ai_workload_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "ai_workload_config_arn": ai_workload_config_arn,
        }

    @builtins.property
    def ai_workload_config_arn(self) -> builtins.str:
        '''The AIWorkloadConfigArn of the AIWorkloadConfig resource.'''
        result = self._values.get("ai_workload_config_arn")
        assert result is not None, "Required property 'ai_workload_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AIWorkloadConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ActionReference",
    jsii_struct_bases=[],
    name_mapping={"action_arn": "actionArn"},
)
class ActionReference:
    def __init__(self, *, action_arn: builtins.str) -> None:
        '''A reference to a Action resource.

        :param action_arn: The Arn of the Action resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            action_reference = interfaces_sagemaker.ActionReference(
                action_arn="actionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3854b1be9bf63c9c0e4556fbd57530c701898c4c290c92f8c0c3a7f946617bfe)
            check_type(argname="argument action_arn", value=action_arn, expected_type=type_hints["action_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "action_arn": action_arn,
        }

    @builtins.property
    def action_arn(self) -> builtins.str:
        '''The Arn of the Action resource.'''
        result = self._values.get("action_arn")
        assert result is not None, "Required property 'action_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ActionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.AlgorithmReference",
    jsii_struct_bases=[],
    name_mapping={"algorithm_arn": "algorithmArn"},
)
class AlgorithmReference:
    def __init__(self, *, algorithm_arn: builtins.str) -> None:
        '''A reference to a Algorithm resource.

        :param algorithm_arn: The AlgorithmArn of the Algorithm resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            algorithm_reference = interfaces_sagemaker.AlgorithmReference(
                algorithm_arn="algorithmArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a8032477ff935aca4955bdfd50e949348cae1dd2734a14f676569eb334ff359c)
            check_type(argname="argument algorithm_arn", value=algorithm_arn, expected_type=type_hints["algorithm_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "algorithm_arn": algorithm_arn,
        }

    @builtins.property
    def algorithm_arn(self) -> builtins.str:
        '''The AlgorithmArn of the Algorithm resource.'''
        result = self._values.get("algorithm_arn")
        assert result is not None, "Required property 'algorithm_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AlgorithmReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.AppImageConfigReference",
    jsii_struct_bases=[],
    name_mapping={
        "app_image_config_arn": "appImageConfigArn",
        "app_image_config_name": "appImageConfigName",
    },
)
class AppImageConfigReference:
    def __init__(
        self,
        *,
        app_image_config_arn: builtins.str,
        app_image_config_name: builtins.str,
    ) -> None:
        '''A reference to a AppImageConfig resource.

        :param app_image_config_arn: The ARN of the AppImageConfig resource.
        :param app_image_config_name: The AppImageConfigName of the AppImageConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            app_image_config_reference = interfaces_sagemaker.AppImageConfigReference(
                app_image_config_arn="appImageConfigArn",
                app_image_config_name="appImageConfigName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8605a0bbddb7566b87d731e87346f01eed74a7a840b35f21894ff7b04efe109a)
            check_type(argname="argument app_image_config_arn", value=app_image_config_arn, expected_type=type_hints["app_image_config_arn"])
            check_type(argname="argument app_image_config_name", value=app_image_config_name, expected_type=type_hints["app_image_config_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_image_config_arn": app_image_config_arn,
            "app_image_config_name": app_image_config_name,
        }

    @builtins.property
    def app_image_config_arn(self) -> builtins.str:
        '''The ARN of the AppImageConfig resource.'''
        result = self._values.get("app_image_config_arn")
        assert result is not None, "Required property 'app_image_config_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def app_image_config_name(self) -> builtins.str:
        '''The AppImageConfigName of the AppImageConfig resource.'''
        result = self._values.get("app_image_config_name")
        assert result is not None, "Required property 'app_image_config_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AppImageConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.AppReference",
    jsii_struct_bases=[],
    name_mapping={
        "app_arn": "appArn",
        "app_name": "appName",
        "app_type": "appType",
        "domain_id": "domainId",
        "user_profile_name": "userProfileName",
    },
)
class AppReference:
    def __init__(
        self,
        *,
        app_arn: builtins.str,
        app_name: builtins.str,
        app_type: builtins.str,
        domain_id: builtins.str,
        user_profile_name: builtins.str,
    ) -> None:
        '''A reference to a App resource.

        :param app_arn: The ARN of the App resource.
        :param app_name: The AppName of the App resource.
        :param app_type: The AppType of the App resource.
        :param domain_id: The DomainId of the App resource.
        :param user_profile_name: The UserProfileName of the App resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            app_reference = interfaces_sagemaker.AppReference(
                app_arn="appArn",
                app_name="appName",
                app_type="appType",
                domain_id="domainId",
                user_profile_name="userProfileName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__acf6b4a544b0ae2c52d54ce3ceff8c75d3dcd96d513a527222edb518b2378b61)
            check_type(argname="argument app_arn", value=app_arn, expected_type=type_hints["app_arn"])
            check_type(argname="argument app_name", value=app_name, expected_type=type_hints["app_name"])
            check_type(argname="argument app_type", value=app_type, expected_type=type_hints["app_type"])
            check_type(argname="argument domain_id", value=domain_id, expected_type=type_hints["domain_id"])
            check_type(argname="argument user_profile_name", value=user_profile_name, expected_type=type_hints["user_profile_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_arn": app_arn,
            "app_name": app_name,
            "app_type": app_type,
            "domain_id": domain_id,
            "user_profile_name": user_profile_name,
        }

    @builtins.property
    def app_arn(self) -> builtins.str:
        '''The ARN of the App resource.'''
        result = self._values.get("app_arn")
        assert result is not None, "Required property 'app_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def app_name(self) -> builtins.str:
        '''The AppName of the App resource.'''
        result = self._values.get("app_name")
        assert result is not None, "Required property 'app_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def app_type(self) -> builtins.str:
        '''The AppType of the App resource.'''
        result = self._values.get("app_type")
        assert result is not None, "Required property 'app_type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def domain_id(self) -> builtins.str:
        '''The DomainId of the App resource.'''
        result = self._values.get("domain_id")
        assert result is not None, "Required property 'domain_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def user_profile_name(self) -> builtins.str:
        '''The UserProfileName of the App resource.'''
        result = self._values.get("user_profile_name")
        assert result is not None, "Required property 'user_profile_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "AppReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ArtifactReference",
    jsii_struct_bases=[],
    name_mapping={"artifact_arn": "artifactArn"},
)
class ArtifactReference:
    def __init__(self, *, artifact_arn: builtins.str) -> None:
        '''A reference to a Artifact resource.

        :param artifact_arn: The Arn of the Artifact resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            artifact_reference = interfaces_sagemaker.ArtifactReference(
                artifact_arn="artifactArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__122e4efc7a8f1f1e8b2d9048370bed4aff166b3830af507939268f9e679edfc1)
            check_type(argname="argument artifact_arn", value=artifact_arn, expected_type=type_hints["artifact_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "artifact_arn": artifact_arn,
        }

    @builtins.property
    def artifact_arn(self) -> builtins.str:
        '''The Arn of the Artifact resource.'''
        result = self._values.get("artifact_arn")
        assert result is not None, "Required property 'artifact_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ArtifactReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ClusterReference",
    jsii_struct_bases=[],
    name_mapping={"cluster_arn": "clusterArn"},
)
class ClusterReference:
    def __init__(self, *, cluster_arn: builtins.str) -> None:
        '''A reference to a Cluster resource.

        :param cluster_arn: The ClusterArn of the Cluster resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            cluster_reference = interfaces_sagemaker.ClusterReference(
                cluster_arn="clusterArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b41740c83d2043a3c12795517b06ef5392e313ddf64f0baf09ea7a2ce947048c)
            check_type(argname="argument cluster_arn", value=cluster_arn, expected_type=type_hints["cluster_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "cluster_arn": cluster_arn,
        }

    @builtins.property
    def cluster_arn(self) -> builtins.str:
        '''The ClusterArn of the Cluster resource.'''
        result = self._values.get("cluster_arn")
        assert result is not None, "Required property 'cluster_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ClusterReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ClusterSchedulerConfigReference",
    jsii_struct_bases=[],
    name_mapping={"cluster_scheduler_config_arn": "clusterSchedulerConfigArn"},
)
class ClusterSchedulerConfigReference:
    def __init__(self, *, cluster_scheduler_config_arn: builtins.str) -> None:
        '''A reference to a ClusterSchedulerConfig resource.

        :param cluster_scheduler_config_arn: The ClusterSchedulerConfigArn of the ClusterSchedulerConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            cluster_scheduler_config_reference = interfaces_sagemaker.ClusterSchedulerConfigReference(
                cluster_scheduler_config_arn="clusterSchedulerConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0f97a132c331ef1d14e468e74cc77726cd7dcab8e26ad4566f726aa9647da055)
            check_type(argname="argument cluster_scheduler_config_arn", value=cluster_scheduler_config_arn, expected_type=type_hints["cluster_scheduler_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "cluster_scheduler_config_arn": cluster_scheduler_config_arn,
        }

    @builtins.property
    def cluster_scheduler_config_arn(self) -> builtins.str:
        '''The ClusterSchedulerConfigArn of the ClusterSchedulerConfig resource.'''
        result = self._values.get("cluster_scheduler_config_arn")
        assert result is not None, "Required property 'cluster_scheduler_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ClusterSchedulerConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.CodeRepositoryReference",
    jsii_struct_bases=[],
    name_mapping={"code_repository_arn": "codeRepositoryArn"},
)
class CodeRepositoryReference:
    def __init__(self, *, code_repository_arn: builtins.str) -> None:
        '''A reference to a CodeRepository resource.

        :param code_repository_arn: The CodeRepositoryArn of the CodeRepository resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            code_repository_reference = interfaces_sagemaker.CodeRepositoryReference(
                code_repository_arn="codeRepositoryArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d50203d0b8619bba87d6272a7d3180c525e4133465ac661135be4365a5902520)
            check_type(argname="argument code_repository_arn", value=code_repository_arn, expected_type=type_hints["code_repository_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "code_repository_arn": code_repository_arn,
        }

    @builtins.property
    def code_repository_arn(self) -> builtins.str:
        '''The CodeRepositoryArn of the CodeRepository resource.'''
        result = self._values.get("code_repository_arn")
        assert result is not None, "Required property 'code_repository_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CodeRepositoryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ComputeQuotaReference",
    jsii_struct_bases=[],
    name_mapping={"compute_quota_arn": "computeQuotaArn"},
)
class ComputeQuotaReference:
    def __init__(self, *, compute_quota_arn: builtins.str) -> None:
        '''A reference to a ComputeQuota resource.

        :param compute_quota_arn: The ComputeQuotaArn of the ComputeQuota resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            compute_quota_reference = interfaces_sagemaker.ComputeQuotaReference(
                compute_quota_arn="computeQuotaArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6667fa5e22218809b1e09eb54ccf21fd1aa594267c0a522ece15172450cf1c07)
            check_type(argname="argument compute_quota_arn", value=compute_quota_arn, expected_type=type_hints["compute_quota_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "compute_quota_arn": compute_quota_arn,
        }

    @builtins.property
    def compute_quota_arn(self) -> builtins.str:
        '''The ComputeQuotaArn of the ComputeQuota resource.'''
        result = self._values.get("compute_quota_arn")
        assert result is not None, "Required property 'compute_quota_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ComputeQuotaReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ContextReference",
    jsii_struct_bases=[],
    name_mapping={"context_arn": "contextArn"},
)
class ContextReference:
    def __init__(self, *, context_arn: builtins.str) -> None:
        '''A reference to a Context resource.

        :param context_arn: The Arn of the Context resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            context_reference = interfaces_sagemaker.ContextReference(
                context_arn="contextArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cb92cf08b24d2b5e55c2211eaf037a29df595b24959f17b24ac8eec879f7504e)
            check_type(argname="argument context_arn", value=context_arn, expected_type=type_hints["context_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "context_arn": context_arn,
        }

    @builtins.property
    def context_arn(self) -> builtins.str:
        '''The Arn of the Context resource.'''
        result = self._values.get("context_arn")
        assert result is not None, "Required property 'context_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ContextReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.DataQualityJobDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={"job_definition_arn": "jobDefinitionArn"},
)
class DataQualityJobDefinitionReference:
    def __init__(self, *, job_definition_arn: builtins.str) -> None:
        '''A reference to a DataQualityJobDefinition resource.

        :param job_definition_arn: The JobDefinitionArn of the DataQualityJobDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            data_quality_job_definition_reference = interfaces_sagemaker.DataQualityJobDefinitionReference(
                job_definition_arn="jobDefinitionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5b50ea0229d7c5b363f40e378afed722f72bc9584c588e33961e55a8acd85a7d)
            check_type(argname="argument job_definition_arn", value=job_definition_arn, expected_type=type_hints["job_definition_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "job_definition_arn": job_definition_arn,
        }

    @builtins.property
    def job_definition_arn(self) -> builtins.str:
        '''The JobDefinitionArn of the DataQualityJobDefinition resource.'''
        result = self._values.get("job_definition_arn")
        assert result is not None, "Required property 'job_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DataQualityJobDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.DeviceFleetReference",
    jsii_struct_bases=[],
    name_mapping={"device_fleet_name": "deviceFleetName"},
)
class DeviceFleetReference:
    def __init__(self, *, device_fleet_name: builtins.str) -> None:
        '''A reference to a DeviceFleet resource.

        :param device_fleet_name: The DeviceFleetName of the DeviceFleet resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            device_fleet_reference = interfaces_sagemaker.DeviceFleetReference(
                device_fleet_name="deviceFleetName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1b9a733d992a034e2946905dc4f6aea8cb11d66ab8a69578e5ec6f5ac02a78c1)
            check_type(argname="argument device_fleet_name", value=device_fleet_name, expected_type=type_hints["device_fleet_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "device_fleet_name": device_fleet_name,
        }

    @builtins.property
    def device_fleet_name(self) -> builtins.str:
        '''The DeviceFleetName of the DeviceFleet resource.'''
        result = self._values.get("device_fleet_name")
        assert result is not None, "Required property 'device_fleet_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeviceFleetReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.DeviceReference",
    jsii_struct_bases=[],
    name_mapping={"device_fleet_name": "deviceFleetName"},
)
class DeviceReference:
    def __init__(self, *, device_fleet_name: builtins.str) -> None:
        '''A reference to a Device resource.

        :param device_fleet_name: The DeviceFleetName of the Device resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            device_reference = interfaces_sagemaker.DeviceReference(
                device_fleet_name="deviceFleetName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5e91123dc160df144def6083969becc0cfa03100ce49a86dbd47dbc531c40dc4)
            check_type(argname="argument device_fleet_name", value=device_fleet_name, expected_type=type_hints["device_fleet_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "device_fleet_name": device_fleet_name,
        }

    @builtins.property
    def device_fleet_name(self) -> builtins.str:
        '''The DeviceFleetName of the Device resource.'''
        result = self._values.get("device_fleet_name")
        assert result is not None, "Required property 'device_fleet_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeviceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.DomainReference",
    jsii_struct_bases=[],
    name_mapping={"domain_arn": "domainArn", "domain_id": "domainId"},
)
class DomainReference:
    def __init__(self, *, domain_arn: builtins.str, domain_id: builtins.str) -> None:
        '''A reference to a Domain resource.

        :param domain_arn: The ARN of the Domain resource.
        :param domain_id: The DomainId of the Domain resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            domain_reference = interfaces_sagemaker.DomainReference(
                domain_arn="domainArn",
                domain_id="domainId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3b051cfa5b56c2c44861ce067c6e3e2b5ff6bc49d74d2a599515c501b0884167)
            check_type(argname="argument domain_arn", value=domain_arn, expected_type=type_hints["domain_arn"])
            check_type(argname="argument domain_id", value=domain_id, expected_type=type_hints["domain_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_arn": domain_arn,
            "domain_id": domain_id,
        }

    @builtins.property
    def domain_arn(self) -> builtins.str:
        '''The ARN of the Domain resource.'''
        result = self._values.get("domain_arn")
        assert result is not None, "Required property 'domain_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def domain_id(self) -> builtins.str:
        '''The DomainId of the Domain resource.'''
        result = self._values.get("domain_id")
        assert result is not None, "Required property 'domain_id' is missing"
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
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.EndpointConfigReference",
    jsii_struct_bases=[],
    name_mapping={"endpoint_config_arn": "endpointConfigArn"},
)
class EndpointConfigReference:
    def __init__(self, *, endpoint_config_arn: builtins.str) -> None:
        '''A reference to a EndpointConfig resource.

        :param endpoint_config_arn: The EndpointConfigArn of the EndpointConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            endpoint_config_reference = interfaces_sagemaker.EndpointConfigReference(
                endpoint_config_arn="endpointConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__671b59e91ff91baea0cef8d7d45d4100318e43b4ba27225394b64570ce952f45)
            check_type(argname="argument endpoint_config_arn", value=endpoint_config_arn, expected_type=type_hints["endpoint_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "endpoint_config_arn": endpoint_config_arn,
        }

    @builtins.property
    def endpoint_config_arn(self) -> builtins.str:
        '''The EndpointConfigArn of the EndpointConfig resource.'''
        result = self._values.get("endpoint_config_arn")
        assert result is not None, "Required property 'endpoint_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EndpointConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.EndpointPolicyReference",
    jsii_struct_bases=[],
    name_mapping={"endpoint_arn": "endpointArn"},
)
class EndpointPolicyReference:
    def __init__(self, *, endpoint_arn: builtins.str) -> None:
        '''A reference to a EndpointPolicy resource.

        :param endpoint_arn: The EndpointArn of the EndpointPolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            endpoint_policy_reference = interfaces_sagemaker.EndpointPolicyReference(
                endpoint_arn="endpointArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3b487845e1547e960477cb3142a118112129221e85fc562a7f30c1f6dae75d21)
            check_type(argname="argument endpoint_arn", value=endpoint_arn, expected_type=type_hints["endpoint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "endpoint_arn": endpoint_arn,
        }

    @builtins.property
    def endpoint_arn(self) -> builtins.str:
        '''The EndpointArn of the EndpointPolicy resource.'''
        result = self._values.get("endpoint_arn")
        assert result is not None, "Required property 'endpoint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EndpointPolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.EndpointReference",
    jsii_struct_bases=[],
    name_mapping={"endpoint_arn": "endpointArn"},
)
class EndpointReference:
    def __init__(self, *, endpoint_arn: builtins.str) -> None:
        '''A reference to a Endpoint resource.

        :param endpoint_arn: The EndpointArn of the Endpoint resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            endpoint_reference = interfaces_sagemaker.EndpointReference(
                endpoint_arn="endpointArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ba07aa533865a76289f1b8ba76c2ae9b68760c1195553f601d11a7addf968c43)
            check_type(argname="argument endpoint_arn", value=endpoint_arn, expected_type=type_hints["endpoint_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "endpoint_arn": endpoint_arn,
        }

    @builtins.property
    def endpoint_arn(self) -> builtins.str:
        '''The EndpointArn of the Endpoint resource.'''
        result = self._values.get("endpoint_arn")
        assert result is not None, "Required property 'endpoint_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EndpointReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ExperimentReference",
    jsii_struct_bases=[],
    name_mapping={"experiment_arn": "experimentArn"},
)
class ExperimentReference:
    def __init__(self, *, experiment_arn: builtins.str) -> None:
        '''A reference to a Experiment resource.

        :param experiment_arn: The Arn of the Experiment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            experiment_reference = interfaces_sagemaker.ExperimentReference(
                experiment_arn="experimentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__256efcb9f83b9813d98e0ac9f37d4a26ab51923159b4527ed006e688df3ade1a)
            check_type(argname="argument experiment_arn", value=experiment_arn, expected_type=type_hints["experiment_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "experiment_arn": experiment_arn,
        }

    @builtins.property
    def experiment_arn(self) -> builtins.str:
        '''The Arn of the Experiment resource.'''
        result = self._values.get("experiment_arn")
        assert result is not None, "Required property 'experiment_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExperimentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ExperimentTrialComponentReference",
    jsii_struct_bases=[],
    name_mapping={
        "experiment_trial_component_arn": "experimentTrialComponentArn",
        "experiment_trial_component_id": "experimentTrialComponentId",
    },
)
class ExperimentTrialComponentReference:
    def __init__(
        self,
        *,
        experiment_trial_component_arn: builtins.str,
        experiment_trial_component_id: builtins.str,
    ) -> None:
        '''A reference to a ExperimentTrialComponent resource.

        :param experiment_trial_component_arn: The ARN of the ExperimentTrialComponent resource.
        :param experiment_trial_component_id: The Id of the ExperimentTrialComponent resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            experiment_trial_component_reference = interfaces_sagemaker.ExperimentTrialComponentReference(
                experiment_trial_component_arn="experimentTrialComponentArn",
                experiment_trial_component_id="experimentTrialComponentId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1de4d9e2671da84ed4d2a29d5e17d17850701d1e2df8869490bb63c9469dd428)
            check_type(argname="argument experiment_trial_component_arn", value=experiment_trial_component_arn, expected_type=type_hints["experiment_trial_component_arn"])
            check_type(argname="argument experiment_trial_component_id", value=experiment_trial_component_id, expected_type=type_hints["experiment_trial_component_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "experiment_trial_component_arn": experiment_trial_component_arn,
            "experiment_trial_component_id": experiment_trial_component_id,
        }

    @builtins.property
    def experiment_trial_component_arn(self) -> builtins.str:
        '''The ARN of the ExperimentTrialComponent resource.'''
        result = self._values.get("experiment_trial_component_arn")
        assert result is not None, "Required property 'experiment_trial_component_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def experiment_trial_component_id(self) -> builtins.str:
        '''The Id of the ExperimentTrialComponent resource.'''
        result = self._values.get("experiment_trial_component_id")
        assert result is not None, "Required property 'experiment_trial_component_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExperimentTrialComponentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ExtensionReference",
    jsii_struct_bases=[],
    name_mapping={"extension_arn": "extensionArn"},
)
class ExtensionReference:
    def __init__(self, *, extension_arn: builtins.str) -> None:
        '''A reference to a Extension resource.

        :param extension_arn: The ExtensionArn of the Extension resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            extension_reference = interfaces_sagemaker.ExtensionReference(
                extension_arn="extensionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__64da1f5f95fb5ea4156410799425ddf763d631639970df28cba7456c6790227d)
            check_type(argname="argument extension_arn", value=extension_arn, expected_type=type_hints["extension_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "extension_arn": extension_arn,
        }

    @builtins.property
    def extension_arn(self) -> builtins.str:
        '''The ExtensionArn of the Extension resource.'''
        result = self._values.get("extension_arn")
        assert result is not None, "Required property 'extension_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExtensionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.FeatureGroupReference",
    jsii_struct_bases=[],
    name_mapping={"feature_group_name": "featureGroupName"},
)
class FeatureGroupReference:
    def __init__(self, *, feature_group_name: builtins.str) -> None:
        '''A reference to a FeatureGroup resource.

        :param feature_group_name: The FeatureGroupName of the FeatureGroup resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            feature_group_reference = interfaces_sagemaker.FeatureGroupReference(
                feature_group_name="featureGroupName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0043c65a11b7af9fa8bd64a420c0be15fb3226e8c86d9153a34ccb0e0c57f82b)
            check_type(argname="argument feature_group_name", value=feature_group_name, expected_type=type_hints["feature_group_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "feature_group_name": feature_group_name,
        }

    @builtins.property
    def feature_group_name(self) -> builtins.str:
        '''The FeatureGroupName of the FeatureGroup resource.'''
        result = self._values.get("feature_group_name")
        assert result is not None, "Required property 'feature_group_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "FeatureGroupReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.HubReference",
    jsii_struct_bases=[],
    name_mapping={"hub_arn": "hubArn"},
)
class HubReference:
    def __init__(self, *, hub_arn: builtins.str) -> None:
        '''A reference to a Hub resource.

        :param hub_arn: The HubArn of the Hub resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            hub_reference = interfaces_sagemaker.HubReference(
                hub_arn="hubArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__54396bda75ad052f3237ac91e93f089c9a84a4350482834c7d7bbf6f22c59821)
            check_type(argname="argument hub_arn", value=hub_arn, expected_type=type_hints["hub_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "hub_arn": hub_arn,
        }

    @builtins.property
    def hub_arn(self) -> builtins.str:
        '''The HubArn of the Hub resource.'''
        result = self._values.get("hub_arn")
        assert result is not None, "Required property 'hub_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HubReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.HumanTaskUiReference",
    jsii_struct_bases=[],
    name_mapping={"human_task_ui_arn": "humanTaskUiArn"},
)
class HumanTaskUiReference:
    def __init__(self, *, human_task_ui_arn: builtins.str) -> None:
        '''A reference to a HumanTaskUi resource.

        :param human_task_ui_arn: The HumanTaskUiArn of the HumanTaskUi resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            human_task_ui_reference = interfaces_sagemaker.HumanTaskUiReference(
                human_task_ui_arn="humanTaskUiArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__72b2c4ab538146c5e0fc04aef7f7c87cdea3e3d76931f40bc6d930a6fd9e8cd3)
            check_type(argname="argument human_task_ui_arn", value=human_task_ui_arn, expected_type=type_hints["human_task_ui_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "human_task_ui_arn": human_task_ui_arn,
        }

    @builtins.property
    def human_task_ui_arn(self) -> builtins.str:
        '''The HumanTaskUiArn of the HumanTaskUi resource.'''
        result = self._values.get("human_task_ui_arn")
        assert result is not None, "Required property 'human_task_ui_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HumanTaskUiReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IAIWorkloadConfigRef")
class IAIWorkloadConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AIWorkloadConfig.'''

    @builtins.property
    @jsii.member(jsii_name="aiWorkloadConfigRef")
    def ai_workload_config_ref(self) -> "AIWorkloadConfigReference":
        '''A reference to a AIWorkloadConfig resource.'''
        ...


class _IAIWorkloadConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AIWorkloadConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IAIWorkloadConfigRef"

    @builtins.property
    @jsii.member(jsii_name="aiWorkloadConfigRef")
    def ai_workload_config_ref(self) -> "AIWorkloadConfigReference":
        '''A reference to a AIWorkloadConfig resource.'''
        return typing.cast("AIWorkloadConfigReference", jsii.get(self, "aiWorkloadConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAIWorkloadConfigRef).__jsii_proxy_class__ = lambda : _IAIWorkloadConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IActionRef")
class IActionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Action.'''

    @builtins.property
    @jsii.member(jsii_name="actionRef")
    def action_ref(self) -> "ActionReference":
        '''A reference to a Action resource.'''
        ...


class _IActionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Action.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IActionRef"

    @builtins.property
    @jsii.member(jsii_name="actionRef")
    def action_ref(self) -> "ActionReference":
        '''A reference to a Action resource.'''
        return typing.cast("ActionReference", jsii.get(self, "actionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IActionRef).__jsii_proxy_class__ = lambda : _IActionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IAlgorithmRef")
class IAlgorithmRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Algorithm.'''

    @builtins.property
    @jsii.member(jsii_name="algorithmRef")
    def algorithm_ref(self) -> "AlgorithmReference":
        '''A reference to a Algorithm resource.'''
        ...


class _IAlgorithmRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Algorithm.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IAlgorithmRef"

    @builtins.property
    @jsii.member(jsii_name="algorithmRef")
    def algorithm_ref(self) -> "AlgorithmReference":
        '''A reference to a Algorithm resource.'''
        return typing.cast("AlgorithmReference", jsii.get(self, "algorithmRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAlgorithmRef).__jsii_proxy_class__ = lambda : _IAlgorithmRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IAppImageConfigRef")
class IAppImageConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a AppImageConfig.'''

    @builtins.property
    @jsii.member(jsii_name="appImageConfigRef")
    def app_image_config_ref(self) -> "AppImageConfigReference":
        '''A reference to a AppImageConfig resource.'''
        ...


class _IAppImageConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a AppImageConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IAppImageConfigRef"

    @builtins.property
    @jsii.member(jsii_name="appImageConfigRef")
    def app_image_config_ref(self) -> "AppImageConfigReference":
        '''A reference to a AppImageConfig resource.'''
        return typing.cast("AppImageConfigReference", jsii.get(self, "appImageConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAppImageConfigRef).__jsii_proxy_class__ = lambda : _IAppImageConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IAppRef")
class IAppRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a App.'''

    @builtins.property
    @jsii.member(jsii_name="appRef")
    def app_ref(self) -> "AppReference":
        '''A reference to a App resource.'''
        ...


class _IAppRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a App.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IAppRef"

    @builtins.property
    @jsii.member(jsii_name="appRef")
    def app_ref(self) -> "AppReference":
        '''A reference to a App resource.'''
        return typing.cast("AppReference", jsii.get(self, "appRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IAppRef).__jsii_proxy_class__ = lambda : _IAppRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IArtifactRef")
class IArtifactRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Artifact.'''

    @builtins.property
    @jsii.member(jsii_name="artifactRef")
    def artifact_ref(self) -> "ArtifactReference":
        '''A reference to a Artifact resource.'''
        ...


class _IArtifactRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Artifact.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IArtifactRef"

    @builtins.property
    @jsii.member(jsii_name="artifactRef")
    def artifact_ref(self) -> "ArtifactReference":
        '''A reference to a Artifact resource.'''
        return typing.cast("ArtifactReference", jsii.get(self, "artifactRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IArtifactRef).__jsii_proxy_class__ = lambda : _IArtifactRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IClusterRef")
class IClusterRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Cluster.'''

    @builtins.property
    @jsii.member(jsii_name="clusterRef")
    def cluster_ref(self) -> "ClusterReference":
        '''A reference to a Cluster resource.'''
        ...


class _IClusterRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Cluster.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IClusterRef"

    @builtins.property
    @jsii.member(jsii_name="clusterRef")
    def cluster_ref(self) -> "ClusterReference":
        '''A reference to a Cluster resource.'''
        return typing.cast("ClusterReference", jsii.get(self, "clusterRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IClusterRef).__jsii_proxy_class__ = lambda : _IClusterRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IClusterSchedulerConfigRef"
)
class IClusterSchedulerConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ClusterSchedulerConfig.'''

    @builtins.property
    @jsii.member(jsii_name="clusterSchedulerConfigRef")
    def cluster_scheduler_config_ref(self) -> "ClusterSchedulerConfigReference":
        '''A reference to a ClusterSchedulerConfig resource.'''
        ...


class _IClusterSchedulerConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ClusterSchedulerConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IClusterSchedulerConfigRef"

    @builtins.property
    @jsii.member(jsii_name="clusterSchedulerConfigRef")
    def cluster_scheduler_config_ref(self) -> "ClusterSchedulerConfigReference":
        '''A reference to a ClusterSchedulerConfig resource.'''
        return typing.cast("ClusterSchedulerConfigReference", jsii.get(self, "clusterSchedulerConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IClusterSchedulerConfigRef).__jsii_proxy_class__ = lambda : _IClusterSchedulerConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ICodeRepositoryRef")
class ICodeRepositoryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a CodeRepository.'''

    @builtins.property
    @jsii.member(jsii_name="codeRepositoryRef")
    def code_repository_ref(self) -> "CodeRepositoryReference":
        '''A reference to a CodeRepository resource.'''
        ...


class _ICodeRepositoryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a CodeRepository.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.ICodeRepositoryRef"

    @builtins.property
    @jsii.member(jsii_name="codeRepositoryRef")
    def code_repository_ref(self) -> "CodeRepositoryReference":
        '''A reference to a CodeRepository resource.'''
        return typing.cast("CodeRepositoryReference", jsii.get(self, "codeRepositoryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ICodeRepositoryRef).__jsii_proxy_class__ = lambda : _ICodeRepositoryRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IComputeQuotaRef")
class IComputeQuotaRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ComputeQuota.'''

    @builtins.property
    @jsii.member(jsii_name="computeQuotaRef")
    def compute_quota_ref(self) -> "ComputeQuotaReference":
        '''A reference to a ComputeQuota resource.'''
        ...


class _IComputeQuotaRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ComputeQuota.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IComputeQuotaRef"

    @builtins.property
    @jsii.member(jsii_name="computeQuotaRef")
    def compute_quota_ref(self) -> "ComputeQuotaReference":
        '''A reference to a ComputeQuota resource.'''
        return typing.cast("ComputeQuotaReference", jsii.get(self, "computeQuotaRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IComputeQuotaRef).__jsii_proxy_class__ = lambda : _IComputeQuotaRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IContextRef")
class IContextRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Context.'''

    @builtins.property
    @jsii.member(jsii_name="contextRef")
    def context_ref(self) -> "ContextReference":
        '''A reference to a Context resource.'''
        ...


class _IContextRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Context.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IContextRef"

    @builtins.property
    @jsii.member(jsii_name="contextRef")
    def context_ref(self) -> "ContextReference":
        '''A reference to a Context resource.'''
        return typing.cast("ContextReference", jsii.get(self, "contextRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IContextRef).__jsii_proxy_class__ = lambda : _IContextRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IDataQualityJobDefinitionRef"
)
class IDataQualityJobDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DataQualityJobDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="dataQualityJobDefinitionRef")
    def data_quality_job_definition_ref(self) -> "DataQualityJobDefinitionReference":
        '''A reference to a DataQualityJobDefinition resource.'''
        ...


class _IDataQualityJobDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DataQualityJobDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IDataQualityJobDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="dataQualityJobDefinitionRef")
    def data_quality_job_definition_ref(self) -> "DataQualityJobDefinitionReference":
        '''A reference to a DataQualityJobDefinition resource.'''
        return typing.cast("DataQualityJobDefinitionReference", jsii.get(self, "dataQualityJobDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDataQualityJobDefinitionRef).__jsii_proxy_class__ = lambda : _IDataQualityJobDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IDeviceFleetRef")
class IDeviceFleetRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DeviceFleet.'''

    @builtins.property
    @jsii.member(jsii_name="deviceFleetRef")
    def device_fleet_ref(self) -> "DeviceFleetReference":
        '''A reference to a DeviceFleet resource.'''
        ...


class _IDeviceFleetRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DeviceFleet.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IDeviceFleetRef"

    @builtins.property
    @jsii.member(jsii_name="deviceFleetRef")
    def device_fleet_ref(self) -> "DeviceFleetReference":
        '''A reference to a DeviceFleet resource.'''
        return typing.cast("DeviceFleetReference", jsii.get(self, "deviceFleetRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeviceFleetRef).__jsii_proxy_class__ = lambda : _IDeviceFleetRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IDeviceRef")
class IDeviceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Device.'''

    @builtins.property
    @jsii.member(jsii_name="deviceRef")
    def device_ref(self) -> "DeviceReference":
        '''A reference to a Device resource.'''
        ...


class _IDeviceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Device.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IDeviceRef"

    @builtins.property
    @jsii.member(jsii_name="deviceRef")
    def device_ref(self) -> "DeviceReference":
        '''A reference to a Device resource.'''
        return typing.cast("DeviceReference", jsii.get(self, "deviceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeviceRef).__jsii_proxy_class__ = lambda : _IDeviceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IDomainRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IDomainRef"

    @builtins.property
    @jsii.member(jsii_name="domainRef")
    def domain_ref(self) -> "DomainReference":
        '''A reference to a Domain resource.'''
        return typing.cast("DomainReference", jsii.get(self, "domainRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDomainRef).__jsii_proxy_class__ = lambda : _IDomainRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IEndpointConfigRef")
class IEndpointConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EndpointConfig.'''

    @builtins.property
    @jsii.member(jsii_name="endpointConfigRef")
    def endpoint_config_ref(self) -> "EndpointConfigReference":
        '''A reference to a EndpointConfig resource.'''
        ...


class _IEndpointConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EndpointConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IEndpointConfigRef"

    @builtins.property
    @jsii.member(jsii_name="endpointConfigRef")
    def endpoint_config_ref(self) -> "EndpointConfigReference":
        '''A reference to a EndpointConfig resource.'''
        return typing.cast("EndpointConfigReference", jsii.get(self, "endpointConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEndpointConfigRef).__jsii_proxy_class__ = lambda : _IEndpointConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IEndpointPolicyRef")
class IEndpointPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a EndpointPolicy.'''

    @builtins.property
    @jsii.member(jsii_name="endpointPolicyRef")
    def endpoint_policy_ref(self) -> "EndpointPolicyReference":
        '''A reference to a EndpointPolicy resource.'''
        ...


class _IEndpointPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a EndpointPolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IEndpointPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="endpointPolicyRef")
    def endpoint_policy_ref(self) -> "EndpointPolicyReference":
        '''A reference to a EndpointPolicy resource.'''
        return typing.cast("EndpointPolicyReference", jsii.get(self, "endpointPolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEndpointPolicyRef).__jsii_proxy_class__ = lambda : _IEndpointPolicyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IEndpointRef")
class IEndpointRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Endpoint.'''

    @builtins.property
    @jsii.member(jsii_name="endpointRef")
    def endpoint_ref(self) -> "EndpointReference":
        '''A reference to a Endpoint resource.'''
        ...


class _IEndpointRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Endpoint.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IEndpointRef"

    @builtins.property
    @jsii.member(jsii_name="endpointRef")
    def endpoint_ref(self) -> "EndpointReference":
        '''A reference to a Endpoint resource.'''
        return typing.cast("EndpointReference", jsii.get(self, "endpointRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEndpointRef).__jsii_proxy_class__ = lambda : _IEndpointRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IExperimentRef")
class IExperimentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Experiment.'''

    @builtins.property
    @jsii.member(jsii_name="experimentRef")
    def experiment_ref(self) -> "ExperimentReference":
        '''A reference to a Experiment resource.'''
        ...


class _IExperimentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Experiment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IExperimentRef"

    @builtins.property
    @jsii.member(jsii_name="experimentRef")
    def experiment_ref(self) -> "ExperimentReference":
        '''A reference to a Experiment resource.'''
        return typing.cast("ExperimentReference", jsii.get(self, "experimentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExperimentRef).__jsii_proxy_class__ = lambda : _IExperimentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IExperimentTrialComponentRef"
)
class IExperimentTrialComponentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ExperimentTrialComponent.'''

    @builtins.property
    @jsii.member(jsii_name="experimentTrialComponentRef")
    def experiment_trial_component_ref(self) -> "ExperimentTrialComponentReference":
        '''A reference to a ExperimentTrialComponent resource.'''
        ...


class _IExperimentTrialComponentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ExperimentTrialComponent.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IExperimentTrialComponentRef"

    @builtins.property
    @jsii.member(jsii_name="experimentTrialComponentRef")
    def experiment_trial_component_ref(self) -> "ExperimentTrialComponentReference":
        '''A reference to a ExperimentTrialComponent resource.'''
        return typing.cast("ExperimentTrialComponentReference", jsii.get(self, "experimentTrialComponentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExperimentTrialComponentRef).__jsii_proxy_class__ = lambda : _IExperimentTrialComponentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IExtensionRef")
class IExtensionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Extension.'''

    @builtins.property
    @jsii.member(jsii_name="extensionRef")
    def extension_ref(self) -> "ExtensionReference":
        '''A reference to a Extension resource.'''
        ...


class _IExtensionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Extension.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IExtensionRef"

    @builtins.property
    @jsii.member(jsii_name="extensionRef")
    def extension_ref(self) -> "ExtensionReference":
        '''A reference to a Extension resource.'''
        return typing.cast("ExtensionReference", jsii.get(self, "extensionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExtensionRef).__jsii_proxy_class__ = lambda : _IExtensionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IFeatureGroupRef")
class IFeatureGroupRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a FeatureGroup.'''

    @builtins.property
    @jsii.member(jsii_name="featureGroupRef")
    def feature_group_ref(self) -> "FeatureGroupReference":
        '''A reference to a FeatureGroup resource.'''
        ...


class _IFeatureGroupRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a FeatureGroup.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IFeatureGroupRef"

    @builtins.property
    @jsii.member(jsii_name="featureGroupRef")
    def feature_group_ref(self) -> "FeatureGroupReference":
        '''A reference to a FeatureGroup resource.'''
        return typing.cast("FeatureGroupReference", jsii.get(self, "featureGroupRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IFeatureGroupRef).__jsii_proxy_class__ = lambda : _IFeatureGroupRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IHubRef")
class IHubRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Hub.'''

    @builtins.property
    @jsii.member(jsii_name="hubRef")
    def hub_ref(self) -> "HubReference":
        '''A reference to a Hub resource.'''
        ...


class _IHubRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Hub.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IHubRef"

    @builtins.property
    @jsii.member(jsii_name="hubRef")
    def hub_ref(self) -> "HubReference":
        '''A reference to a Hub resource.'''
        return typing.cast("HubReference", jsii.get(self, "hubRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHubRef).__jsii_proxy_class__ = lambda : _IHubRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IHumanTaskUiRef")
class IHumanTaskUiRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a HumanTaskUi.'''

    @builtins.property
    @jsii.member(jsii_name="humanTaskUiRef")
    def human_task_ui_ref(self) -> "HumanTaskUiReference":
        '''A reference to a HumanTaskUi resource.'''
        ...


class _IHumanTaskUiRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a HumanTaskUi.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IHumanTaskUiRef"

    @builtins.property
    @jsii.member(jsii_name="humanTaskUiRef")
    def human_task_ui_ref(self) -> "HumanTaskUiReference":
        '''A reference to a HumanTaskUi resource.'''
        return typing.cast("HumanTaskUiReference", jsii.get(self, "humanTaskUiRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHumanTaskUiRef).__jsii_proxy_class__ = lambda : _IHumanTaskUiRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IImageRef")
class IImageRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Image.'''

    @builtins.property
    @jsii.member(jsii_name="imageRef")
    def image_ref(self) -> "ImageReference":
        '''A reference to a Image resource.'''
        ...


class _IImageRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Image.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IImageRef"

    @builtins.property
    @jsii.member(jsii_name="imageRef")
    def image_ref(self) -> "ImageReference":
        '''A reference to a Image resource.'''
        return typing.cast("ImageReference", jsii.get(self, "imageRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IImageRef).__jsii_proxy_class__ = lambda : _IImageRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IImageVersionRef")
class IImageVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ImageVersion.'''

    @builtins.property
    @jsii.member(jsii_name="imageVersionRef")
    def image_version_ref(self) -> "ImageVersionReference":
        '''A reference to a ImageVersion resource.'''
        ...


class _IImageVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ImageVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IImageVersionRef"

    @builtins.property
    @jsii.member(jsii_name="imageVersionRef")
    def image_version_ref(self) -> "ImageVersionReference":
        '''A reference to a ImageVersion resource.'''
        return typing.cast("ImageVersionReference", jsii.get(self, "imageVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IImageVersionRef).__jsii_proxy_class__ = lambda : _IImageVersionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IInferenceComponentRef"
)
class IInferenceComponentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InferenceComponent.'''

    @builtins.property
    @jsii.member(jsii_name="inferenceComponentRef")
    def inference_component_ref(self) -> "InferenceComponentReference":
        '''A reference to a InferenceComponent resource.'''
        ...


class _IInferenceComponentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InferenceComponent.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IInferenceComponentRef"

    @builtins.property
    @jsii.member(jsii_name="inferenceComponentRef")
    def inference_component_ref(self) -> "InferenceComponentReference":
        '''A reference to a InferenceComponent resource.'''
        return typing.cast("InferenceComponentReference", jsii.get(self, "inferenceComponentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInferenceComponentRef).__jsii_proxy_class__ = lambda : _IInferenceComponentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IInferenceExperimentRef"
)
class IInferenceExperimentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InferenceExperiment.'''

    @builtins.property
    @jsii.member(jsii_name="inferenceExperimentRef")
    def inference_experiment_ref(self) -> "InferenceExperimentReference":
        '''A reference to a InferenceExperiment resource.'''
        ...


class _IInferenceExperimentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InferenceExperiment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IInferenceExperimentRef"

    @builtins.property
    @jsii.member(jsii_name="inferenceExperimentRef")
    def inference_experiment_ref(self) -> "InferenceExperimentReference":
        '''A reference to a InferenceExperiment resource.'''
        return typing.cast("InferenceExperimentReference", jsii.get(self, "inferenceExperimentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInferenceExperimentRef).__jsii_proxy_class__ = lambda : _IInferenceExperimentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IInferenceRouterRef")
class IInferenceRouterRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a InferenceRouter.'''

    @builtins.property
    @jsii.member(jsii_name="inferenceRouterRef")
    def inference_router_ref(self) -> "InferenceRouterReference":
        '''A reference to a InferenceRouter resource.'''
        ...


class _IInferenceRouterRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a InferenceRouter.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IInferenceRouterRef"

    @builtins.property
    @jsii.member(jsii_name="inferenceRouterRef")
    def inference_router_ref(self) -> "InferenceRouterReference":
        '''A reference to a InferenceRouter resource.'''
        return typing.cast("InferenceRouterReference", jsii.get(self, "inferenceRouterRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IInferenceRouterRef).__jsii_proxy_class__ = lambda : _IInferenceRouterRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IMlflowAppRef")
class IMlflowAppRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MlflowApp.'''

    @builtins.property
    @jsii.member(jsii_name="mlflowAppRef")
    def mlflow_app_ref(self) -> "MlflowAppReference":
        '''A reference to a MlflowApp resource.'''
        ...


class _IMlflowAppRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MlflowApp.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IMlflowAppRef"

    @builtins.property
    @jsii.member(jsii_name="mlflowAppRef")
    def mlflow_app_ref(self) -> "MlflowAppReference":
        '''A reference to a MlflowApp resource.'''
        return typing.cast("MlflowAppReference", jsii.get(self, "mlflowAppRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMlflowAppRef).__jsii_proxy_class__ = lambda : _IMlflowAppRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IMlflowTrackingServerRef"
)
class IMlflowTrackingServerRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MlflowTrackingServer.'''

    @builtins.property
    @jsii.member(jsii_name="mlflowTrackingServerRef")
    def mlflow_tracking_server_ref(self) -> "MlflowTrackingServerReference":
        '''A reference to a MlflowTrackingServer resource.'''
        ...


class _IMlflowTrackingServerRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MlflowTrackingServer.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IMlflowTrackingServerRef"

    @builtins.property
    @jsii.member(jsii_name="mlflowTrackingServerRef")
    def mlflow_tracking_server_ref(self) -> "MlflowTrackingServerReference":
        '''A reference to a MlflowTrackingServer resource.'''
        return typing.cast("MlflowTrackingServerReference", jsii.get(self, "mlflowTrackingServerRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMlflowTrackingServerRef).__jsii_proxy_class__ = lambda : _IMlflowTrackingServerRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelBiasJobDefinitionRef"
)
class IModelBiasJobDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelBiasJobDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="modelBiasJobDefinitionRef")
    def model_bias_job_definition_ref(self) -> "ModelBiasJobDefinitionReference":
        '''A reference to a ModelBiasJobDefinition resource.'''
        ...


class _IModelBiasJobDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelBiasJobDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelBiasJobDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="modelBiasJobDefinitionRef")
    def model_bias_job_definition_ref(self) -> "ModelBiasJobDefinitionReference":
        '''A reference to a ModelBiasJobDefinition resource.'''
        return typing.cast("ModelBiasJobDefinitionReference", jsii.get(self, "modelBiasJobDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelBiasJobDefinitionRef).__jsii_proxy_class__ = lambda : _IModelBiasJobDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelCardRef")
class IModelCardRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelCard.'''

    @builtins.property
    @jsii.member(jsii_name="modelCardRef")
    def model_card_ref(self) -> "ModelCardReference":
        '''A reference to a ModelCard resource.'''
        ...


class _IModelCardRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelCard.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelCardRef"

    @builtins.property
    @jsii.member(jsii_name="modelCardRef")
    def model_card_ref(self) -> "ModelCardReference":
        '''A reference to a ModelCard resource.'''
        return typing.cast("ModelCardReference", jsii.get(self, "modelCardRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelCardRef).__jsii_proxy_class__ = lambda : _IModelCardRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelExplainabilityJobDefinitionRef"
)
class IModelExplainabilityJobDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelExplainabilityJobDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="modelExplainabilityJobDefinitionRef")
    def model_explainability_job_definition_ref(
        self,
    ) -> "ModelExplainabilityJobDefinitionReference":
        '''A reference to a ModelExplainabilityJobDefinition resource.'''
        ...


class _IModelExplainabilityJobDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelExplainabilityJobDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelExplainabilityJobDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="modelExplainabilityJobDefinitionRef")
    def model_explainability_job_definition_ref(
        self,
    ) -> "ModelExplainabilityJobDefinitionReference":
        '''A reference to a ModelExplainabilityJobDefinition resource.'''
        return typing.cast("ModelExplainabilityJobDefinitionReference", jsii.get(self, "modelExplainabilityJobDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelExplainabilityJobDefinitionRef).__jsii_proxy_class__ = lambda : _IModelExplainabilityJobDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelPackageGroupRef")
class IModelPackageGroupRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelPackageGroup.'''

    @builtins.property
    @jsii.member(jsii_name="modelPackageGroupRef")
    def model_package_group_ref(self) -> "ModelPackageGroupReference":
        '''A reference to a ModelPackageGroup resource.'''
        ...


class _IModelPackageGroupRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelPackageGroup.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelPackageGroupRef"

    @builtins.property
    @jsii.member(jsii_name="modelPackageGroupRef")
    def model_package_group_ref(self) -> "ModelPackageGroupReference":
        '''A reference to a ModelPackageGroup resource.'''
        return typing.cast("ModelPackageGroupReference", jsii.get(self, "modelPackageGroupRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelPackageGroupRef).__jsii_proxy_class__ = lambda : _IModelPackageGroupRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelPackageRef")
class IModelPackageRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelPackage.'''

    @builtins.property
    @jsii.member(jsii_name="modelPackageRef")
    def model_package_ref(self) -> "ModelPackageReference":
        '''A reference to a ModelPackage resource.'''
        ...


class _IModelPackageRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelPackage.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelPackageRef"

    @builtins.property
    @jsii.member(jsii_name="modelPackageRef")
    def model_package_ref(self) -> "ModelPackageReference":
        '''A reference to a ModelPackage resource.'''
        return typing.cast("ModelPackageReference", jsii.get(self, "modelPackageRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelPackageRef).__jsii_proxy_class__ = lambda : _IModelPackageRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelQualityJobDefinitionRef"
)
class IModelQualityJobDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ModelQualityJobDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="modelQualityJobDefinitionRef")
    def model_quality_job_definition_ref(self) -> "ModelQualityJobDefinitionReference":
        '''A reference to a ModelQualityJobDefinition resource.'''
        ...


class _IModelQualityJobDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ModelQualityJobDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelQualityJobDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="modelQualityJobDefinitionRef")
    def model_quality_job_definition_ref(self) -> "ModelQualityJobDefinitionReference":
        '''A reference to a ModelQualityJobDefinition resource.'''
        return typing.cast("ModelQualityJobDefinitionReference", jsii.get(self, "modelQualityJobDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelQualityJobDefinitionRef).__jsii_proxy_class__ = lambda : _IModelQualityJobDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IModelRef")
class IModelRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Model.'''

    @builtins.property
    @jsii.member(jsii_name="modelRef")
    def model_ref(self) -> "ModelReference":
        '''A reference to a Model resource.'''
        ...


class _IModelRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Model.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IModelRef"

    @builtins.property
    @jsii.member(jsii_name="modelRef")
    def model_ref(self) -> "ModelReference":
        '''A reference to a Model resource.'''
        return typing.cast("ModelReference", jsii.get(self, "modelRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IModelRef).__jsii_proxy_class__ = lambda : _IModelRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IMonitoringScheduleRef"
)
class IMonitoringScheduleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a MonitoringSchedule.'''

    @builtins.property
    @jsii.member(jsii_name="monitoringScheduleRef")
    def monitoring_schedule_ref(self) -> "MonitoringScheduleReference":
        '''A reference to a MonitoringSchedule resource.'''
        ...


class _IMonitoringScheduleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a MonitoringSchedule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IMonitoringScheduleRef"

    @builtins.property
    @jsii.member(jsii_name="monitoringScheduleRef")
    def monitoring_schedule_ref(self) -> "MonitoringScheduleReference":
        '''A reference to a MonitoringSchedule resource.'''
        return typing.cast("MonitoringScheduleReference", jsii.get(self, "monitoringScheduleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IMonitoringScheduleRef).__jsii_proxy_class__ = lambda : _IMonitoringScheduleRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.INotebookInstanceLifecycleConfigRef"
)
class INotebookInstanceLifecycleConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a NotebookInstanceLifecycleConfig.'''

    @builtins.property
    @jsii.member(jsii_name="notebookInstanceLifecycleConfigRef")
    def notebook_instance_lifecycle_config_ref(
        self,
    ) -> "NotebookInstanceLifecycleConfigReference":
        '''A reference to a NotebookInstanceLifecycleConfig resource.'''
        ...


class _INotebookInstanceLifecycleConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a NotebookInstanceLifecycleConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.INotebookInstanceLifecycleConfigRef"

    @builtins.property
    @jsii.member(jsii_name="notebookInstanceLifecycleConfigRef")
    def notebook_instance_lifecycle_config_ref(
        self,
    ) -> "NotebookInstanceLifecycleConfigReference":
        '''A reference to a NotebookInstanceLifecycleConfig resource.'''
        return typing.cast("NotebookInstanceLifecycleConfigReference", jsii.get(self, "notebookInstanceLifecycleConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INotebookInstanceLifecycleConfigRef).__jsii_proxy_class__ = lambda : _INotebookInstanceLifecycleConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.INotebookInstanceRef")
class INotebookInstanceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a NotebookInstance.'''

    @builtins.property
    @jsii.member(jsii_name="notebookInstanceRef")
    def notebook_instance_ref(self) -> "NotebookInstanceReference":
        '''A reference to a NotebookInstance resource.'''
        ...


class _INotebookInstanceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a NotebookInstance.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.INotebookInstanceRef"

    @builtins.property
    @jsii.member(jsii_name="notebookInstanceRef")
    def notebook_instance_ref(self) -> "NotebookInstanceReference":
        '''A reference to a NotebookInstance resource.'''
        return typing.cast("NotebookInstanceReference", jsii.get(self, "notebookInstanceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, INotebookInstanceRef).__jsii_proxy_class__ = lambda : _INotebookInstanceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IPartnerAppRef")
class IPartnerAppRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PartnerApp.'''

    @builtins.property
    @jsii.member(jsii_name="partnerAppRef")
    def partner_app_ref(self) -> "PartnerAppReference":
        '''A reference to a PartnerApp resource.'''
        ...


class _IPartnerAppRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PartnerApp.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IPartnerAppRef"

    @builtins.property
    @jsii.member(jsii_name="partnerAppRef")
    def partner_app_ref(self) -> "PartnerAppReference":
        '''A reference to a PartnerApp resource.'''
        return typing.cast("PartnerAppReference", jsii.get(self, "partnerAppRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPartnerAppRef).__jsii_proxy_class__ = lambda : _IPartnerAppRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IPipelineRef")
class IPipelineRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Pipeline.'''

    @builtins.property
    @jsii.member(jsii_name="pipelineRef")
    def pipeline_ref(self) -> "PipelineReference":
        '''A reference to a Pipeline resource.'''
        ...


class _IPipelineRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Pipeline.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IPipelineRef"

    @builtins.property
    @jsii.member(jsii_name="pipelineRef")
    def pipeline_ref(self) -> "PipelineReference":
        '''A reference to a Pipeline resource.'''
        return typing.cast("PipelineReference", jsii.get(self, "pipelineRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPipelineRef).__jsii_proxy_class__ = lambda : _IPipelineRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IProcessingJobRef")
class IProcessingJobRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ProcessingJob.'''

    @builtins.property
    @jsii.member(jsii_name="processingJobRef")
    def processing_job_ref(self) -> "ProcessingJobReference":
        '''A reference to a ProcessingJob resource.'''
        ...


class _IProcessingJobRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ProcessingJob.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IProcessingJobRef"

    @builtins.property
    @jsii.member(jsii_name="processingJobRef")
    def processing_job_ref(self) -> "ProcessingJobReference":
        '''A reference to a ProcessingJob resource.'''
        return typing.cast("ProcessingJobReference", jsii.get(self, "processingJobRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProcessingJobRef).__jsii_proxy_class__ = lambda : _IProcessingJobRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IProjectRef")
class IProjectRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Project.'''

    @builtins.property
    @jsii.member(jsii_name="projectRef")
    def project_ref(self) -> "ProjectReference":
        '''A reference to a Project resource.'''
        ...


class _IProjectRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Project.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IProjectRef"

    @builtins.property
    @jsii.member(jsii_name="projectRef")
    def project_ref(self) -> "ProjectReference":
        '''A reference to a Project resource.'''
        return typing.cast("ProjectReference", jsii.get(self, "projectRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IProjectRef).__jsii_proxy_class__ = lambda : _IProjectRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ISpaceRef")
class ISpaceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Space.'''

    @builtins.property
    @jsii.member(jsii_name="spaceRef")
    def space_ref(self) -> "SpaceReference":
        '''A reference to a Space resource.'''
        ...


class _ISpaceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Space.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.ISpaceRef"

    @builtins.property
    @jsii.member(jsii_name="spaceRef")
    def space_ref(self) -> "SpaceReference":
        '''A reference to a Space resource.'''
        return typing.cast("SpaceReference", jsii.get(self, "spaceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISpaceRef).__jsii_proxy_class__ = lambda : _ISpaceRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IStudioLifecycleConfigRef"
)
class IStudioLifecycleConfigRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a StudioLifecycleConfig.'''

    @builtins.property
    @jsii.member(jsii_name="studioLifecycleConfigRef")
    def studio_lifecycle_config_ref(self) -> "StudioLifecycleConfigReference":
        '''A reference to a StudioLifecycleConfig resource.'''
        ...


class _IStudioLifecycleConfigRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a StudioLifecycleConfig.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IStudioLifecycleConfigRef"

    @builtins.property
    @jsii.member(jsii_name="studioLifecycleConfigRef")
    def studio_lifecycle_config_ref(self) -> "StudioLifecycleConfigReference":
        '''A reference to a StudioLifecycleConfig resource.'''
        return typing.cast("StudioLifecycleConfigReference", jsii.get(self, "studioLifecycleConfigRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IStudioLifecycleConfigRef).__jsii_proxy_class__ = lambda : _IStudioLifecycleConfigRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ITrialComponentRef")
class ITrialComponentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a TrialComponent.'''

    @builtins.property
    @jsii.member(jsii_name="trialComponentRef")
    def trial_component_ref(self) -> "TrialComponentReference":
        '''A reference to a TrialComponent resource.'''
        ...


class _ITrialComponentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a TrialComponent.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.ITrialComponentRef"

    @builtins.property
    @jsii.member(jsii_name="trialComponentRef")
    def trial_component_ref(self) -> "TrialComponentReference":
        '''A reference to a TrialComponent resource.'''
        return typing.cast("TrialComponentReference", jsii.get(self, "trialComponentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ITrialComponentRef).__jsii_proxy_class__ = lambda : _ITrialComponentRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IUserProfileRef")
class IUserProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a UserProfile.'''

    @builtins.property
    @jsii.member(jsii_name="userProfileRef")
    def user_profile_ref(self) -> "UserProfileReference":
        '''A reference to a UserProfile resource.'''
        ...


class _IUserProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a UserProfile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IUserProfileRef"

    @builtins.property
    @jsii.member(jsii_name="userProfileRef")
    def user_profile_ref(self) -> "UserProfileReference":
        '''A reference to a UserProfile resource.'''
        return typing.cast("UserProfileReference", jsii.get(self, "userProfileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IUserProfileRef).__jsii_proxy_class__ = lambda : _IUserProfileRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IWorkforceRef")
class IWorkforceRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Workforce.'''

    @builtins.property
    @jsii.member(jsii_name="workforceRef")
    def workforce_ref(self) -> "WorkforceReference":
        '''A reference to a Workforce resource.'''
        ...


class _IWorkforceRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Workforce.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IWorkforceRef"

    @builtins.property
    @jsii.member(jsii_name="workforceRef")
    def workforce_ref(self) -> "WorkforceReference":
        '''A reference to a Workforce resource.'''
        return typing.cast("WorkforceReference", jsii.get(self, "workforceRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWorkforceRef).__jsii_proxy_class__ = lambda : _IWorkforceRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.IWorkteamRef")
class IWorkteamRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Workteam.'''

    @builtins.property
    @jsii.member(jsii_name="workteamRef")
    def workteam_ref(self) -> "WorkteamReference":
        '''A reference to a Workteam resource.'''
        ...


class _IWorkteamRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Workteam.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_sagemaker.IWorkteamRef"

    @builtins.property
    @jsii.member(jsii_name="workteamRef")
    def workteam_ref(self) -> "WorkteamReference":
        '''A reference to a Workteam resource.'''
        return typing.cast("WorkteamReference", jsii.get(self, "workteamRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IWorkteamRef).__jsii_proxy_class__ = lambda : _IWorkteamRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ImageReference",
    jsii_struct_bases=[],
    name_mapping={"image_arn": "imageArn"},
)
class ImageReference:
    def __init__(self, *, image_arn: builtins.str) -> None:
        '''A reference to a Image resource.

        :param image_arn: The ImageArn of the Image resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            image_reference = interfaces_sagemaker.ImageReference(
                image_arn="imageArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__84c8da85f1097ad468daeebaf96185535637ac444b0d540b6b2c7e24ae5f23b6)
            check_type(argname="argument image_arn", value=image_arn, expected_type=type_hints["image_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "image_arn": image_arn,
        }

    @builtins.property
    def image_arn(self) -> builtins.str:
        '''The ImageArn of the Image resource.'''
        result = self._values.get("image_arn")
        assert result is not None, "Required property 'image_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ImageReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ImageVersionReference",
    jsii_struct_bases=[],
    name_mapping={"image_version_arn": "imageVersionArn"},
)
class ImageVersionReference:
    def __init__(self, *, image_version_arn: builtins.str) -> None:
        '''A reference to a ImageVersion resource.

        :param image_version_arn: The ImageVersionArn of the ImageVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            image_version_reference = interfaces_sagemaker.ImageVersionReference(
                image_version_arn="imageVersionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__49ddecb7633f51ab5122ae78f78bcdbad2e65eb4e6e17e13971b80a156e849c2)
            check_type(argname="argument image_version_arn", value=image_version_arn, expected_type=type_hints["image_version_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "image_version_arn": image_version_arn,
        }

    @builtins.property
    def image_version_arn(self) -> builtins.str:
        '''The ImageVersionArn of the ImageVersion resource.'''
        result = self._values.get("image_version_arn")
        assert result is not None, "Required property 'image_version_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ImageVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.InferenceComponentReference",
    jsii_struct_bases=[],
    name_mapping={"inference_component_arn": "inferenceComponentArn"},
)
class InferenceComponentReference:
    def __init__(self, *, inference_component_arn: builtins.str) -> None:
        '''A reference to a InferenceComponent resource.

        :param inference_component_arn: The InferenceComponentArn of the InferenceComponent resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            inference_component_reference = interfaces_sagemaker.InferenceComponentReference(
                inference_component_arn="inferenceComponentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8cb0712a1d37391a9ac27801c64ffce4938819ecc0068f44355fc8c66d46f11c)
            check_type(argname="argument inference_component_arn", value=inference_component_arn, expected_type=type_hints["inference_component_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "inference_component_arn": inference_component_arn,
        }

    @builtins.property
    def inference_component_arn(self) -> builtins.str:
        '''The InferenceComponentArn of the InferenceComponent resource.'''
        result = self._values.get("inference_component_arn")
        assert result is not None, "Required property 'inference_component_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InferenceComponentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.InferenceExperimentReference",
    jsii_struct_bases=[],
    name_mapping={
        "inference_experiment_arn": "inferenceExperimentArn",
        "inference_experiment_name": "inferenceExperimentName",
    },
)
class InferenceExperimentReference:
    def __init__(
        self,
        *,
        inference_experiment_arn: builtins.str,
        inference_experiment_name: builtins.str,
    ) -> None:
        '''A reference to a InferenceExperiment resource.

        :param inference_experiment_arn: The ARN of the InferenceExperiment resource.
        :param inference_experiment_name: The Name of the InferenceExperiment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            inference_experiment_reference = interfaces_sagemaker.InferenceExperimentReference(
                inference_experiment_arn="inferenceExperimentArn",
                inference_experiment_name="inferenceExperimentName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7b532a236e9f5644ab601b8577c98128bdb2ef5bdf68da9dcf2746fd05154165)
            check_type(argname="argument inference_experiment_arn", value=inference_experiment_arn, expected_type=type_hints["inference_experiment_arn"])
            check_type(argname="argument inference_experiment_name", value=inference_experiment_name, expected_type=type_hints["inference_experiment_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "inference_experiment_arn": inference_experiment_arn,
            "inference_experiment_name": inference_experiment_name,
        }

    @builtins.property
    def inference_experiment_arn(self) -> builtins.str:
        '''The ARN of the InferenceExperiment resource.'''
        result = self._values.get("inference_experiment_arn")
        assert result is not None, "Required property 'inference_experiment_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def inference_experiment_name(self) -> builtins.str:
        '''The Name of the InferenceExperiment resource.'''
        result = self._values.get("inference_experiment_name")
        assert result is not None, "Required property 'inference_experiment_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InferenceExperimentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.InferenceRouterReference",
    jsii_struct_bases=[],
    name_mapping={"inference_router_arn": "inferenceRouterArn"},
)
class InferenceRouterReference:
    def __init__(self, *, inference_router_arn: builtins.str) -> None:
        '''A reference to a InferenceRouter resource.

        :param inference_router_arn: The InferenceRouterArn of the InferenceRouter resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            inference_router_reference = interfaces_sagemaker.InferenceRouterReference(
                inference_router_arn="inferenceRouterArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d4d33422a6f236b706bea1c27bb60327a3bdae7e8b159a3c996abfd54817e832)
            check_type(argname="argument inference_router_arn", value=inference_router_arn, expected_type=type_hints["inference_router_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "inference_router_arn": inference_router_arn,
        }

    @builtins.property
    def inference_router_arn(self) -> builtins.str:
        '''The InferenceRouterArn of the InferenceRouter resource.'''
        result = self._values.get("inference_router_arn")
        assert result is not None, "Required property 'inference_router_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "InferenceRouterReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.MlflowAppReference",
    jsii_struct_bases=[],
    name_mapping={"mlflow_app_arn": "mlflowAppArn"},
)
class MlflowAppReference:
    def __init__(self, *, mlflow_app_arn: builtins.str) -> None:
        '''A reference to a MlflowApp resource.

        :param mlflow_app_arn: The Arn of the MlflowApp resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            mlflow_app_reference = interfaces_sagemaker.MlflowAppReference(
                mlflow_app_arn="mlflowAppArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4ecd811e80b1904a3c493cf891e47d578c51f71a2adaab9c593b32374eb23de9)
            check_type(argname="argument mlflow_app_arn", value=mlflow_app_arn, expected_type=type_hints["mlflow_app_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "mlflow_app_arn": mlflow_app_arn,
        }

    @builtins.property
    def mlflow_app_arn(self) -> builtins.str:
        '''The Arn of the MlflowApp resource.'''
        result = self._values.get("mlflow_app_arn")
        assert result is not None, "Required property 'mlflow_app_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MlflowAppReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.MlflowTrackingServerReference",
    jsii_struct_bases=[],
    name_mapping={"tracking_server_name": "trackingServerName"},
)
class MlflowTrackingServerReference:
    def __init__(self, *, tracking_server_name: builtins.str) -> None:
        '''A reference to a MlflowTrackingServer resource.

        :param tracking_server_name: The TrackingServerName of the MlflowTrackingServer resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            mlflow_tracking_server_reference = interfaces_sagemaker.MlflowTrackingServerReference(
                tracking_server_name="trackingServerName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d99c408522f7349c897e23be4744e959306611b6fd5efc957b063d102ec92522)
            check_type(argname="argument tracking_server_name", value=tracking_server_name, expected_type=type_hints["tracking_server_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "tracking_server_name": tracking_server_name,
        }

    @builtins.property
    def tracking_server_name(self) -> builtins.str:
        '''The TrackingServerName of the MlflowTrackingServer resource.'''
        result = self._values.get("tracking_server_name")
        assert result is not None, "Required property 'tracking_server_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MlflowTrackingServerReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelBiasJobDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={"job_definition_arn": "jobDefinitionArn"},
)
class ModelBiasJobDefinitionReference:
    def __init__(self, *, job_definition_arn: builtins.str) -> None:
        '''A reference to a ModelBiasJobDefinition resource.

        :param job_definition_arn: The JobDefinitionArn of the ModelBiasJobDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_bias_job_definition_reference = interfaces_sagemaker.ModelBiasJobDefinitionReference(
                job_definition_arn="jobDefinitionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5975e1e9188ce42ebb073ab7c379272fdeac18196793ba4480f21e139536faca)
            check_type(argname="argument job_definition_arn", value=job_definition_arn, expected_type=type_hints["job_definition_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "job_definition_arn": job_definition_arn,
        }

    @builtins.property
    def job_definition_arn(self) -> builtins.str:
        '''The JobDefinitionArn of the ModelBiasJobDefinition resource.'''
        result = self._values.get("job_definition_arn")
        assert result is not None, "Required property 'job_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelBiasJobDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelCardReference",
    jsii_struct_bases=[],
    name_mapping={
        "model_card_arn": "modelCardArn",
        "model_card_name": "modelCardName",
    },
)
class ModelCardReference:
    def __init__(
        self,
        *,
        model_card_arn: builtins.str,
        model_card_name: builtins.str,
    ) -> None:
        '''A reference to a ModelCard resource.

        :param model_card_arn: The ARN of the ModelCard resource.
        :param model_card_name: The ModelCardName of the ModelCard resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_card_reference = interfaces_sagemaker.ModelCardReference(
                model_card_arn="modelCardArn",
                model_card_name="modelCardName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__585b4b2caaab4bb217cdcf5e9292379439e22c8a4340180cb0280cd16ec35e45)
            check_type(argname="argument model_card_arn", value=model_card_arn, expected_type=type_hints["model_card_arn"])
            check_type(argname="argument model_card_name", value=model_card_name, expected_type=type_hints["model_card_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "model_card_arn": model_card_arn,
            "model_card_name": model_card_name,
        }

    @builtins.property
    def model_card_arn(self) -> builtins.str:
        '''The ARN of the ModelCard resource.'''
        result = self._values.get("model_card_arn")
        assert result is not None, "Required property 'model_card_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def model_card_name(self) -> builtins.str:
        '''The ModelCardName of the ModelCard resource.'''
        result = self._values.get("model_card_name")
        assert result is not None, "Required property 'model_card_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelCardReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelExplainabilityJobDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={"job_definition_arn": "jobDefinitionArn"},
)
class ModelExplainabilityJobDefinitionReference:
    def __init__(self, *, job_definition_arn: builtins.str) -> None:
        '''A reference to a ModelExplainabilityJobDefinition resource.

        :param job_definition_arn: The JobDefinitionArn of the ModelExplainabilityJobDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_explainability_job_definition_reference = interfaces_sagemaker.ModelExplainabilityJobDefinitionReference(
                job_definition_arn="jobDefinitionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__338ff88c81763c3ba75192f41dd1d6104a1093708fa00c66feb46891a0d36642)
            check_type(argname="argument job_definition_arn", value=job_definition_arn, expected_type=type_hints["job_definition_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "job_definition_arn": job_definition_arn,
        }

    @builtins.property
    def job_definition_arn(self) -> builtins.str:
        '''The JobDefinitionArn of the ModelExplainabilityJobDefinition resource.'''
        result = self._values.get("job_definition_arn")
        assert result is not None, "Required property 'job_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelExplainabilityJobDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelPackageGroupReference",
    jsii_struct_bases=[],
    name_mapping={"model_package_group_arn": "modelPackageGroupArn"},
)
class ModelPackageGroupReference:
    def __init__(self, *, model_package_group_arn: builtins.str) -> None:
        '''A reference to a ModelPackageGroup resource.

        :param model_package_group_arn: The ModelPackageGroupArn of the ModelPackageGroup resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_package_group_reference = interfaces_sagemaker.ModelPackageGroupReference(
                model_package_group_arn="modelPackageGroupArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__806afa0fdfcf55a7dbed3ace5685eb72f47a2b679cc3441208fa038f86769929)
            check_type(argname="argument model_package_group_arn", value=model_package_group_arn, expected_type=type_hints["model_package_group_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "model_package_group_arn": model_package_group_arn,
        }

    @builtins.property
    def model_package_group_arn(self) -> builtins.str:
        '''The ModelPackageGroupArn of the ModelPackageGroup resource.'''
        result = self._values.get("model_package_group_arn")
        assert result is not None, "Required property 'model_package_group_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelPackageGroupReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelPackageReference",
    jsii_struct_bases=[],
    name_mapping={"model_package_arn": "modelPackageArn"},
)
class ModelPackageReference:
    def __init__(self, *, model_package_arn: builtins.str) -> None:
        '''A reference to a ModelPackage resource.

        :param model_package_arn: The ModelPackageArn of the ModelPackage resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_package_reference = interfaces_sagemaker.ModelPackageReference(
                model_package_arn="modelPackageArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c7ad20bc3e1fff796a212b6e948c57005cfde11a3f0866526379c06aebbab528)
            check_type(argname="argument model_package_arn", value=model_package_arn, expected_type=type_hints["model_package_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "model_package_arn": model_package_arn,
        }

    @builtins.property
    def model_package_arn(self) -> builtins.str:
        '''The ModelPackageArn of the ModelPackage resource.'''
        result = self._values.get("model_package_arn")
        assert result is not None, "Required property 'model_package_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelPackageReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelQualityJobDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={"job_definition_arn": "jobDefinitionArn"},
)
class ModelQualityJobDefinitionReference:
    def __init__(self, *, job_definition_arn: builtins.str) -> None:
        '''A reference to a ModelQualityJobDefinition resource.

        :param job_definition_arn: The JobDefinitionArn of the ModelQualityJobDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_quality_job_definition_reference = interfaces_sagemaker.ModelQualityJobDefinitionReference(
                job_definition_arn="jobDefinitionArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3bbb410da1ba18623b904a946e29f21cdc36bdf281f4a84f6f779158070559f7)
            check_type(argname="argument job_definition_arn", value=job_definition_arn, expected_type=type_hints["job_definition_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "job_definition_arn": job_definition_arn,
        }

    @builtins.property
    def job_definition_arn(self) -> builtins.str:
        '''The JobDefinitionArn of the ModelQualityJobDefinition resource.'''
        result = self._values.get("job_definition_arn")
        assert result is not None, "Required property 'job_definition_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelQualityJobDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ModelReference",
    jsii_struct_bases=[],
    name_mapping={"model_arn": "modelArn"},
)
class ModelReference:
    def __init__(self, *, model_arn: builtins.str) -> None:
        '''A reference to a Model resource.

        :param model_arn: The ModelArn of the Model resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            model_reference = interfaces_sagemaker.ModelReference(
                model_arn="modelArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8cd61af7df82fd40369c69cb9d02ff44230d37cd682d4ca1b498121f1cc8b4c5)
            check_type(argname="argument model_arn", value=model_arn, expected_type=type_hints["model_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "model_arn": model_arn,
        }

    @builtins.property
    def model_arn(self) -> builtins.str:
        '''The ModelArn of the Model resource.'''
        result = self._values.get("model_arn")
        assert result is not None, "Required property 'model_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ModelReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.MonitoringScheduleReference",
    jsii_struct_bases=[],
    name_mapping={"monitoring_schedule_arn": "monitoringScheduleArn"},
)
class MonitoringScheduleReference:
    def __init__(self, *, monitoring_schedule_arn: builtins.str) -> None:
        '''A reference to a MonitoringSchedule resource.

        :param monitoring_schedule_arn: The MonitoringScheduleArn of the MonitoringSchedule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            monitoring_schedule_reference = interfaces_sagemaker.MonitoringScheduleReference(
                monitoring_schedule_arn="monitoringScheduleArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9d97efa57770ba22be684610fdc6172b3eb4efd10380b38759c295dd74f7bb31)
            check_type(argname="argument monitoring_schedule_arn", value=monitoring_schedule_arn, expected_type=type_hints["monitoring_schedule_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "monitoring_schedule_arn": monitoring_schedule_arn,
        }

    @builtins.property
    def monitoring_schedule_arn(self) -> builtins.str:
        '''The MonitoringScheduleArn of the MonitoringSchedule resource.'''
        result = self._values.get("monitoring_schedule_arn")
        assert result is not None, "Required property 'monitoring_schedule_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "MonitoringScheduleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.NotebookInstanceLifecycleConfigReference",
    jsii_struct_bases=[],
    name_mapping={
        "notebook_instance_lifecycle_config_arn": "notebookInstanceLifecycleConfigArn",
    },
)
class NotebookInstanceLifecycleConfigReference:
    def __init__(self, *, notebook_instance_lifecycle_config_arn: builtins.str) -> None:
        '''A reference to a NotebookInstanceLifecycleConfig resource.

        :param notebook_instance_lifecycle_config_arn: The NotebookInstanceLifecycleConfigArn of the NotebookInstanceLifecycleConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            notebook_instance_lifecycle_config_reference = interfaces_sagemaker.NotebookInstanceLifecycleConfigReference(
                notebook_instance_lifecycle_config_arn="notebookInstanceLifecycleConfigArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3bd4bd8843ef6d70f3dd8ae74880bf978f098b162369119c9940d295166f6c9e)
            check_type(argname="argument notebook_instance_lifecycle_config_arn", value=notebook_instance_lifecycle_config_arn, expected_type=type_hints["notebook_instance_lifecycle_config_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "notebook_instance_lifecycle_config_arn": notebook_instance_lifecycle_config_arn,
        }

    @builtins.property
    def notebook_instance_lifecycle_config_arn(self) -> builtins.str:
        '''The NotebookInstanceLifecycleConfigArn of the NotebookInstanceLifecycleConfig resource.'''
        result = self._values.get("notebook_instance_lifecycle_config_arn")
        assert result is not None, "Required property 'notebook_instance_lifecycle_config_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NotebookInstanceLifecycleConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.NotebookInstanceReference",
    jsii_struct_bases=[],
    name_mapping={"notebook_instance_arn": "notebookInstanceArn"},
)
class NotebookInstanceReference:
    def __init__(self, *, notebook_instance_arn: builtins.str) -> None:
        '''A reference to a NotebookInstance resource.

        :param notebook_instance_arn: The NotebookInstanceArn of the NotebookInstance resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            notebook_instance_reference = interfaces_sagemaker.NotebookInstanceReference(
                notebook_instance_arn="notebookInstanceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a755b532c8c9e307e8c797edce2cc8a880caf510ede5ca055a88def8d821580d)
            check_type(argname="argument notebook_instance_arn", value=notebook_instance_arn, expected_type=type_hints["notebook_instance_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "notebook_instance_arn": notebook_instance_arn,
        }

    @builtins.property
    def notebook_instance_arn(self) -> builtins.str:
        '''The NotebookInstanceArn of the NotebookInstance resource.'''
        result = self._values.get("notebook_instance_arn")
        assert result is not None, "Required property 'notebook_instance_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "NotebookInstanceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.PartnerAppReference",
    jsii_struct_bases=[],
    name_mapping={"partner_app_arn": "partnerAppArn"},
)
class PartnerAppReference:
    def __init__(self, *, partner_app_arn: builtins.str) -> None:
        '''A reference to a PartnerApp resource.

        :param partner_app_arn: The Arn of the PartnerApp resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            partner_app_reference = interfaces_sagemaker.PartnerAppReference(
                partner_app_arn="partnerAppArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6626228075a70abe3bcda83e61523a68eaf55bd7ba47801143a8489c621642d0)
            check_type(argname="argument partner_app_arn", value=partner_app_arn, expected_type=type_hints["partner_app_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "partner_app_arn": partner_app_arn,
        }

    @builtins.property
    def partner_app_arn(self) -> builtins.str:
        '''The Arn of the PartnerApp resource.'''
        result = self._values.get("partner_app_arn")
        assert result is not None, "Required property 'partner_app_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PartnerAppReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.PipelineReference",
    jsii_struct_bases=[],
    name_mapping={"pipeline_name": "pipelineName"},
)
class PipelineReference:
    def __init__(self, *, pipeline_name: builtins.str) -> None:
        '''A reference to a Pipeline resource.

        :param pipeline_name: The PipelineName of the Pipeline resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            pipeline_reference = interfaces_sagemaker.PipelineReference(
                pipeline_name="pipelineName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ad9acc2ace51dbdf01b438f91968bd738f36794a0975b7dffb9facf7d427bb1b)
            check_type(argname="argument pipeline_name", value=pipeline_name, expected_type=type_hints["pipeline_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "pipeline_name": pipeline_name,
        }

    @builtins.property
    def pipeline_name(self) -> builtins.str:
        '''The PipelineName of the Pipeline resource.'''
        result = self._values.get("pipeline_name")
        assert result is not None, "Required property 'pipeline_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PipelineReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ProcessingJobReference",
    jsii_struct_bases=[],
    name_mapping={"processing_job_arn": "processingJobArn"},
)
class ProcessingJobReference:
    def __init__(self, *, processing_job_arn: builtins.str) -> None:
        '''A reference to a ProcessingJob resource.

        :param processing_job_arn: The ProcessingJobArn of the ProcessingJob resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            processing_job_reference = interfaces_sagemaker.ProcessingJobReference(
                processing_job_arn="processingJobArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__28ca4f390d63827e5d80cbe193cd18d766e8487d3a3b2bfa5882ac83e75f29dc)
            check_type(argname="argument processing_job_arn", value=processing_job_arn, expected_type=type_hints["processing_job_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "processing_job_arn": processing_job_arn,
        }

    @builtins.property
    def processing_job_arn(self) -> builtins.str:
        '''The ProcessingJobArn of the ProcessingJob resource.'''
        result = self._values.get("processing_job_arn")
        assert result is not None, "Required property 'processing_job_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProcessingJobReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.ProjectReference",
    jsii_struct_bases=[],
    name_mapping={"project_arn": "projectArn"},
)
class ProjectReference:
    def __init__(self, *, project_arn: builtins.str) -> None:
        '''A reference to a Project resource.

        :param project_arn: The ProjectArn of the Project resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            project_reference = interfaces_sagemaker.ProjectReference(
                project_arn="projectArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3dbf30c5cad56a5319c780818fab0e1ecabcd4ca3510888e70ca4e4a4440da7e)
            check_type(argname="argument project_arn", value=project_arn, expected_type=type_hints["project_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "project_arn": project_arn,
        }

    @builtins.property
    def project_arn(self) -> builtins.str:
        '''The ProjectArn of the Project resource.'''
        result = self._values.get("project_arn")
        assert result is not None, "Required property 'project_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ProjectReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.SpaceReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_id": "domainId",
        "space_arn": "spaceArn",
        "space_name": "spaceName",
    },
)
class SpaceReference:
    def __init__(
        self,
        *,
        domain_id: builtins.str,
        space_arn: builtins.str,
        space_name: builtins.str,
    ) -> None:
        '''A reference to a Space resource.

        :param domain_id: The DomainId of the Space resource.
        :param space_arn: The ARN of the Space resource.
        :param space_name: The SpaceName of the Space resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            space_reference = interfaces_sagemaker.SpaceReference(
                domain_id="domainId",
                space_arn="spaceArn",
                space_name="spaceName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__960b6b3f1e6407778e534a453c19051ff7b4ab7231ac395afdc47214610602eb)
            check_type(argname="argument domain_id", value=domain_id, expected_type=type_hints["domain_id"])
            check_type(argname="argument space_arn", value=space_arn, expected_type=type_hints["space_arn"])
            check_type(argname="argument space_name", value=space_name, expected_type=type_hints["space_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_id": domain_id,
            "space_arn": space_arn,
            "space_name": space_name,
        }

    @builtins.property
    def domain_id(self) -> builtins.str:
        '''The DomainId of the Space resource.'''
        result = self._values.get("domain_id")
        assert result is not None, "Required property 'domain_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def space_arn(self) -> builtins.str:
        '''The ARN of the Space resource.'''
        result = self._values.get("space_arn")
        assert result is not None, "Required property 'space_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def space_name(self) -> builtins.str:
        '''The SpaceName of the Space resource.'''
        result = self._values.get("space_name")
        assert result is not None, "Required property 'space_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SpaceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.StudioLifecycleConfigReference",
    jsii_struct_bases=[],
    name_mapping={
        "studio_lifecycle_config_arn": "studioLifecycleConfigArn",
        "studio_lifecycle_config_name": "studioLifecycleConfigName",
    },
)
class StudioLifecycleConfigReference:
    def __init__(
        self,
        *,
        studio_lifecycle_config_arn: builtins.str,
        studio_lifecycle_config_name: builtins.str,
    ) -> None:
        '''A reference to a StudioLifecycleConfig resource.

        :param studio_lifecycle_config_arn: The ARN of the StudioLifecycleConfig resource.
        :param studio_lifecycle_config_name: The StudioLifecycleConfigName of the StudioLifecycleConfig resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            studio_lifecycle_config_reference = interfaces_sagemaker.StudioLifecycleConfigReference(
                studio_lifecycle_config_arn="studioLifecycleConfigArn",
                studio_lifecycle_config_name="studioLifecycleConfigName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eb952dd8843aa4f3071a4649857357f9cf5f6ee34b859ebafd283f7013f0c67d)
            check_type(argname="argument studio_lifecycle_config_arn", value=studio_lifecycle_config_arn, expected_type=type_hints["studio_lifecycle_config_arn"])
            check_type(argname="argument studio_lifecycle_config_name", value=studio_lifecycle_config_name, expected_type=type_hints["studio_lifecycle_config_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "studio_lifecycle_config_arn": studio_lifecycle_config_arn,
            "studio_lifecycle_config_name": studio_lifecycle_config_name,
        }

    @builtins.property
    def studio_lifecycle_config_arn(self) -> builtins.str:
        '''The ARN of the StudioLifecycleConfig resource.'''
        result = self._values.get("studio_lifecycle_config_arn")
        assert result is not None, "Required property 'studio_lifecycle_config_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def studio_lifecycle_config_name(self) -> builtins.str:
        '''The StudioLifecycleConfigName of the StudioLifecycleConfig resource.'''
        result = self._values.get("studio_lifecycle_config_name")
        assert result is not None, "Required property 'studio_lifecycle_config_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "StudioLifecycleConfigReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.TrialComponentReference",
    jsii_struct_bases=[],
    name_mapping={"trial_component_arn": "trialComponentArn"},
)
class TrialComponentReference:
    def __init__(self, *, trial_component_arn: builtins.str) -> None:
        '''A reference to a TrialComponent resource.

        :param trial_component_arn: The TrialComponentArn of the TrialComponent resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            trial_component_reference = interfaces_sagemaker.TrialComponentReference(
                trial_component_arn="trialComponentArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5b2c21346de6d66e969968f07269aff15c94f7dfccde9693109ab895f30de90f)
            check_type(argname="argument trial_component_arn", value=trial_component_arn, expected_type=type_hints["trial_component_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "trial_component_arn": trial_component_arn,
        }

    @builtins.property
    def trial_component_arn(self) -> builtins.str:
        '''The TrialComponentArn of the TrialComponent resource.'''
        result = self._values.get("trial_component_arn")
        assert result is not None, "Required property 'trial_component_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "TrialComponentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.UserProfileReference",
    jsii_struct_bases=[],
    name_mapping={
        "domain_id": "domainId",
        "user_profile_arn": "userProfileArn",
        "user_profile_name": "userProfileName",
    },
)
class UserProfileReference:
    def __init__(
        self,
        *,
        domain_id: builtins.str,
        user_profile_arn: builtins.str,
        user_profile_name: builtins.str,
    ) -> None:
        '''A reference to a UserProfile resource.

        :param domain_id: The DomainId of the UserProfile resource.
        :param user_profile_arn: The ARN of the UserProfile resource.
        :param user_profile_name: The UserProfileName of the UserProfile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            user_profile_reference = interfaces_sagemaker.UserProfileReference(
                domain_id="domainId",
                user_profile_arn="userProfileArn",
                user_profile_name="userProfileName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6c8b4ff7d349ddb3632965b5498543cbf7e6d497d2d7bc15f093cf6cf3f84ace)
            check_type(argname="argument domain_id", value=domain_id, expected_type=type_hints["domain_id"])
            check_type(argname="argument user_profile_arn", value=user_profile_arn, expected_type=type_hints["user_profile_arn"])
            check_type(argname="argument user_profile_name", value=user_profile_name, expected_type=type_hints["user_profile_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "domain_id": domain_id,
            "user_profile_arn": user_profile_arn,
            "user_profile_name": user_profile_name,
        }

    @builtins.property
    def domain_id(self) -> builtins.str:
        '''The DomainId of the UserProfile resource.'''
        result = self._values.get("domain_id")
        assert result is not None, "Required property 'domain_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def user_profile_arn(self) -> builtins.str:
        '''The ARN of the UserProfile resource.'''
        result = self._values.get("user_profile_arn")
        assert result is not None, "Required property 'user_profile_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def user_profile_name(self) -> builtins.str:
        '''The UserProfileName of the UserProfile resource.'''
        result = self._values.get("user_profile_name")
        assert result is not None, "Required property 'user_profile_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "UserProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.WorkforceReference",
    jsii_struct_bases=[],
    name_mapping={"workforce_arn": "workforceArn"},
)
class WorkforceReference:
    def __init__(self, *, workforce_arn: builtins.str) -> None:
        '''A reference to a Workforce resource.

        :param workforce_arn: The WorkforceArn of the Workforce resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            workforce_reference = interfaces_sagemaker.WorkforceReference(
                workforce_arn="workforceArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__03daf6ea4c8baa66a149cf74129b0e636997cbdfa624dc274ac3b9cd049ba97c)
            check_type(argname="argument workforce_arn", value=workforce_arn, expected_type=type_hints["workforce_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "workforce_arn": workforce_arn,
        }

    @builtins.property
    def workforce_arn(self) -> builtins.str:
        '''The WorkforceArn of the Workforce resource.'''
        result = self._values.get("workforce_arn")
        assert result is not None, "Required property 'workforce_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WorkforceReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_sagemaker.WorkteamReference",
    jsii_struct_bases=[],
    name_mapping={"workteam_arn": "workteamArn"},
)
class WorkteamReference:
    def __init__(self, *, workteam_arn: builtins.str) -> None:
        '''A reference to a Workteam resource.

        :param workteam_arn: The WorkteamArn of the Workteam resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_sagemaker as interfaces_sagemaker
            
            workteam_reference = interfaces_sagemaker.WorkteamReference(
                workteam_arn="workteamArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__57fcc1ca690db91207cd9de5695c57ca45d13772e64730ab43c815d1704cc2b9)
            check_type(argname="argument workteam_arn", value=workteam_arn, expected_type=type_hints["workteam_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "workteam_arn": workteam_arn,
        }

    @builtins.property
    def workteam_arn(self) -> builtins.str:
        '''The WorkteamArn of the Workteam resource.'''
        result = self._values.get("workteam_arn")
        assert result is not None, "Required property 'workteam_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "WorkteamReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "AIWorkloadConfigReference",
    "ActionReference",
    "AlgorithmReference",
    "AppImageConfigReference",
    "AppReference",
    "ArtifactReference",
    "ClusterReference",
    "ClusterSchedulerConfigReference",
    "CodeRepositoryReference",
    "ComputeQuotaReference",
    "ContextReference",
    "DataQualityJobDefinitionReference",
    "DeviceFleetReference",
    "DeviceReference",
    "DomainReference",
    "EndpointConfigReference",
    "EndpointPolicyReference",
    "EndpointReference",
    "ExperimentReference",
    "ExperimentTrialComponentReference",
    "ExtensionReference",
    "FeatureGroupReference",
    "HubReference",
    "HumanTaskUiReference",
    "IAIWorkloadConfigRef",
    "IActionRef",
    "IAlgorithmRef",
    "IAppImageConfigRef",
    "IAppRef",
    "IArtifactRef",
    "IClusterRef",
    "IClusterSchedulerConfigRef",
    "ICodeRepositoryRef",
    "IComputeQuotaRef",
    "IContextRef",
    "IDataQualityJobDefinitionRef",
    "IDeviceFleetRef",
    "IDeviceRef",
    "IDomainRef",
    "IEndpointConfigRef",
    "IEndpointPolicyRef",
    "IEndpointRef",
    "IExperimentRef",
    "IExperimentTrialComponentRef",
    "IExtensionRef",
    "IFeatureGroupRef",
    "IHubRef",
    "IHumanTaskUiRef",
    "IImageRef",
    "IImageVersionRef",
    "IInferenceComponentRef",
    "IInferenceExperimentRef",
    "IInferenceRouterRef",
    "IMlflowAppRef",
    "IMlflowTrackingServerRef",
    "IModelBiasJobDefinitionRef",
    "IModelCardRef",
    "IModelExplainabilityJobDefinitionRef",
    "IModelPackageGroupRef",
    "IModelPackageRef",
    "IModelQualityJobDefinitionRef",
    "IModelRef",
    "IMonitoringScheduleRef",
    "INotebookInstanceLifecycleConfigRef",
    "INotebookInstanceRef",
    "IPartnerAppRef",
    "IPipelineRef",
    "IProcessingJobRef",
    "IProjectRef",
    "ISpaceRef",
    "IStudioLifecycleConfigRef",
    "ITrialComponentRef",
    "IUserProfileRef",
    "IWorkforceRef",
    "IWorkteamRef",
    "ImageReference",
    "ImageVersionReference",
    "InferenceComponentReference",
    "InferenceExperimentReference",
    "InferenceRouterReference",
    "MlflowAppReference",
    "MlflowTrackingServerReference",
    "ModelBiasJobDefinitionReference",
    "ModelCardReference",
    "ModelExplainabilityJobDefinitionReference",
    "ModelPackageGroupReference",
    "ModelPackageReference",
    "ModelQualityJobDefinitionReference",
    "ModelReference",
    "MonitoringScheduleReference",
    "NotebookInstanceLifecycleConfigReference",
    "NotebookInstanceReference",
    "PartnerAppReference",
    "PipelineReference",
    "ProcessingJobReference",
    "ProjectReference",
    "SpaceReference",
    "StudioLifecycleConfigReference",
    "TrialComponentReference",
    "UserProfileReference",
    "WorkforceReference",
    "WorkteamReference",
]

publication.publish()

def _typecheckingstub__c18450b198ee74c4ee0c05981d8e3ee1b02b8f0f2db995b34b5fe2585d55fbaf(
    *,
    ai_workload_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3854b1be9bf63c9c0e4556fbd57530c701898c4c290c92f8c0c3a7f946617bfe(
    *,
    action_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a8032477ff935aca4955bdfd50e949348cae1dd2734a14f676569eb334ff359c(
    *,
    algorithm_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8605a0bbddb7566b87d731e87346f01eed74a7a840b35f21894ff7b04efe109a(
    *,
    app_image_config_arn: builtins.str,
    app_image_config_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__acf6b4a544b0ae2c52d54ce3ceff8c75d3dcd96d513a527222edb518b2378b61(
    *,
    app_arn: builtins.str,
    app_name: builtins.str,
    app_type: builtins.str,
    domain_id: builtins.str,
    user_profile_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__122e4efc7a8f1f1e8b2d9048370bed4aff166b3830af507939268f9e679edfc1(
    *,
    artifact_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b41740c83d2043a3c12795517b06ef5392e313ddf64f0baf09ea7a2ce947048c(
    *,
    cluster_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f97a132c331ef1d14e468e74cc77726cd7dcab8e26ad4566f726aa9647da055(
    *,
    cluster_scheduler_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d50203d0b8619bba87d6272a7d3180c525e4133465ac661135be4365a5902520(
    *,
    code_repository_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6667fa5e22218809b1e09eb54ccf21fd1aa594267c0a522ece15172450cf1c07(
    *,
    compute_quota_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cb92cf08b24d2b5e55c2211eaf037a29df595b24959f17b24ac8eec879f7504e(
    *,
    context_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5b50ea0229d7c5b363f40e378afed722f72bc9584c588e33961e55a8acd85a7d(
    *,
    job_definition_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1b9a733d992a034e2946905dc4f6aea8cb11d66ab8a69578e5ec6f5ac02a78c1(
    *,
    device_fleet_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5e91123dc160df144def6083969becc0cfa03100ce49a86dbd47dbc531c40dc4(
    *,
    device_fleet_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3b051cfa5b56c2c44861ce067c6e3e2b5ff6bc49d74d2a599515c501b0884167(
    *,
    domain_arn: builtins.str,
    domain_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__671b59e91ff91baea0cef8d7d45d4100318e43b4ba27225394b64570ce952f45(
    *,
    endpoint_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3b487845e1547e960477cb3142a118112129221e85fc562a7f30c1f6dae75d21(
    *,
    endpoint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ba07aa533865a76289f1b8ba76c2ae9b68760c1195553f601d11a7addf968c43(
    *,
    endpoint_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__256efcb9f83b9813d98e0ac9f37d4a26ab51923159b4527ed006e688df3ade1a(
    *,
    experiment_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1de4d9e2671da84ed4d2a29d5e17d17850701d1e2df8869490bb63c9469dd428(
    *,
    experiment_trial_component_arn: builtins.str,
    experiment_trial_component_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__64da1f5f95fb5ea4156410799425ddf763d631639970df28cba7456c6790227d(
    *,
    extension_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0043c65a11b7af9fa8bd64a420c0be15fb3226e8c86d9153a34ccb0e0c57f82b(
    *,
    feature_group_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__54396bda75ad052f3237ac91e93f089c9a84a4350482834c7d7bbf6f22c59821(
    *,
    hub_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__72b2c4ab538146c5e0fc04aef7f7c87cdea3e3d76931f40bc6d930a6fd9e8cd3(
    *,
    human_task_ui_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__84c8da85f1097ad468daeebaf96185535637ac444b0d540b6b2c7e24ae5f23b6(
    *,
    image_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__49ddecb7633f51ab5122ae78f78bcdbad2e65eb4e6e17e13971b80a156e849c2(
    *,
    image_version_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8cb0712a1d37391a9ac27801c64ffce4938819ecc0068f44355fc8c66d46f11c(
    *,
    inference_component_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7b532a236e9f5644ab601b8577c98128bdb2ef5bdf68da9dcf2746fd05154165(
    *,
    inference_experiment_arn: builtins.str,
    inference_experiment_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d4d33422a6f236b706bea1c27bb60327a3bdae7e8b159a3c996abfd54817e832(
    *,
    inference_router_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4ecd811e80b1904a3c493cf891e47d578c51f71a2adaab9c593b32374eb23de9(
    *,
    mlflow_app_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d99c408522f7349c897e23be4744e959306611b6fd5efc957b063d102ec92522(
    *,
    tracking_server_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5975e1e9188ce42ebb073ab7c379272fdeac18196793ba4480f21e139536faca(
    *,
    job_definition_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__585b4b2caaab4bb217cdcf5e9292379439e22c8a4340180cb0280cd16ec35e45(
    *,
    model_card_arn: builtins.str,
    model_card_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__338ff88c81763c3ba75192f41dd1d6104a1093708fa00c66feb46891a0d36642(
    *,
    job_definition_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__806afa0fdfcf55a7dbed3ace5685eb72f47a2b679cc3441208fa038f86769929(
    *,
    model_package_group_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c7ad20bc3e1fff796a212b6e948c57005cfde11a3f0866526379c06aebbab528(
    *,
    model_package_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3bbb410da1ba18623b904a946e29f21cdc36bdf281f4a84f6f779158070559f7(
    *,
    job_definition_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8cd61af7df82fd40369c69cb9d02ff44230d37cd682d4ca1b498121f1cc8b4c5(
    *,
    model_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9d97efa57770ba22be684610fdc6172b3eb4efd10380b38759c295dd74f7bb31(
    *,
    monitoring_schedule_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3bd4bd8843ef6d70f3dd8ae74880bf978f098b162369119c9940d295166f6c9e(
    *,
    notebook_instance_lifecycle_config_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a755b532c8c9e307e8c797edce2cc8a880caf510ede5ca055a88def8d821580d(
    *,
    notebook_instance_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6626228075a70abe3bcda83e61523a68eaf55bd7ba47801143a8489c621642d0(
    *,
    partner_app_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ad9acc2ace51dbdf01b438f91968bd738f36794a0975b7dffb9facf7d427bb1b(
    *,
    pipeline_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__28ca4f390d63827e5d80cbe193cd18d766e8487d3a3b2bfa5882ac83e75f29dc(
    *,
    processing_job_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3dbf30c5cad56a5319c780818fab0e1ecabcd4ca3510888e70ca4e4a4440da7e(
    *,
    project_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__960b6b3f1e6407778e534a453c19051ff7b4ab7231ac395afdc47214610602eb(
    *,
    domain_id: builtins.str,
    space_arn: builtins.str,
    space_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eb952dd8843aa4f3071a4649857357f9cf5f6ee34b859ebafd283f7013f0c67d(
    *,
    studio_lifecycle_config_arn: builtins.str,
    studio_lifecycle_config_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5b2c21346de6d66e969968f07269aff15c94f7dfccde9693109ab895f30de90f(
    *,
    trial_component_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6c8b4ff7d349ddb3632965b5498543cbf7e6d497d2d7bc15f093cf6cf3f84ace(
    *,
    domain_id: builtins.str,
    user_profile_arn: builtins.str,
    user_profile_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__03daf6ea4c8baa66a149cf74129b0e636997cbdfa624dc274ac3b9cd049ba97c(
    *,
    workforce_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__57fcc1ca690db91207cd9de5695c57ca45d13772e64730ab43c815d1704cc2b9(
    *,
    workteam_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IAIWorkloadConfigRef, IActionRef, IAlgorithmRef, IAppImageConfigRef, IAppRef, IArtifactRef, IClusterRef, IClusterSchedulerConfigRef, ICodeRepositoryRef, IComputeQuotaRef, IContextRef, IDataQualityJobDefinitionRef, IDeviceFleetRef, IDeviceRef, IDomainRef, IEndpointConfigRef, IEndpointPolicyRef, IEndpointRef, IExperimentRef, IExperimentTrialComponentRef, IExtensionRef, IFeatureGroupRef, IHubRef, IHumanTaskUiRef, IImageRef, IImageVersionRef, IInferenceComponentRef, IInferenceExperimentRef, IInferenceRouterRef, IMlflowAppRef, IMlflowTrackingServerRef, IModelBiasJobDefinitionRef, IModelCardRef, IModelExplainabilityJobDefinitionRef, IModelPackageGroupRef, IModelPackageRef, IModelQualityJobDefinitionRef, IModelRef, IMonitoringScheduleRef, INotebookInstanceLifecycleConfigRef, INotebookInstanceRef, IPartnerAppRef, IPipelineRef, IProcessingJobRef, IProjectRef, ISpaceRef, IStudioLifecycleConfigRef, ITrialComponentRef, IUserProfileRef, IWorkforceRef, IWorkteamRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
