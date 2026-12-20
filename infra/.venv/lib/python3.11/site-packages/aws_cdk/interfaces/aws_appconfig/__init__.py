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
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ApplicationReference",
    jsii_struct_bases=[],
    name_mapping={"application_id": "applicationId"},
)
class ApplicationReference:
    def __init__(self, *, application_id: builtins.str) -> None:
        '''A reference to a Application resource.

        :param application_id: The ApplicationId of the Application resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            application_reference = interfaces_appconfig.ApplicationReference(
                application_id="applicationId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7897eb149d1f049c9474b1cc9cde497acc7eef83b557fd5e69865922db577813)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the Application resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ApplicationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ConfigurationProfileReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "configuration_profile_id": "configurationProfileId",
    },
)
class ConfigurationProfileReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        configuration_profile_id: builtins.str,
    ) -> None:
        '''A reference to a ConfigurationProfile resource.

        :param application_id: The ApplicationId of the ConfigurationProfile resource.
        :param configuration_profile_id: The ConfigurationProfileId of the ConfigurationProfile resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            configuration_profile_reference = interfaces_appconfig.ConfigurationProfileReference(
                application_id="applicationId",
                configuration_profile_id="configurationProfileId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__196a649cb6c8bc25d8b70a62cca359e16bc48f7cbc911cefc2c922986a508932)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument configuration_profile_id", value=configuration_profile_id, expected_type=type_hints["configuration_profile_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "configuration_profile_id": configuration_profile_id,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the ConfigurationProfile resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def configuration_profile_id(self) -> builtins.str:
        '''The ConfigurationProfileId of the ConfigurationProfile resource.'''
        result = self._values.get("configuration_profile_id")
        assert result is not None, "Required property 'configuration_profile_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ConfigurationProfileReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.DeploymentReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "deployment_number": "deploymentNumber",
        "environment_id": "environmentId",
    },
)
class DeploymentReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        deployment_number: builtins.str,
        environment_id: builtins.str,
    ) -> None:
        '''A reference to a Deployment resource.

        :param application_id: The ApplicationId of the Deployment resource.
        :param deployment_number: The DeploymentNumber of the Deployment resource.
        :param environment_id: The EnvironmentId of the Deployment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            deployment_reference = interfaces_appconfig.DeploymentReference(
                application_id="applicationId",
                deployment_number="deploymentNumber",
                environment_id="environmentId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c3e55ba941a1da007e8831ae6e5ecb2628164a77f73db6a0cb54cab47f747f15)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument deployment_number", value=deployment_number, expected_type=type_hints["deployment_number"])
            check_type(argname="argument environment_id", value=environment_id, expected_type=type_hints["environment_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "deployment_number": deployment_number,
            "environment_id": environment_id,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the Deployment resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def deployment_number(self) -> builtins.str:
        '''The DeploymentNumber of the Deployment resource.'''
        result = self._values.get("deployment_number")
        assert result is not None, "Required property 'deployment_number' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_id(self) -> builtins.str:
        '''The EnvironmentId of the Deployment resource.'''
        result = self._values.get("environment_id")
        assert result is not None, "Required property 'environment_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeploymentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.DeploymentStrategyReference",
    jsii_struct_bases=[],
    name_mapping={"deployment_strategy_id": "deploymentStrategyId"},
)
class DeploymentStrategyReference:
    def __init__(self, *, deployment_strategy_id: builtins.str) -> None:
        '''A reference to a DeploymentStrategy resource.

        :param deployment_strategy_id: The Id of the DeploymentStrategy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            deployment_strategy_reference = interfaces_appconfig.DeploymentStrategyReference(
                deployment_strategy_id="deploymentStrategyId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__026929d86c5cf003577354c6fd4824313f828abc9fa63f8c14581f710b6b7cbb)
            check_type(argname="argument deployment_strategy_id", value=deployment_strategy_id, expected_type=type_hints["deployment_strategy_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "deployment_strategy_id": deployment_strategy_id,
        }

    @builtins.property
    def deployment_strategy_id(self) -> builtins.str:
        '''The Id of the DeploymentStrategy resource.'''
        result = self._values.get("deployment_strategy_id")
        assert result is not None, "Required property 'deployment_strategy_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "DeploymentStrategyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.EnvironmentReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "environment_id": "environmentId",
    },
)
class EnvironmentReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        environment_id: builtins.str,
    ) -> None:
        '''A reference to a Environment resource.

        :param application_id: The ApplicationId of the Environment resource.
        :param environment_id: The EnvironmentId of the Environment resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            environment_reference = interfaces_appconfig.EnvironmentReference(
                application_id="applicationId",
                environment_id="environmentId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d864f328e31745137bf18010cdd90ca921175c6eb59dea6ebef0e3cd9f50963f)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument environment_id", value=environment_id, expected_type=type_hints["environment_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "environment_id": environment_id,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the Environment resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_id(self) -> builtins.str:
        '''The EnvironmentId of the Environment resource.'''
        result = self._values.get("environment_id")
        assert result is not None, "Required property 'environment_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "EnvironmentReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ExperimentDefinitionReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "experiment_definition_id": "experimentDefinitionId",
    },
)
class ExperimentDefinitionReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        experiment_definition_id: builtins.str,
    ) -> None:
        '''A reference to a ExperimentDefinition resource.

        :param application_id: The ApplicationId of the ExperimentDefinition resource.
        :param experiment_definition_id: The Id of the ExperimentDefinition resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            experiment_definition_reference = interfaces_appconfig.ExperimentDefinitionReference(
                application_id="applicationId",
                experiment_definition_id="experimentDefinitionId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__45e65f9608c17d925bc0c900856551c48ebf0888c2a645891a6a8d41f0f14f5d)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument experiment_definition_id", value=experiment_definition_id, expected_type=type_hints["experiment_definition_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "experiment_definition_id": experiment_definition_id,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the ExperimentDefinition resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def experiment_definition_id(self) -> builtins.str:
        '''The Id of the ExperimentDefinition resource.'''
        result = self._values.get("experiment_definition_id")
        assert result is not None, "Required property 'experiment_definition_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExperimentDefinitionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ExperimentRunReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "experiment_definition_id": "experimentDefinitionId",
        "run": "run",
    },
)
class ExperimentRunReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        experiment_definition_id: builtins.str,
        run: builtins.str,
    ) -> None:
        '''A reference to a ExperimentRun resource.

        :param application_id: The ApplicationId of the ExperimentRun resource.
        :param experiment_definition_id: The ExperimentDefinitionId of the ExperimentRun resource.
        :param run: The Run of the ExperimentRun resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            experiment_run_reference = interfaces_appconfig.ExperimentRunReference(
                application_id="applicationId",
                experiment_definition_id="experimentDefinitionId",
                run="run"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__28e2f223b2494895547329eaf38a924dc3a32f25946f0e1678a9307f068046e3)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument experiment_definition_id", value=experiment_definition_id, expected_type=type_hints["experiment_definition_id"])
            check_type(argname="argument run", value=run, expected_type=type_hints["run"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "experiment_definition_id": experiment_definition_id,
            "run": run,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the ExperimentRun resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def experiment_definition_id(self) -> builtins.str:
        '''The ExperimentDefinitionId of the ExperimentRun resource.'''
        result = self._values.get("experiment_definition_id")
        assert result is not None, "Required property 'experiment_definition_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def run(self) -> builtins.str:
        '''The Run of the ExperimentRun resource.'''
        result = self._values.get("run")
        assert result is not None, "Required property 'run' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExperimentRunReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ExtensionAssociationReference",
    jsii_struct_bases=[],
    name_mapping={
        "extension_association_arn": "extensionAssociationArn",
        "extension_association_id": "extensionAssociationId",
    },
)
class ExtensionAssociationReference:
    def __init__(
        self,
        *,
        extension_association_arn: builtins.str,
        extension_association_id: builtins.str,
    ) -> None:
        '''A reference to a ExtensionAssociation resource.

        :param extension_association_arn: The ARN of the ExtensionAssociation resource.
        :param extension_association_id: The Id of the ExtensionAssociation resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            extension_association_reference = interfaces_appconfig.ExtensionAssociationReference(
                extension_association_arn="extensionAssociationArn",
                extension_association_id="extensionAssociationId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__10652230237f0fd40d5218c4e7677bbb09b1c6ca5ed3c7fc2394c9e2b9d792d3)
            check_type(argname="argument extension_association_arn", value=extension_association_arn, expected_type=type_hints["extension_association_arn"])
            check_type(argname="argument extension_association_id", value=extension_association_id, expected_type=type_hints["extension_association_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "extension_association_arn": extension_association_arn,
            "extension_association_id": extension_association_id,
        }

    @builtins.property
    def extension_association_arn(self) -> builtins.str:
        '''The ARN of the ExtensionAssociation resource.'''
        result = self._values.get("extension_association_arn")
        assert result is not None, "Required property 'extension_association_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def extension_association_id(self) -> builtins.str:
        '''The Id of the ExtensionAssociation resource.'''
        result = self._values.get("extension_association_id")
        assert result is not None, "Required property 'extension_association_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ExtensionAssociationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.ExtensionReference",
    jsii_struct_bases=[],
    name_mapping={"extension_arn": "extensionArn", "extension_id": "extensionId"},
)
class ExtensionReference:
    def __init__(
        self,
        *,
        extension_arn: builtins.str,
        extension_id: builtins.str,
    ) -> None:
        '''A reference to a Extension resource.

        :param extension_arn: The ARN of the Extension resource.
        :param extension_id: The Id of the Extension resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            extension_reference = interfaces_appconfig.ExtensionReference(
                extension_arn="extensionArn",
                extension_id="extensionId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cf99e33e03afa132b00013dc1ec538306dcdc67ccae0e38cfa412052055ea336)
            check_type(argname="argument extension_arn", value=extension_arn, expected_type=type_hints["extension_arn"])
            check_type(argname="argument extension_id", value=extension_id, expected_type=type_hints["extension_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "extension_arn": extension_arn,
            "extension_id": extension_id,
        }

    @builtins.property
    def extension_arn(self) -> builtins.str:
        '''The ARN of the Extension resource.'''
        result = self._values.get("extension_arn")
        assert result is not None, "Required property 'extension_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def extension_id(self) -> builtins.str:
        '''The Id of the Extension resource.'''
        result = self._values.get("extension_id")
        assert result is not None, "Required property 'extension_id' is missing"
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
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.HostedConfigurationVersionReference",
    jsii_struct_bases=[],
    name_mapping={
        "application_id": "applicationId",
        "configuration_profile_id": "configurationProfileId",
        "version_number": "versionNumber",
    },
)
class HostedConfigurationVersionReference:
    def __init__(
        self,
        *,
        application_id: builtins.str,
        configuration_profile_id: builtins.str,
        version_number: builtins.str,
    ) -> None:
        '''A reference to a HostedConfigurationVersion resource.

        :param application_id: The ApplicationId of the HostedConfigurationVersion resource.
        :param configuration_profile_id: The ConfigurationProfileId of the HostedConfigurationVersion resource.
        :param version_number: The VersionNumber of the HostedConfigurationVersion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_appconfig as interfaces_appconfig
            
            hosted_configuration_version_reference = interfaces_appconfig.HostedConfigurationVersionReference(
                application_id="applicationId",
                configuration_profile_id="configurationProfileId",
                version_number="versionNumber"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1125b772c448b6fa13e89374f217c3b5cc8085c39232473151424bcc5ee95e37)
            check_type(argname="argument application_id", value=application_id, expected_type=type_hints["application_id"])
            check_type(argname="argument configuration_profile_id", value=configuration_profile_id, expected_type=type_hints["configuration_profile_id"])
            check_type(argname="argument version_number", value=version_number, expected_type=type_hints["version_number"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "application_id": application_id,
            "configuration_profile_id": configuration_profile_id,
            "version_number": version_number,
        }

    @builtins.property
    def application_id(self) -> builtins.str:
        '''The ApplicationId of the HostedConfigurationVersion resource.'''
        result = self._values.get("application_id")
        assert result is not None, "Required property 'application_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def configuration_profile_id(self) -> builtins.str:
        '''The ConfigurationProfileId of the HostedConfigurationVersion resource.'''
        result = self._values.get("configuration_profile_id")
        assert result is not None, "Required property 'configuration_profile_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def version_number(self) -> builtins.str:
        '''The VersionNumber of the HostedConfigurationVersion resource.'''
        result = self._values.get("version_number")
        assert result is not None, "Required property 'version_number' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "HostedConfigurationVersionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IApplicationRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IApplicationRef"

    @builtins.property
    @jsii.member(jsii_name="applicationRef")
    def application_ref(self) -> "ApplicationReference":
        '''A reference to a Application resource.'''
        return typing.cast("ApplicationReference", jsii.get(self, "applicationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IApplicationRef).__jsii_proxy_class__ = lambda : _IApplicationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IConfigurationProfileRef"
)
class IConfigurationProfileRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ConfigurationProfile.'''

    @builtins.property
    @jsii.member(jsii_name="configurationProfileRef")
    def configuration_profile_ref(self) -> "ConfigurationProfileReference":
        '''A reference to a ConfigurationProfile resource.'''
        ...


class _IConfigurationProfileRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ConfigurationProfile.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IConfigurationProfileRef"

    @builtins.property
    @jsii.member(jsii_name="configurationProfileRef")
    def configuration_profile_ref(self) -> "ConfigurationProfileReference":
        '''A reference to a ConfigurationProfile resource.'''
        return typing.cast("ConfigurationProfileReference", jsii.get(self, "configurationProfileRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IConfigurationProfileRef).__jsii_proxy_class__ = lambda : _IConfigurationProfileRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IDeploymentRef")
class IDeploymentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Deployment.'''

    @builtins.property
    @jsii.member(jsii_name="deploymentRef")
    def deployment_ref(self) -> "DeploymentReference":
        '''A reference to a Deployment resource.'''
        ...


class _IDeploymentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Deployment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IDeploymentRef"

    @builtins.property
    @jsii.member(jsii_name="deploymentRef")
    def deployment_ref(self) -> "DeploymentReference":
        '''A reference to a Deployment resource.'''
        return typing.cast("DeploymentReference", jsii.get(self, "deploymentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeploymentRef).__jsii_proxy_class__ = lambda : _IDeploymentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IDeploymentStrategyRef"
)
class IDeploymentStrategyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a DeploymentStrategy.'''

    @builtins.property
    @jsii.member(jsii_name="deploymentStrategyRef")
    def deployment_strategy_ref(self) -> "DeploymentStrategyReference":
        '''A reference to a DeploymentStrategy resource.'''
        ...


class _IDeploymentStrategyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a DeploymentStrategy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IDeploymentStrategyRef"

    @builtins.property
    @jsii.member(jsii_name="deploymentStrategyRef")
    def deployment_strategy_ref(self) -> "DeploymentStrategyReference":
        '''A reference to a DeploymentStrategy resource.'''
        return typing.cast("DeploymentStrategyReference", jsii.get(self, "deploymentStrategyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IDeploymentStrategyRef).__jsii_proxy_class__ = lambda : _IDeploymentStrategyRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IEnvironmentRef")
class IEnvironmentRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Environment.'''

    @builtins.property
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "EnvironmentReference":
        '''A reference to a Environment resource.'''
        ...


class _IEnvironmentRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Environment.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IEnvironmentRef"

    @builtins.property
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "EnvironmentReference":
        '''A reference to a Environment resource.'''
        return typing.cast("EnvironmentReference", jsii.get(self, "environmentRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IEnvironmentRef).__jsii_proxy_class__ = lambda : _IEnvironmentRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IExperimentDefinitionRef"
)
class IExperimentDefinitionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ExperimentDefinition.'''

    @builtins.property
    @jsii.member(jsii_name="experimentDefinitionRef")
    def experiment_definition_ref(self) -> "ExperimentDefinitionReference":
        '''A reference to a ExperimentDefinition resource.'''
        ...


class _IExperimentDefinitionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ExperimentDefinition.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IExperimentDefinitionRef"

    @builtins.property
    @jsii.member(jsii_name="experimentDefinitionRef")
    def experiment_definition_ref(self) -> "ExperimentDefinitionReference":
        '''A reference to a ExperimentDefinition resource.'''
        return typing.cast("ExperimentDefinitionReference", jsii.get(self, "experimentDefinitionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExperimentDefinitionRef).__jsii_proxy_class__ = lambda : _IExperimentDefinitionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IExperimentRunRef")
class IExperimentRunRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ExperimentRun.'''

    @builtins.property
    @jsii.member(jsii_name="experimentRunRef")
    def experiment_run_ref(self) -> "ExperimentRunReference":
        '''A reference to a ExperimentRun resource.'''
        ...


class _IExperimentRunRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ExperimentRun.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IExperimentRunRef"

    @builtins.property
    @jsii.member(jsii_name="experimentRunRef")
    def experiment_run_ref(self) -> "ExperimentRunReference":
        '''A reference to a ExperimentRun resource.'''
        return typing.cast("ExperimentRunReference", jsii.get(self, "experimentRunRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExperimentRunRef).__jsii_proxy_class__ = lambda : _IExperimentRunRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IExtensionAssociationRef"
)
class IExtensionAssociationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ExtensionAssociation.'''

    @builtins.property
    @jsii.member(jsii_name="extensionAssociationRef")
    def extension_association_ref(self) -> "ExtensionAssociationReference":
        '''A reference to a ExtensionAssociation resource.'''
        ...


class _IExtensionAssociationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ExtensionAssociation.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IExtensionAssociationRef"

    @builtins.property
    @jsii.member(jsii_name="extensionAssociationRef")
    def extension_association_ref(self) -> "ExtensionAssociationReference":
        '''A reference to a ExtensionAssociation resource.'''
        return typing.cast("ExtensionAssociationReference", jsii.get(self, "extensionAssociationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExtensionAssociationRef).__jsii_proxy_class__ = lambda : _IExtensionAssociationRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IExtensionRef")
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

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IExtensionRef"

    @builtins.property
    @jsii.member(jsii_name="extensionRef")
    def extension_ref(self) -> "ExtensionReference":
        '''A reference to a Extension resource.'''
        return typing.cast("ExtensionReference", jsii.get(self, "extensionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IExtensionRef).__jsii_proxy_class__ = lambda : _IExtensionRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_appconfig.IHostedConfigurationVersionRef"
)
class IHostedConfigurationVersionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a HostedConfigurationVersion.'''

    @builtins.property
    @jsii.member(jsii_name="hostedConfigurationVersionRef")
    def hosted_configuration_version_ref(self) -> "HostedConfigurationVersionReference":
        '''A reference to a HostedConfigurationVersion resource.'''
        ...


class _IHostedConfigurationVersionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a HostedConfigurationVersion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_appconfig.IHostedConfigurationVersionRef"

    @builtins.property
    @jsii.member(jsii_name="hostedConfigurationVersionRef")
    def hosted_configuration_version_ref(self) -> "HostedConfigurationVersionReference":
        '''A reference to a HostedConfigurationVersion resource.'''
        return typing.cast("HostedConfigurationVersionReference", jsii.get(self, "hostedConfigurationVersionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IHostedConfigurationVersionRef).__jsii_proxy_class__ = lambda : _IHostedConfigurationVersionRefProxy


__all__ = [
    "ApplicationReference",
    "ConfigurationProfileReference",
    "DeploymentReference",
    "DeploymentStrategyReference",
    "EnvironmentReference",
    "ExperimentDefinitionReference",
    "ExperimentRunReference",
    "ExtensionAssociationReference",
    "ExtensionReference",
    "HostedConfigurationVersionReference",
    "IApplicationRef",
    "IConfigurationProfileRef",
    "IDeploymentRef",
    "IDeploymentStrategyRef",
    "IEnvironmentRef",
    "IExperimentDefinitionRef",
    "IExperimentRunRef",
    "IExtensionAssociationRef",
    "IExtensionRef",
    "IHostedConfigurationVersionRef",
]

publication.publish()

def _typecheckingstub__7897eb149d1f049c9474b1cc9cde497acc7eef83b557fd5e69865922db577813(
    *,
    application_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__196a649cb6c8bc25d8b70a62cca359e16bc48f7cbc911cefc2c922986a508932(
    *,
    application_id: builtins.str,
    configuration_profile_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c3e55ba941a1da007e8831ae6e5ecb2628164a77f73db6a0cb54cab47f747f15(
    *,
    application_id: builtins.str,
    deployment_number: builtins.str,
    environment_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__026929d86c5cf003577354c6fd4824313f828abc9fa63f8c14581f710b6b7cbb(
    *,
    deployment_strategy_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d864f328e31745137bf18010cdd90ca921175c6eb59dea6ebef0e3cd9f50963f(
    *,
    application_id: builtins.str,
    environment_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__45e65f9608c17d925bc0c900856551c48ebf0888c2a645891a6a8d41f0f14f5d(
    *,
    application_id: builtins.str,
    experiment_definition_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__28e2f223b2494895547329eaf38a924dc3a32f25946f0e1678a9307f068046e3(
    *,
    application_id: builtins.str,
    experiment_definition_id: builtins.str,
    run: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__10652230237f0fd40d5218c4e7677bbb09b1c6ca5ed3c7fc2394c9e2b9d792d3(
    *,
    extension_association_arn: builtins.str,
    extension_association_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cf99e33e03afa132b00013dc1ec538306dcdc67ccae0e38cfa412052055ea336(
    *,
    extension_arn: builtins.str,
    extension_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1125b772c448b6fa13e89374f217c3b5cc8085c39232473151424bcc5ee95e37(
    *,
    application_id: builtins.str,
    configuration_profile_id: builtins.str,
    version_number: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IApplicationRef, IConfigurationProfileRef, IDeploymentRef, IDeploymentStrategyRef, IEnvironmentRef, IExperimentDefinitionRef, IExperimentRunRef, IExtensionAssociationRef, IExtensionRef, IHostedConfigurationVersionRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
