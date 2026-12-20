r'''
# AWS::AmplifyGen3 Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_amplifygen3 as amplifygen3
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for AmplifyGen3 construct libraries](https://constructs.dev/search?q=amplifygen3)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::AmplifyGen3 resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_AmplifyGen3.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::AmplifyGen3](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_AmplifyGen3.html).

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
    import aws_cdk.interfaces.aws_amplifygen3 as _aws_amplifygen3_79e48b5f
    import constructs as _constructs_77d1e7e8
else:

    _aws_amplifygen3_79e48b5f = _LazyImport("aws_cdk.interfaces.aws_amplifygen3")
    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.IAppRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnApp(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp",
):
    '''Resource Type definition for AWS::AmplifyGen3::App, an AWS Amplify Gen 3 app with its production and preview environments.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html
    :cloudformationResource: AWS::AmplifyGen3::App
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        # auth: Any
        
        cfn_app = amplifygen3.CfnApp(self, "MyCfnApp",
            app_name="appName",
            preview_environment=amplifygen3.CfnApp.PrescribedEnvironmentProperty(
                environment_role_arn="environmentRoleArn",
        
                # the properties below are optional
                backend=amplifygen3.CfnApp.EnvironmentBackendProperty(
                    auth=auth,
                    database=amplifygen3.CfnApp.DatabaseConfigProperty(
                        backup_retention_days=123,
                        max_backend_capacity_units=123
                    ),
                    database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    )
                ),
                created_at="createdAt",
                environment_arn="environmentArn",
                environment_name="environmentName",
                environment_role_permission_mode="environmentRolePermissionMode",
                environment_variables=[amplifygen3.CfnApp.EnvironmentVariableProperty(
                    key="key",
                    type="type",
        
                    # the properties below are optional
                    comment="comment",
                    scope="scope",
                    value="value"
                )],
                gradual_rollout_config=amplifygen3.CfnApp.GradualRolloutConfigProperty(
                    preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                        preset="preset"
                    )
                ),
                network_config=amplifygen3.CfnApp.NetworkConfigProperty(
                    build_network_connector_arn="buildNetworkConnectorArn",
                    compute_network_connector_arn="computeNetworkConnectorArn"
                ),
                source_config=amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                    git_source=amplifygen3.CfnApp.GitSourceProperty(
                        branch_match_patterns=["branchMatchPatterns"],
        
                        # the properties below are optional
                        deployment_trigger_events=["deploymentTriggerEvents"]
                    )
                ),
                waf_log_configs=[amplifygen3.CfnApp.WafLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123,
                        scope="scope"
                    ),
                    s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123,
                        scope="scope"
                    )
                )],
                web=amplifygen3.CfnApp.EnvironmentWebProperty(
                    access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    ),
                    environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                        routing_mode="routingMode"
                    ),
                    skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                        cookie_max_age_seconds=123,
                        status="status"
                    )
                )
            ),
            production_environment=amplifygen3.CfnApp.PrescribedEnvironmentProperty(
                environment_role_arn="environmentRoleArn",
        
                # the properties below are optional
                backend=amplifygen3.CfnApp.EnvironmentBackendProperty(
                    auth=auth,
                    database=amplifygen3.CfnApp.DatabaseConfigProperty(
                        backup_retention_days=123,
                        max_backend_capacity_units=123
                    ),
                    database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    )
                ),
                created_at="createdAt",
                environment_arn="environmentArn",
                environment_name="environmentName",
                environment_role_permission_mode="environmentRolePermissionMode",
                environment_variables=[amplifygen3.CfnApp.EnvironmentVariableProperty(
                    key="key",
                    type="type",
        
                    # the properties below are optional
                    comment="comment",
                    scope="scope",
                    value="value"
                )],
                gradual_rollout_config=amplifygen3.CfnApp.GradualRolloutConfigProperty(
                    preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                        preset="preset"
                    )
                ),
                network_config=amplifygen3.CfnApp.NetworkConfigProperty(
                    build_network_connector_arn="buildNetworkConnectorArn",
                    compute_network_connector_arn="computeNetworkConnectorArn"
                ),
                source_config=amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                    git_source=amplifygen3.CfnApp.GitSourceProperty(
                        branch_match_patterns=["branchMatchPatterns"],
        
                        # the properties below are optional
                        deployment_trigger_events=["deploymentTriggerEvents"]
                    )
                ),
                waf_log_configs=[amplifygen3.CfnApp.WafLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123,
                        scope="scope"
                    ),
                    s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123,
                        scope="scope"
                    )
                )],
                web=amplifygen3.CfnApp.EnvironmentWebProperty(
                    access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                            status="status",
        
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    ),
                    environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                        routing_mode="routingMode"
                    ),
                    skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                        cookie_max_age_seconds=123,
                        status="status"
                    )
                )
            ),
        
            # the properties below are optional
            backend=amplifygen3.CfnApp.AppBackendProperty(
                migrations_directory="migrationsDirectory"
            ),
            source_config=amplifygen3.CfnApp.AppSourceConfigProperty(
                git_hub_source=amplifygen3.CfnApp.GitHubSourceProperty(
                    production_branch="productionBranch",
                    repository_url="repositoryUrl"
                ),
                git_lab_source=amplifygen3.CfnApp.GitLabSourceProperty(
                    owner="owner",
                    production_branch="productionBranch",
                    repository_url="repositoryUrl"
                )
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            web=amplifygen3.CfnApp.AppWebProperty(
                build_config=amplifygen3.CfnApp.BuildConfigProperty(
                    build_command="buildCommand",
                    install_command="installCommand",
                    output_directory="outputDirectory",
        
                    # the properties below are optional
                    root_directory="rootDirectory"
                )
            )
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        app_name: builtins.str,
        preview_environment: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.PrescribedEnvironmentProperty", typing.Dict[builtins.str, typing.Any]]],
        production_environment: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.PrescribedEnvironmentProperty", typing.Dict[builtins.str, typing.Any]]],
        backend: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppBackendProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        source_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppSourceConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        web: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppWebProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::App``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param app_name: The name of the app.
        :param preview_environment: Configuration of one of the two environments that every app has.
        :param production_environment: Configuration of one of the two environments that every app has.
        :param backend: The app's backend. An empty object adds a backend with default settings. Removing it deletes the backend and its data.
        :param source_config: The Git repository the app builds from. Specify exactly one source.
        :param tags: Tags to apply to the resource.
        :param web: Web hosting settings for the app.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7e98b4855b9062641e69ca9c2ea4e340a00a9813df2e437a306df8013c62ad97)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnAppProps(
            app_name=app_name,
            preview_environment=preview_environment,
            production_environment=production_environment,
            backend=backend,
            source_config=source_config,
            tags=tags,
            web=web,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForApp")
    @builtins.classmethod
    def arn_for_app(cls, resource: "_aws_amplifygen3_79e48b5f.IAppRef") -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d0c3d135026eff59316543c441782673e4d68cd2b5f945d892ca3b7cf5cca2d4)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForApp", [resource]))

    @jsii.member(jsii_name="isCfnApp")
    @builtins.classmethod
    def is_cfn_app(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnApp.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8cea12433b4195fa271b2aec67aa169ef07e3ea737e5c936e8deb1c2cfb298f2)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnApp", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3de6bfd35f3ed00e36260eefedfb2af20b6a33c35643a813db6609f764d54f11)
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
            type_hints = cached_type_hints(_typecheckingstub__60ce6d2fb57518b5e76aa16bb7b2cad0e0b389b0978ec6316387f715e91481a9)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="appRef")
    def app_ref(self) -> "_aws_amplifygen3_79e48b5f.AppReference":
        '''A reference to a App resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.AppReference", jsii.get(self, "appRef"))

    @builtins.property
    @jsii.member(jsii_name="attrAppArn")
    def attr_app_arn(self) -> builtins.str:
        '''The ARN of the app.

        :cloudformationAttribute: AppArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAppArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''When the app was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrPreviewEnvironmentBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_preview_environment_backend_database_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: PreviewEnvironment.Backend.DatabaseLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPreviewEnvironmentBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn"))

    @builtins.property
    @jsii.member(jsii_name="attrPreviewEnvironmentCreatedAt")
    def attr_preview_environment_created_at(self) -> builtins.str:
        '''When the environment was created.

        :cloudformationAttribute: PreviewEnvironment.CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPreviewEnvironmentCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrPreviewEnvironmentEnvironmentArn")
    def attr_preview_environment_environment_arn(self) -> builtins.str:
        '''The ARN of the environment.

        :cloudformationAttribute: PreviewEnvironment.EnvironmentArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPreviewEnvironmentEnvironmentArn"))

    @builtins.property
    @jsii.member(jsii_name="attrPreviewEnvironmentEnvironmentName")
    def attr_preview_environment_environment_name(self) -> builtins.str:
        '''The name of the environment.

        :cloudformationAttribute: PreviewEnvironment.EnvironmentName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPreviewEnvironmentEnvironmentName"))

    @builtins.property
    @jsii.member(jsii_name="attrPreviewEnvironmentWebAccessLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_preview_environment_web_access_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: PreviewEnvironment.Web.AccessLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPreviewEnvironmentWebAccessLogConfigCloudWatchLogsConfigLogGroupArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductionEnvironmentBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_production_environment_backend_database_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: ProductionEnvironment.Backend.DatabaseLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductionEnvironmentBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductionEnvironmentCreatedAt")
    def attr_production_environment_created_at(self) -> builtins.str:
        '''When the environment was created.

        :cloudformationAttribute: ProductionEnvironment.CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductionEnvironmentCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrProductionEnvironmentEnvironmentArn")
    def attr_production_environment_environment_arn(self) -> builtins.str:
        '''The ARN of the environment.

        :cloudformationAttribute: ProductionEnvironment.EnvironmentArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductionEnvironmentEnvironmentArn"))

    @builtins.property
    @jsii.member(jsii_name="attrProductionEnvironmentEnvironmentName")
    def attr_production_environment_environment_name(self) -> builtins.str:
        '''The name of the environment.

        :cloudformationAttribute: ProductionEnvironment.EnvironmentName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductionEnvironmentEnvironmentName"))

    @builtins.property
    @jsii.member(jsii_name="attrProductionEnvironmentWebAccessLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_production_environment_web_access_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: ProductionEnvironment.Web.AccessLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProductionEnvironmentWebAccessLogConfigCloudWatchLogsConfigLogGroupArn"))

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
    @jsii.member(jsii_name="appName")
    def app_name(self) -> builtins.str:
        '''The name of the app.'''
        return typing.cast(builtins.str, jsii.get(self, "appName"))

    @app_name.setter
    def app_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7269772b8e5ae795954f8cea9ee18acb7e220d9513a6b969ee391a0c1e079d7a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "appName", value)

    @builtins.property
    @jsii.member(jsii_name="previewEnvironment")
    def preview_environment(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"]:
        '''Configuration of one of the two environments that every app has.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"], jsii.get(self, "previewEnvironment"))

    @preview_environment.setter
    def preview_environment(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e2854b68f9e7ed7e080e36700fb8075ee0fd062a98849c549e352f97ce85b058)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "previewEnvironment", value)

    @builtins.property
    @jsii.member(jsii_name="productionEnvironment")
    def production_environment(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"]:
        '''Configuration of one of the two environments that every app has.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"], jsii.get(self, "productionEnvironment"))

    @production_environment.setter
    def production_environment(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4024ead83d1c3cfb4271a6129e457f48f3da437806de61c4e21697a2722be592)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "productionEnvironment", value)

    @builtins.property
    @jsii.member(jsii_name="backend")
    def backend(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppBackendProperty"]]:
        '''The app's backend.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppBackendProperty"]], jsii.get(self, "backend"))

    @backend.setter
    def backend(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppBackendProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cabbbc7bad0845c90f06eb22af4a83bd188e84b81880dd75824459c7d722fc83)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "backend", value)

    @builtins.property
    @jsii.member(jsii_name="sourceConfig")
    def source_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppSourceConfigProperty"]]:
        '''The Git repository the app builds from.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppSourceConfigProperty"]], jsii.get(self, "sourceConfig"))

    @source_config.setter
    def source_config(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppSourceConfigProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__382e0810b674a736d95d86d1725e6dd3c5ffb1c50224c6822431c45ef5dbbbc5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "sourceConfig", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__299d52880d0f3ea133d4ee42496e3820c7e7c5bf299ca1251b7a9cb5c35602c4)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="web")
    def web(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppWebProperty"]]:
        '''Web hosting settings for the app.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppWebProperty"]], jsii.get(self, "web"))

    @web.setter
    def web(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppWebProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0f6eaf097541a259dd3764428f43881f4fb46ef4132b13e086108919327a392a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "web", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
        },
    )
    class AccessLogCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of access logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogcloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_cloud_watch_logs_config_property = amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0101e6258039aa931f4641e649f1cf87340391ceeadb875aba179fcfea8047b6)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-app-accesslogcloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-app-accesslogcloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-app-accesslogcloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AccessLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class AccessLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AccessLogCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AccessLogS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Access log delivery settings.

            :param cloud_watch_logs_config: Delivery of access logs to CloudWatch Logs.
            :param s3_config: Delivery of access logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_config_property = amplifygen3.CfnApp.AccessLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__57c7f7269978a8e2ad6e138e5b6f158a679a904bde0631817748a5973a17ea3b)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogCloudWatchLogsConfigProperty"]]:
            '''Delivery of access logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogconfig.html#cfn-amplifygen3-app-accesslogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogS3ConfigProperty"]]:
            '''Delivery of access logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogconfig.html#cfn-amplifygen3-app-accesslogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AccessLogS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
        },
    )
    class AccessLogS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of access logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogs3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_s3_config_property = amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__443b06b72577c1ef3a88469e3aae966b1a5514102d470a1b1c298b491e781013)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogs3config.html#cfn-amplifygen3-app-accesslogs3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogs3config.html#cfn-amplifygen3-app-accesslogs3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-accesslogs3config.html#cfn-amplifygen3-app-accesslogs3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AppBackendProperty",
        jsii_struct_bases=[],
        name_mapping={"migrations_directory": "migrationsDirectory"},
    )
    class AppBackendProperty:
        def __init__(
            self,
            *,
            migrations_directory: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The app's backend.

            An empty object adds a backend with default settings. Removing it deletes the backend and its data.

            :param migrations_directory: Where the migration files are, as a path from the root of the source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appbackend.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                app_backend_property = amplifygen3.CfnApp.AppBackendProperty(
                    migrations_directory="migrationsDirectory"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__49205f04e8915239a671023f4234c03fb718c301d36ab789b96dd941ec5b6e98)
                check_type(argname="argument migrations_directory", value=migrations_directory, expected_type=type_hints["migrations_directory"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if migrations_directory is not None:
                self._values["migrations_directory"] = migrations_directory

        @builtins.property
        def migrations_directory(self) -> typing.Optional[builtins.str]:
            '''Where the migration files are, as a path from the root of the source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appbackend.html#cfn-amplifygen3-app-appbackend-migrationsdirectory
            '''
            result = self._values.get("migrations_directory")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AppBackendProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AppSourceConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "git_hub_source": "gitHubSource",
            "git_lab_source": "gitLabSource",
        },
    )
    class AppSourceConfigProperty:
        def __init__(
            self,
            *,
            git_hub_source: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.GitHubSourceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            git_lab_source: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.GitLabSourceProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The Git repository the app builds from.

            Specify exactly one source.

            :param git_hub_source: A GitHub repository source.
            :param git_lab_source: A GitLab repository source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appsourceconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                app_source_config_property = amplifygen3.CfnApp.AppSourceConfigProperty(
                    git_hub_source=amplifygen3.CfnApp.GitHubSourceProperty(
                        production_branch="productionBranch",
                        repository_url="repositoryUrl"
                    ),
                    git_lab_source=amplifygen3.CfnApp.GitLabSourceProperty(
                        owner="owner",
                        production_branch="productionBranch",
                        repository_url="repositoryUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b55e121a45ca635bdc5d2277906dd3a60411662aabff1053a0021fd54376a4e3)
                check_type(argname="argument git_hub_source", value=git_hub_source, expected_type=type_hints["git_hub_source"])
                check_type(argname="argument git_lab_source", value=git_lab_source, expected_type=type_hints["git_lab_source"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if git_hub_source is not None:
                self._values["git_hub_source"] = git_hub_source
            if git_lab_source is not None:
                self._values["git_lab_source"] = git_lab_source

        @builtins.property
        def git_hub_source(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitHubSourceProperty"]]:
            '''A GitHub repository source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appsourceconfig.html#cfn-amplifygen3-app-appsourceconfig-githubsource
            '''
            result = self._values.get("git_hub_source")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitHubSourceProperty"]], result)

        @builtins.property
        def git_lab_source(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitLabSourceProperty"]]:
            '''A GitLab repository source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appsourceconfig.html#cfn-amplifygen3-app-appsourceconfig-gitlabsource
            '''
            result = self._values.get("git_lab_source")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitLabSourceProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AppSourceConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.AppWebProperty",
        jsii_struct_bases=[],
        name_mapping={"build_config": "buildConfig"},
    )
    class AppWebProperty:
        def __init__(
            self,
            *,
            build_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.BuildConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Web hosting settings for the app.

            :param build_config: How the app's frontend is built.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appweb.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                app_web_property = amplifygen3.CfnApp.AppWebProperty(
                    build_config=amplifygen3.CfnApp.BuildConfigProperty(
                        build_command="buildCommand",
                        install_command="installCommand",
                        output_directory="outputDirectory",
                
                        # the properties below are optional
                        root_directory="rootDirectory"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1f5c25d5caf3f48f7b649ec653647e720dec30bb81405dbb804240ea9c715565)
                check_type(argname="argument build_config", value=build_config, expected_type=type_hints["build_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if build_config is not None:
                self._values["build_config"] = build_config

        @builtins.property
        def build_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.BuildConfigProperty"]]:
            '''How the app's frontend is built.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-appweb.html#cfn-amplifygen3-app-appweb-buildconfig
            '''
            result = self._values.get("build_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.BuildConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AppWebProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.BuildConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "build_command": "buildCommand",
            "install_command": "installCommand",
            "output_directory": "outputDirectory",
            "root_directory": "rootDirectory",
        },
    )
    class BuildConfigProperty:
        def __init__(
            self,
            *,
            build_command: builtins.str,
            install_command: builtins.str,
            output_directory: builtins.str,
            root_directory: typing.Optional[builtins.str] = None,
        ) -> None:
            '''How the app's frontend is built.

            :param build_command: The command that builds the app.
            :param install_command: The command that installs dependencies.
            :param output_directory: The directory that the build writes its output to.
            :param root_directory: The directory, relative to the repository root, that the build runs in.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-buildconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                build_config_property = amplifygen3.CfnApp.BuildConfigProperty(
                    build_command="buildCommand",
                    install_command="installCommand",
                    output_directory="outputDirectory",
                
                    # the properties below are optional
                    root_directory="rootDirectory"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3310072f73cfcbc91eb3b3269cb6651bdb2fbfb6d0e4bf2224bc7c12a9943fda)
                check_type(argname="argument build_command", value=build_command, expected_type=type_hints["build_command"])
                check_type(argname="argument install_command", value=install_command, expected_type=type_hints["install_command"])
                check_type(argname="argument output_directory", value=output_directory, expected_type=type_hints["output_directory"])
                check_type(argname="argument root_directory", value=root_directory, expected_type=type_hints["root_directory"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "build_command": build_command,
                "install_command": install_command,
                "output_directory": output_directory,
            }
            if root_directory is not None:
                self._values["root_directory"] = root_directory

        @builtins.property
        def build_command(self) -> builtins.str:
            '''The command that builds the app.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-buildconfig.html#cfn-amplifygen3-app-buildconfig-buildcommand
            '''
            result = self._values.get("build_command")
            assert result is not None, "Required property 'build_command' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def install_command(self) -> builtins.str:
            '''The command that installs dependencies.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-buildconfig.html#cfn-amplifygen3-app-buildconfig-installcommand
            '''
            result = self._values.get("install_command")
            assert result is not None, "Required property 'install_command' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def output_directory(self) -> builtins.str:
            '''The directory that the build writes its output to.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-buildconfig.html#cfn-amplifygen3-app-buildconfig-outputdirectory
            '''
            result = self._values.get("output_directory")
            assert result is not None, "Required property 'output_directory' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def root_directory(self) -> typing.Optional[builtins.str]:
            '''The directory, relative to the repository root, that the build runs in.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-buildconfig.html#cfn-amplifygen3-app-buildconfig-rootdirectory
            '''
            result = self._values.get("root_directory")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "BuildConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
        },
    )
    class DatabaseCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of database logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databasecloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_cloud_watch_logs_config_property = amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4e9d3d23908ec97a411b069ec0b09998a200624476b645be7554c443965f6f80)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databasecloudwatchlogsconfig.html#cfn-amplifygen3-app-databasecloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databasecloudwatchlogsconfig.html#cfn-amplifygen3-app-databasecloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databasecloudwatchlogsconfig.html#cfn-amplifygen3-app-databasecloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.DatabaseConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "backup_retention_days": "backupRetentionDays",
            "max_backend_capacity_units": "maxBackendCapacityUnits",
        },
    )
    class DatabaseConfigProperty:
        def __init__(
            self,
            *,
            backup_retention_days: typing.Optional[jsii.Number] = None,
            max_backend_capacity_units: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Database settings for the environment's backend.

            :param backup_retention_days: The number of days to keep database backups.
            :param max_backend_capacity_units: The maximum backend capacity units.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaseconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_config_property = amplifygen3.CfnApp.DatabaseConfigProperty(
                    backup_retention_days=123,
                    max_backend_capacity_units=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9e378501792940ea74fc2e8632d7ae2e1f53543bb5ae2f1084296ddbded9c401)
                check_type(argname="argument backup_retention_days", value=backup_retention_days, expected_type=type_hints["backup_retention_days"])
                check_type(argname="argument max_backend_capacity_units", value=max_backend_capacity_units, expected_type=type_hints["max_backend_capacity_units"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_retention_days is not None:
                self._values["backup_retention_days"] = backup_retention_days
            if max_backend_capacity_units is not None:
                self._values["max_backend_capacity_units"] = max_backend_capacity_units

        @builtins.property
        def backup_retention_days(self) -> typing.Optional[jsii.Number]:
            '''The number of days to keep database backups.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaseconfig.html#cfn-amplifygen3-app-databaseconfig-backupretentiondays
            '''
            result = self._values.get("backup_retention_days")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def max_backend_capacity_units(self) -> typing.Optional[jsii.Number]:
            '''The maximum backend capacity units.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaseconfig.html#cfn-amplifygen3-app-databaseconfig-maxbackendcapacityunits
            '''
            result = self._values.get("max_backend_capacity_units")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.DatabaseLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class DatabaseLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.DatabaseCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.DatabaseS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Database log delivery settings.

            :param cloud_watch_logs_config: Delivery of database logs to CloudWatch Logs.
            :param s3_config: Delivery of database logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaselogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_log_config_property = amplifygen3.CfnApp.DatabaseLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__41d7843b886326387ab11466976d16250ab568c9e48ae0db6792c72f848a5f7b)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseCloudWatchLogsConfigProperty"]]:
            '''Delivery of database logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaselogconfig.html#cfn-amplifygen3-app-databaselogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseS3ConfigProperty"]]:
            '''Delivery of database logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databaselogconfig.html#cfn-amplifygen3-app-databaselogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.DatabaseS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
        },
    )
    class DatabaseS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of database logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databases3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_s3_config_property = amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__603c72d04048a6bad6edcd1f3e4ed53a3ef9b48e3a1be2b761e9edfb307c1937)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databases3config.html#cfn-amplifygen3-app-databases3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databases3config.html#cfn-amplifygen3-app-databases3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-databases3config.html#cfn-amplifygen3-app-databases3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.EnvironmentAliasConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"routing_mode": "routingMode"},
    )
    class EnvironmentAliasConfigProperty:
        def __init__(
            self,
            *,
            routing_mode: typing.Optional[builtins.str] = None,
        ) -> None:
            '''How the environment alias routes traffic.

            :param routing_mode: The routing mode.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentaliasconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_alias_config_property = amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                    routing_mode="routingMode"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f5961bb9b32cd461a8b7d93c79f92668d35787dc5be1ad433177f3fd4e69e22e)
                check_type(argname="argument routing_mode", value=routing_mode, expected_type=type_hints["routing_mode"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if routing_mode is not None:
                self._values["routing_mode"] = routing_mode

        @builtins.property
        def routing_mode(self) -> typing.Optional[builtins.str]:
            '''The routing mode.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentaliasconfig.html#cfn-amplifygen3-app-environmentaliasconfig-routingmode
            '''
            result = self._values.get("routing_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentAliasConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.EnvironmentBackendProperty",
        jsii_struct_bases=[],
        name_mapping={
            "auth": "auth",
            "database": "database",
            "database_log_config": "databaseLogConfig",
        },
    )
    class EnvironmentBackendProperty:
        def __init__(
            self,
            *,
            auth: typing.Any = None,
            database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.DatabaseConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            database_log_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.DatabaseLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Backend settings for the environment.

            :param auth: The authentication configuration document.
            :param database: Database settings for the environment's backend.
            :param database_log_config: Database log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentbackend.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                # auth: Any
                
                environment_backend_property = amplifygen3.CfnApp.EnvironmentBackendProperty(
                    auth=auth,
                    database=amplifygen3.CfnApp.DatabaseConfigProperty(
                        backup_retention_days=123,
                        max_backend_capacity_units=123
                    ),
                    database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__db759dd4c60984dd7384634cd0dee1d76533ca73a1a48ab5d5824774147e893d)
                check_type(argname="argument auth", value=auth, expected_type=type_hints["auth"])
                check_type(argname="argument database", value=database, expected_type=type_hints["database"])
                check_type(argname="argument database_log_config", value=database_log_config, expected_type=type_hints["database_log_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if auth is not None:
                self._values["auth"] = auth
            if database is not None:
                self._values["database"] = database
            if database_log_config is not None:
                self._values["database_log_config"] = database_log_config

        @builtins.property
        def auth(self) -> typing.Any:
            '''The authentication configuration document.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentbackend.html#cfn-amplifygen3-app-environmentbackend-auth
            '''
            result = self._values.get("auth")
            return typing.cast(typing.Any, result)

        @builtins.property
        def database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseConfigProperty"]]:
            '''Database settings for the environment's backend.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentbackend.html#cfn-amplifygen3-app-environmentbackend-database
            '''
            result = self._values.get("database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseConfigProperty"]], result)

        @builtins.property
        def database_log_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseLogConfigProperty"]]:
            '''Database log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentbackend.html#cfn-amplifygen3-app-environmentbackend-databaselogconfig
            '''
            result = self._values.get("database_log_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.DatabaseLogConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentBackendProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.EnvironmentSourceConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"git_source": "gitSource"},
    )
    class EnvironmentSourceConfigProperty:
        def __init__(
            self,
            *,
            git_source: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.GitSourceProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''The source configuration of the environment.

            :param git_source: The Git branches the environment deploys from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentsourceconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_source_config_property = amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                    git_source=amplifygen3.CfnApp.GitSourceProperty(
                        branch_match_patterns=["branchMatchPatterns"],
                
                        # the properties below are optional
                        deployment_trigger_events=["deploymentTriggerEvents"]
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fc9510f8c653bcedef57ebaab74f1c73d337159d804d353613c1bc439f849eae)
                check_type(argname="argument git_source", value=git_source, expected_type=type_hints["git_source"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "git_source": git_source,
            }

        @builtins.property
        def git_source(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitSourceProperty"]:
            '''The Git branches the environment deploys from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentsourceconfig.html#cfn-amplifygen3-app-environmentsourceconfig-gitsource
            '''
            result = self._values.get("git_source")
            assert result is not None, "Required property 'git_source' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GitSourceProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentSourceConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.EnvironmentVariableProperty",
        jsii_struct_bases=[],
        name_mapping={
            "key": "key",
            "type": "type",
            "comment": "comment",
            "scope": "scope",
            "value": "value",
        },
    )
    class EnvironmentVariableProperty:
        def __init__(
            self,
            *,
            key: builtins.str,
            type: builtins.str,
            comment: typing.Optional[builtins.str] = None,
            scope: typing.Optional[builtins.str] = None,
            value: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An environment variable for one of the app's prescribed environments.

            :param key: The name of the environment variable.
            :param type: Whether the value is plaintext or sensitive.
            :param comment: A comment about the environment variable.
            :param scope: Where the environment variable is available.
            :param value: The write-only value of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_variable_property = amplifygen3.CfnApp.EnvironmentVariableProperty(
                    key="key",
                    type="type",
                
                    # the properties below are optional
                    comment="comment",
                    scope="scope",
                    value="value"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1008bafd1d18bbfc7ba6d05f69301afb8da6f4d1a633b1026d93eb93b5ea105c)
                check_type(argname="argument key", value=key, expected_type=type_hints["key"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument comment", value=comment, expected_type=type_hints["comment"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
                check_type(argname="argument value", value=value, expected_type=type_hints["value"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "key": key,
                "type": type,
            }
            if comment is not None:
                self._values["comment"] = comment
            if scope is not None:
                self._values["scope"] = scope
            if value is not None:
                self._values["value"] = value

        @builtins.property
        def key(self) -> builtins.str:
            '''The name of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html#cfn-amplifygen3-app-environmentvariable-key
            '''
            result = self._values.get("key")
            assert result is not None, "Required property 'key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def type(self) -> builtins.str:
            '''Whether the value is plaintext or sensitive.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html#cfn-amplifygen3-app-environmentvariable-type
            '''
            result = self._values.get("type")
            assert result is not None, "Required property 'type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def comment(self) -> typing.Optional[builtins.str]:
            '''A comment about the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html#cfn-amplifygen3-app-environmentvariable-comment
            '''
            result = self._values.get("comment")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Where the environment variable is available.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html#cfn-amplifygen3-app-environmentvariable-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def value(self) -> typing.Optional[builtins.str]:
            '''The write-only value of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentvariable.html#cfn-amplifygen3-app-environmentvariable-value
            '''
            result = self._values.get("value")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentVariableProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.EnvironmentWebProperty",
        jsii_struct_bases=[],
        name_mapping={
            "access_log_config": "accessLogConfig",
            "environment_alias_config": "environmentAliasConfig",
            "skew_protection_config": "skewProtectionConfig",
        },
    )
    class EnvironmentWebProperty:
        def __init__(
            self,
            *,
            access_log_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AccessLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            environment_alias_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.EnvironmentAliasConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            skew_protection_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.SkewProtectionConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Web hosting settings for the environment.

            :param access_log_config: Access log delivery settings.
            :param environment_alias_config: How the environment alias routes traffic.
            :param skew_protection_config: Skew protection settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentweb.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_web_property = amplifygen3.CfnApp.EnvironmentWebProperty(
                    access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    ),
                    environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                        routing_mode="routingMode"
                    ),
                    skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                        cookie_max_age_seconds=123,
                        status="status"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__371e38ccb7a6ddad4d208edf073d1391248b06c5a050c189ed408fe460024c69)
                check_type(argname="argument access_log_config", value=access_log_config, expected_type=type_hints["access_log_config"])
                check_type(argname="argument environment_alias_config", value=environment_alias_config, expected_type=type_hints["environment_alias_config"])
                check_type(argname="argument skew_protection_config", value=skew_protection_config, expected_type=type_hints["skew_protection_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if access_log_config is not None:
                self._values["access_log_config"] = access_log_config
            if environment_alias_config is not None:
                self._values["environment_alias_config"] = environment_alias_config
            if skew_protection_config is not None:
                self._values["skew_protection_config"] = skew_protection_config

        @builtins.property
        def access_log_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogConfigProperty"]]:
            '''Access log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentweb.html#cfn-amplifygen3-app-environmentweb-accesslogconfig
            '''
            result = self._values.get("access_log_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AccessLogConfigProperty"]], result)

        @builtins.property
        def environment_alias_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentAliasConfigProperty"]]:
            '''How the environment alias routes traffic.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentweb.html#cfn-amplifygen3-app-environmentweb-environmentaliasconfig
            '''
            result = self._values.get("environment_alias_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentAliasConfigProperty"]], result)

        @builtins.property
        def skew_protection_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.SkewProtectionConfigProperty"]]:
            '''Skew protection settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-environmentweb.html#cfn-amplifygen3-app-environmentweb-skewprotectionconfig
            '''
            result = self._values.get("skew_protection_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.SkewProtectionConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentWebProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.GitHubSourceProperty",
        jsii_struct_bases=[],
        name_mapping={
            "production_branch": "productionBranch",
            "repository_url": "repositoryUrl",
        },
    )
    class GitHubSourceProperty:
        def __init__(
            self,
            *,
            production_branch: builtins.str,
            repository_url: builtins.str,
        ) -> None:
            '''A GitHub repository source.

            :param production_branch: The branch that the production environment deploys. CreateApp uses it only to set the branch patterns of the production and preview environments; the app does not keep it.
            :param repository_url: The URL of the repository.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-githubsource.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                git_hub_source_property = amplifygen3.CfnApp.GitHubSourceProperty(
                    production_branch="productionBranch",
                    repository_url="repositoryUrl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3f10c55621b1e6cf24aa267391c458f0b450f72d040e5a89354520f616a5ec22)
                check_type(argname="argument production_branch", value=production_branch, expected_type=type_hints["production_branch"])
                check_type(argname="argument repository_url", value=repository_url, expected_type=type_hints["repository_url"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "production_branch": production_branch,
                "repository_url": repository_url,
            }

        @builtins.property
        def production_branch(self) -> builtins.str:
            '''The branch that the production environment deploys.

            CreateApp uses it only to set the branch patterns of the production and preview environments; the app does not keep it.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-githubsource.html#cfn-amplifygen3-app-githubsource-productionbranch
            '''
            result = self._values.get("production_branch")
            assert result is not None, "Required property 'production_branch' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def repository_url(self) -> builtins.str:
            '''The URL of the repository.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-githubsource.html#cfn-amplifygen3-app-githubsource-repositoryurl
            '''
            result = self._values.get("repository_url")
            assert result is not None, "Required property 'repository_url' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GitHubSourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.GitLabSourceProperty",
        jsii_struct_bases=[],
        name_mapping={
            "owner": "owner",
            "production_branch": "productionBranch",
            "repository_url": "repositoryUrl",
        },
    )
    class GitLabSourceProperty:
        def __init__(
            self,
            *,
            owner: builtins.str,
            production_branch: builtins.str,
            repository_url: builtins.str,
        ) -> None:
            '''A GitLab repository source.

            :param owner: The owner of the repository.
            :param production_branch: The branch that the production environment deploys. CreateApp uses it only to set the branch patterns of the production and preview environments; the app does not keep it.
            :param repository_url: The URL of the repository.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitlabsource.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                git_lab_source_property = amplifygen3.CfnApp.GitLabSourceProperty(
                    owner="owner",
                    production_branch="productionBranch",
                    repository_url="repositoryUrl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bb7241d0286562a7e70556b42a097569fa60ce5fd71a05152547e6c2f8972717)
                check_type(argname="argument owner", value=owner, expected_type=type_hints["owner"])
                check_type(argname="argument production_branch", value=production_branch, expected_type=type_hints["production_branch"])
                check_type(argname="argument repository_url", value=repository_url, expected_type=type_hints["repository_url"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "owner": owner,
                "production_branch": production_branch,
                "repository_url": repository_url,
            }

        @builtins.property
        def owner(self) -> builtins.str:
            '''The owner of the repository.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitlabsource.html#cfn-amplifygen3-app-gitlabsource-owner
            '''
            result = self._values.get("owner")
            assert result is not None, "Required property 'owner' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def production_branch(self) -> builtins.str:
            '''The branch that the production environment deploys.

            CreateApp uses it only to set the branch patterns of the production and preview environments; the app does not keep it.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitlabsource.html#cfn-amplifygen3-app-gitlabsource-productionbranch
            '''
            result = self._values.get("production_branch")
            assert result is not None, "Required property 'production_branch' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def repository_url(self) -> builtins.str:
            '''The URL of the repository.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitlabsource.html#cfn-amplifygen3-app-gitlabsource-repositoryurl
            '''
            result = self._values.get("repository_url")
            assert result is not None, "Required property 'repository_url' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GitLabSourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.GitSourceProperty",
        jsii_struct_bases=[],
        name_mapping={
            "branch_match_patterns": "branchMatchPatterns",
            "deployment_trigger_events": "deploymentTriggerEvents",
        },
    )
    class GitSourceProperty:
        def __init__(
            self,
            *,
            branch_match_patterns: typing.Sequence[builtins.str],
            deployment_trigger_events: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''The Git branches the environment deploys from.

            :param branch_match_patterns: Patterns of the branches that the environment deploys.
            :param deployment_trigger_events: The Git events that start a deployment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitsource.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                git_source_property = amplifygen3.CfnApp.GitSourceProperty(
                    branch_match_patterns=["branchMatchPatterns"],
                
                    # the properties below are optional
                    deployment_trigger_events=["deploymentTriggerEvents"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__69989aba68d7ee5907963a86526179bd84ff45cd78bf0b235bf2bb5eaf42258b)
                check_type(argname="argument branch_match_patterns", value=branch_match_patterns, expected_type=type_hints["branch_match_patterns"])
                check_type(argname="argument deployment_trigger_events", value=deployment_trigger_events, expected_type=type_hints["deployment_trigger_events"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "branch_match_patterns": branch_match_patterns,
            }
            if deployment_trigger_events is not None:
                self._values["deployment_trigger_events"] = deployment_trigger_events

        @builtins.property
        def branch_match_patterns(self) -> typing.List[builtins.str]:
            '''Patterns of the branches that the environment deploys.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitsource.html#cfn-amplifygen3-app-gitsource-branchmatchpatterns
            '''
            result = self._values.get("branch_match_patterns")
            assert result is not None, "Required property 'branch_match_patterns' is missing"
            return typing.cast(typing.List[builtins.str], result)

        @builtins.property
        def deployment_trigger_events(
            self,
        ) -> typing.Optional[typing.List[builtins.str]]:
            '''The Git events that start a deployment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gitsource.html#cfn-amplifygen3-app-gitsource-deploymenttriggerevents
            '''
            result = self._values.get("deployment_trigger_events")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GitSourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.GradualRolloutConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"preset_config": "presetConfig"},
    )
    class GradualRolloutConfigProperty:
        def __init__(
            self,
            *,
            preset_config: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.PresetConfigProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''How deployments roll out to the environment.

            :param preset_config: A preset gradual rollout strategy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gradualrolloutconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                gradual_rollout_config_property = amplifygen3.CfnApp.GradualRolloutConfigProperty(
                    preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                        preset="preset"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b8bb8eba9a023843a664eacf475a75f8ae146a8b12665d3953eeba17b252ff36)
                check_type(argname="argument preset_config", value=preset_config, expected_type=type_hints["preset_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "preset_config": preset_config,
            }

        @builtins.property
        def preset_config(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PresetConfigProperty"]:
            '''A preset gradual rollout strategy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-gradualrolloutconfig.html#cfn-amplifygen3-app-gradualrolloutconfig-presetconfig
            '''
            result = self._values.get("preset_config")
            assert result is not None, "Required property 'preset_config' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PresetConfigProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GradualRolloutConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.NetworkConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "build_network_connector_arn": "buildNetworkConnectorArn",
            "compute_network_connector_arn": "computeNetworkConnectorArn",
        },
    )
    class NetworkConfigProperty:
        def __init__(
            self,
            *,
            build_network_connector_arn: typing.Optional[builtins.str] = None,
            compute_network_connector_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The network connectors that the environment's build and runtime compute use.

            :param build_network_connector_arn: The ARN of the network connector that builds use.
            :param compute_network_connector_arn: The ARN of the network connector that runtime compute uses.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-networkconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                network_config_property = amplifygen3.CfnApp.NetworkConfigProperty(
                    build_network_connector_arn="buildNetworkConnectorArn",
                    compute_network_connector_arn="computeNetworkConnectorArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f56b408760c79971da28d389b42739f5f64400a2c60751e7be212e9a7f31f2a5)
                check_type(argname="argument build_network_connector_arn", value=build_network_connector_arn, expected_type=type_hints["build_network_connector_arn"])
                check_type(argname="argument compute_network_connector_arn", value=compute_network_connector_arn, expected_type=type_hints["compute_network_connector_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if build_network_connector_arn is not None:
                self._values["build_network_connector_arn"] = build_network_connector_arn
            if compute_network_connector_arn is not None:
                self._values["compute_network_connector_arn"] = compute_network_connector_arn

        @builtins.property
        def build_network_connector_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the network connector that builds use.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-networkconfig.html#cfn-amplifygen3-app-networkconfig-buildnetworkconnectorarn
            '''
            result = self._values.get("build_network_connector_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def compute_network_connector_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the network connector that runtime compute uses.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-networkconfig.html#cfn-amplifygen3-app-networkconfig-computenetworkconnectorarn
            '''
            result = self._values.get("compute_network_connector_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NetworkConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.PrescribedEnvironmentProperty",
        jsii_struct_bases=[],
        name_mapping={
            "environment_role_arn": "environmentRoleArn",
            "backend": "backend",
            "created_at": "createdAt",
            "environment_arn": "environmentArn",
            "environment_name": "environmentName",
            "environment_role_permission_mode": "environmentRolePermissionMode",
            "environment_variables": "environmentVariables",
            "gradual_rollout_config": "gradualRolloutConfig",
            "network_config": "networkConfig",
            "source_config": "sourceConfig",
            "waf_log_configs": "wafLogConfigs",
            "web": "web",
        },
    )
    class PrescribedEnvironmentProperty:
        def __init__(
            self,
            *,
            environment_role_arn: builtins.str,
            backend: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.EnvironmentBackendProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            created_at: typing.Optional[builtins.str] = None,
            environment_arn: typing.Optional[builtins.str] = None,
            environment_name: typing.Optional[builtins.str] = None,
            environment_role_permission_mode: typing.Optional[builtins.str] = None,
            environment_variables: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.EnvironmentVariableProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
            gradual_rollout_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.GradualRolloutConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            network_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.NetworkConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            source_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.EnvironmentSourceConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            waf_log_configs: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.WafLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
            web: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.EnvironmentWebProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Configuration of one of the two environments that every app has.

            :param environment_role_arn: The ARN of the IAM role that the environment's compute assumes.
            :param backend: Backend settings for the environment.
            :param created_at: When the environment was created.
            :param environment_arn: The ARN of the environment.
            :param environment_name: The name of the environment.
            :param environment_role_permission_mode: SCOPED limits the role with session policies; FULL assumes it with its full permissions.
            :param environment_variables: Environment variables for the environment. Changes take effect on the next deployment.
            :param gradual_rollout_config: How deployments roll out to the environment.
            :param network_config: The network connectors that the environment's build and runtime compute use.
            :param source_config: The source configuration of the environment.
            :param waf_log_configs: WAF log delivery settings.
            :param web: Web hosting settings for the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                # auth: Any
                
                prescribed_environment_property = amplifygen3.CfnApp.PrescribedEnvironmentProperty(
                    environment_role_arn="environmentRoleArn",
                
                    # the properties below are optional
                    backend=amplifygen3.CfnApp.EnvironmentBackendProperty(
                        auth=auth,
                        database=amplifygen3.CfnApp.DatabaseConfigProperty(
                            backup_retention_days=123,
                            max_backend_capacity_units=123
                        ),
                        database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                                status="status",
                
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                                status="status",
                
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        )
                    ),
                    created_at="createdAt",
                    environment_arn="environmentArn",
                    environment_name="environmentName",
                    environment_role_permission_mode="environmentRolePermissionMode",
                    environment_variables=[amplifygen3.CfnApp.EnvironmentVariableProperty(
                        key="key",
                        type="type",
                
                        # the properties below are optional
                        comment="comment",
                        scope="scope",
                        value="value"
                    )],
                    gradual_rollout_config=amplifygen3.CfnApp.GradualRolloutConfigProperty(
                        preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                            preset="preset"
                        )
                    ),
                    network_config=amplifygen3.CfnApp.NetworkConfigProperty(
                        build_network_connector_arn="buildNetworkConnectorArn",
                        compute_network_connector_arn="computeNetworkConnectorArn"
                    ),
                    source_config=amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                        git_source=amplifygen3.CfnApp.GitSourceProperty(
                            branch_match_patterns=["branchMatchPatterns"],
                
                            # the properties below are optional
                            deployment_trigger_events=["deploymentTriggerEvents"]
                        )
                    ),
                    waf_log_configs=[amplifygen3.CfnApp.WafLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123,
                            scope="scope"
                        ),
                        s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123,
                            scope="scope"
                        )
                    )],
                    web=amplifygen3.CfnApp.EnvironmentWebProperty(
                        access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                                status="status",
                
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                                status="status",
                
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        ),
                        environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                            routing_mode="routingMode"
                        ),
                        skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                            cookie_max_age_seconds=123,
                            status="status"
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__92c7b106fb5eb19cf0390a4bae306a75d578c3bd86a27bcee2b711cde4ebb6b4)
                check_type(argname="argument environment_role_arn", value=environment_role_arn, expected_type=type_hints["environment_role_arn"])
                check_type(argname="argument backend", value=backend, expected_type=type_hints["backend"])
                check_type(argname="argument created_at", value=created_at, expected_type=type_hints["created_at"])
                check_type(argname="argument environment_arn", value=environment_arn, expected_type=type_hints["environment_arn"])
                check_type(argname="argument environment_name", value=environment_name, expected_type=type_hints["environment_name"])
                check_type(argname="argument environment_role_permission_mode", value=environment_role_permission_mode, expected_type=type_hints["environment_role_permission_mode"])
                check_type(argname="argument environment_variables", value=environment_variables, expected_type=type_hints["environment_variables"])
                check_type(argname="argument gradual_rollout_config", value=gradual_rollout_config, expected_type=type_hints["gradual_rollout_config"])
                check_type(argname="argument network_config", value=network_config, expected_type=type_hints["network_config"])
                check_type(argname="argument source_config", value=source_config, expected_type=type_hints["source_config"])
                check_type(argname="argument waf_log_configs", value=waf_log_configs, expected_type=type_hints["waf_log_configs"])
                check_type(argname="argument web", value=web, expected_type=type_hints["web"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "environment_role_arn": environment_role_arn,
            }
            if backend is not None:
                self._values["backend"] = backend
            if created_at is not None:
                self._values["created_at"] = created_at
            if environment_arn is not None:
                self._values["environment_arn"] = environment_arn
            if environment_name is not None:
                self._values["environment_name"] = environment_name
            if environment_role_permission_mode is not None:
                self._values["environment_role_permission_mode"] = environment_role_permission_mode
            if environment_variables is not None:
                self._values["environment_variables"] = environment_variables
            if gradual_rollout_config is not None:
                self._values["gradual_rollout_config"] = gradual_rollout_config
            if network_config is not None:
                self._values["network_config"] = network_config
            if source_config is not None:
                self._values["source_config"] = source_config
            if waf_log_configs is not None:
                self._values["waf_log_configs"] = waf_log_configs
            if web is not None:
                self._values["web"] = web

        @builtins.property
        def environment_role_arn(self) -> builtins.str:
            '''The ARN of the IAM role that the environment's compute assumes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-environmentrolearn
            '''
            result = self._values.get("environment_role_arn")
            assert result is not None, "Required property 'environment_role_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def backend(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentBackendProperty"]]:
            '''Backend settings for the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-backend
            '''
            result = self._values.get("backend")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentBackendProperty"]], result)

        @builtins.property
        def created_at(self) -> typing.Optional[builtins.str]:
            '''When the environment was created.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-createdat
            '''
            result = self._values.get("created_at")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def environment_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-environmentarn
            '''
            result = self._values.get("environment_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def environment_name(self) -> typing.Optional[builtins.str]:
            '''The name of the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-environmentname
            '''
            result = self._values.get("environment_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def environment_role_permission_mode(self) -> typing.Optional[builtins.str]:
            '''SCOPED limits the role with session policies;

            FULL assumes it with its full permissions.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-environmentrolepermissionmode
            '''
            result = self._values.get("environment_role_permission_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def environment_variables(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentVariableProperty"]]]]:
            '''Environment variables for the environment.

            Changes take effect on the next deployment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-environmentvariables
            '''
            result = self._values.get("environment_variables")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentVariableProperty"]]]], result)

        @builtins.property
        def gradual_rollout_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GradualRolloutConfigProperty"]]:
            '''How deployments roll out to the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-gradualrolloutconfig
            '''
            result = self._values.get("gradual_rollout_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.GradualRolloutConfigProperty"]], result)

        @builtins.property
        def network_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.NetworkConfigProperty"]]:
            '''The network connectors that the environment's build and runtime compute use.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-networkconfig
            '''
            result = self._values.get("network_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.NetworkConfigProperty"]], result)

        @builtins.property
        def source_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentSourceConfigProperty"]]:
            '''The source configuration of the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-sourceconfig
            '''
            result = self._values.get("source_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentSourceConfigProperty"]], result)

        @builtins.property
        def waf_log_configs(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafLogConfigProperty"]]]]:
            '''WAF log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-waflogconfigs
            '''
            result = self._values.get("waf_log_configs")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafLogConfigProperty"]]]], result)

        @builtins.property
        def web(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentWebProperty"]]:
            '''Web hosting settings for the environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-prescribedenvironment.html#cfn-amplifygen3-app-prescribedenvironment-web
            '''
            result = self._values.get("web")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.EnvironmentWebProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PrescribedEnvironmentProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.PresetConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"preset": "preset"},
    )
    class PresetConfigProperty:
        def __init__(self, *, preset: builtins.str) -> None:
            '''A preset gradual rollout strategy.

            :param preset: The rollout preset.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-presetconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                preset_config_property = amplifygen3.CfnApp.PresetConfigProperty(
                    preset="preset"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0624ca781e35ccd44c4c9e8085594dc84361cf1b54294dacf792432fd0ecad1d)
                check_type(argname="argument preset", value=preset, expected_type=type_hints["preset"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "preset": preset,
            }

        @builtins.property
        def preset(self) -> builtins.str:
            '''The rollout preset.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-presetconfig.html#cfn-amplifygen3-app-presetconfig-preset
            '''
            result = self._values.get("preset")
            assert result is not None, "Required property 'preset' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PresetConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.SkewProtectionConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cookie_max_age_seconds": "cookieMaxAgeSeconds",
            "status": "status",
        },
    )
    class SkewProtectionConfigProperty:
        def __init__(
            self,
            *,
            cookie_max_age_seconds: typing.Optional[jsii.Number] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Skew protection settings.

            :param cookie_max_age_seconds: The maximum age of the skew protection cookie, in seconds.
            :param status: Whether skew protection is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-skewprotectionconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                skew_protection_config_property = amplifygen3.CfnApp.SkewProtectionConfigProperty(
                    cookie_max_age_seconds=123,
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b0e3eefe7883fb18f84a63be5a283b91ed11e3be8b03b0ef1ce41ac0d835e24e)
                check_type(argname="argument cookie_max_age_seconds", value=cookie_max_age_seconds, expected_type=type_hints["cookie_max_age_seconds"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cookie_max_age_seconds is not None:
                self._values["cookie_max_age_seconds"] = cookie_max_age_seconds
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def cookie_max_age_seconds(self) -> typing.Optional[jsii.Number]:
            '''The maximum age of the skew protection cookie, in seconds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-skewprotectionconfig.html#cfn-amplifygen3-app-skewprotectionconfig-cookiemaxageseconds
            '''
            result = self._values.get("cookie_max_age_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''Whether skew protection is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-skewprotectionconfig.html#cfn-amplifygen3-app-skewprotectionconfig-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SkewProtectionConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
            "scope": "scope",
        },
    )
    class WafCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
            scope: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Delivery of WAF logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.
            :param scope: Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_cloud_watch_logs_config_property = amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123,
                    scope="scope"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8bde8d53dad69efbe1f15f343a82f66388c47575af8c288f802f75d897168d89)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate
            if scope is not None:
                self._values["scope"] = scope

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.html#cfn-amplifygen3-app-wafcloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.html#cfn-amplifygen3-app-wafcloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.html#cfn-amplifygen3-app-wafcloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.html#cfn-amplifygen3-app-wafcloudwatchlogsconfig-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.WafLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class WafLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.WafCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.WafS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''WAF log delivery settings.

            :param cloud_watch_logs_config: Delivery of WAF logs to CloudWatch Logs.
            :param s3_config: Delivery of WAF logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-waflogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_log_config_property = amplifygen3.CfnApp.WafLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123,
                        scope="scope"
                    ),
                    s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123,
                        scope="scope"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e3aa1a7ebea0bec09f0ec59fae152dab8fa0c19cb96830e661d207a15bfcfbf8)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafCloudWatchLogsConfigProperty"]]:
            '''Delivery of WAF logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-waflogconfig.html#cfn-amplifygen3-app-waflogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafS3ConfigProperty"]]:
            '''Delivery of WAF logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-waflogconfig.html#cfn-amplifygen3-app-waflogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.WafS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnApp.WafS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
            "scope": "scope",
        },
    )
    class WafS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
            scope: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Delivery of WAF logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.
            :param scope: Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafs3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_s3_config_property = amplifygen3.CfnApp.WafS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123,
                    scope="scope"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6a8d2492c77a7605e3e53fbc024d8e3da35a5ac159cf517724fec93755a0d2d4)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate
            if scope is not None:
                self._values["scope"] = scope

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafs3config.html#cfn-amplifygen3-app-wafs3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafs3config.html#cfn-amplifygen3-app-wafs3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafs3config.html#cfn-amplifygen3-app-wafs3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-app-wafs3config.html#cfn-amplifygen3-app-wafs3config-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnAppProps",
    jsii_struct_bases=[],
    name_mapping={
        "app_name": "appName",
        "preview_environment": "previewEnvironment",
        "production_environment": "productionEnvironment",
        "backend": "backend",
        "source_config": "sourceConfig",
        "tags": "tags",
        "web": "web",
    },
)
class CfnAppProps:
    def __init__(
        self,
        *,
        app_name: builtins.str,
        preview_environment: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.PrescribedEnvironmentProperty", typing.Dict[builtins.str, typing.Any]]],
        production_environment: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.PrescribedEnvironmentProperty", typing.Dict[builtins.str, typing.Any]]],
        backend: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppBackendProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        source_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppSourceConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        web: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnApp.AppWebProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnApp``.

        :param app_name: The name of the app.
        :param preview_environment: Configuration of one of the two environments that every app has.
        :param production_environment: Configuration of one of the two environments that every app has.
        :param backend: The app's backend. An empty object adds a backend with default settings. Removing it deletes the backend and its data.
        :param source_config: The Git repository the app builds from. Specify exactly one source.
        :param tags: Tags to apply to the resource.
        :param web: Web hosting settings for the app.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            # auth: Any
            
            cfn_app_props = amplifygen3.CfnAppProps(
                app_name="appName",
                preview_environment=amplifygen3.CfnApp.PrescribedEnvironmentProperty(
                    environment_role_arn="environmentRoleArn",
            
                    # the properties below are optional
                    backend=amplifygen3.CfnApp.EnvironmentBackendProperty(
                        auth=auth,
                        database=amplifygen3.CfnApp.DatabaseConfigProperty(
                            backup_retention_days=123,
                            max_backend_capacity_units=123
                        ),
                        database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        )
                    ),
                    created_at="createdAt",
                    environment_arn="environmentArn",
                    environment_name="environmentName",
                    environment_role_permission_mode="environmentRolePermissionMode",
                    environment_variables=[amplifygen3.CfnApp.EnvironmentVariableProperty(
                        key="key",
                        type="type",
            
                        # the properties below are optional
                        comment="comment",
                        scope="scope",
                        value="value"
                    )],
                    gradual_rollout_config=amplifygen3.CfnApp.GradualRolloutConfigProperty(
                        preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                            preset="preset"
                        )
                    ),
                    network_config=amplifygen3.CfnApp.NetworkConfigProperty(
                        build_network_connector_arn="buildNetworkConnectorArn",
                        compute_network_connector_arn="computeNetworkConnectorArn"
                    ),
                    source_config=amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                        git_source=amplifygen3.CfnApp.GitSourceProperty(
                            branch_match_patterns=["branchMatchPatterns"],
            
                            # the properties below are optional
                            deployment_trigger_events=["deploymentTriggerEvents"]
                        )
                    ),
                    waf_log_configs=[amplifygen3.CfnApp.WafLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123,
                            scope="scope"
                        ),
                        s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123,
                            scope="scope"
                        )
                    )],
                    web=amplifygen3.CfnApp.EnvironmentWebProperty(
                        access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        ),
                        environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                            routing_mode="routingMode"
                        ),
                        skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                            cookie_max_age_seconds=123,
                            status="status"
                        )
                    )
                ),
                production_environment=amplifygen3.CfnApp.PrescribedEnvironmentProperty(
                    environment_role_arn="environmentRoleArn",
            
                    # the properties below are optional
                    backend=amplifygen3.CfnApp.EnvironmentBackendProperty(
                        auth=auth,
                        database=amplifygen3.CfnApp.DatabaseConfigProperty(
                            backup_retention_days=123,
                            max_backend_capacity_units=123
                        ),
                        database_log_config=amplifygen3.CfnApp.DatabaseLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.DatabaseCloudWatchLogsConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.DatabaseS3ConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        )
                    ),
                    created_at="createdAt",
                    environment_arn="environmentArn",
                    environment_name="environmentName",
                    environment_role_permission_mode="environmentRolePermissionMode",
                    environment_variables=[amplifygen3.CfnApp.EnvironmentVariableProperty(
                        key="key",
                        type="type",
            
                        # the properties below are optional
                        comment="comment",
                        scope="scope",
                        value="value"
                    )],
                    gradual_rollout_config=amplifygen3.CfnApp.GradualRolloutConfigProperty(
                        preset_config=amplifygen3.CfnApp.PresetConfigProperty(
                            preset="preset"
                        )
                    ),
                    network_config=amplifygen3.CfnApp.NetworkConfigProperty(
                        build_network_connector_arn="buildNetworkConnectorArn",
                        compute_network_connector_arn="computeNetworkConnectorArn"
                    ),
                    source_config=amplifygen3.CfnApp.EnvironmentSourceConfigProperty(
                        git_source=amplifygen3.CfnApp.GitSourceProperty(
                            branch_match_patterns=["branchMatchPatterns"],
            
                            # the properties below are optional
                            deployment_trigger_events=["deploymentTriggerEvents"]
                        )
                    ),
                    waf_log_configs=[amplifygen3.CfnApp.WafLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnApp.WafCloudWatchLogsConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123,
                            scope="scope"
                        ),
                        s3_config=amplifygen3.CfnApp.WafS3ConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123,
                            scope="scope"
                        )
                    )],
                    web=amplifygen3.CfnApp.EnvironmentWebProperty(
                        access_log_config=amplifygen3.CfnApp.AccessLogConfigProperty(
                            cloud_watch_logs_config=amplifygen3.CfnApp.AccessLogCloudWatchLogsConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                log_group_arn="logGroupArn",
                                sampling_rate=123
                            ),
                            s3_config=amplifygen3.CfnApp.AccessLogS3ConfigProperty(
                                status="status",
            
                                # the properties below are optional
                                bucket_arn="bucketArn",
                                sampling_rate=123
                            )
                        ),
                        environment_alias_config=amplifygen3.CfnApp.EnvironmentAliasConfigProperty(
                            routing_mode="routingMode"
                        ),
                        skew_protection_config=amplifygen3.CfnApp.SkewProtectionConfigProperty(
                            cookie_max_age_seconds=123,
                            status="status"
                        )
                    )
                ),
            
                # the properties below are optional
                backend=amplifygen3.CfnApp.AppBackendProperty(
                    migrations_directory="migrationsDirectory"
                ),
                source_config=amplifygen3.CfnApp.AppSourceConfigProperty(
                    git_hub_source=amplifygen3.CfnApp.GitHubSourceProperty(
                        production_branch="productionBranch",
                        repository_url="repositoryUrl"
                    ),
                    git_lab_source=amplifygen3.CfnApp.GitLabSourceProperty(
                        owner="owner",
                        production_branch="productionBranch",
                        repository_url="repositoryUrl"
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                web=amplifygen3.CfnApp.AppWebProperty(
                    build_config=amplifygen3.CfnApp.BuildConfigProperty(
                        build_command="buildCommand",
                        install_command="installCommand",
                        output_directory="outputDirectory",
            
                        # the properties below are optional
                        root_directory="rootDirectory"
                    )
                )
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f47317d45f928e4d9ccd5ee65a2bc0f5af892d77cf5af7fb5686f95a447dde4b)
            check_type(argname="argument app_name", value=app_name, expected_type=type_hints["app_name"])
            check_type(argname="argument preview_environment", value=preview_environment, expected_type=type_hints["preview_environment"])
            check_type(argname="argument production_environment", value=production_environment, expected_type=type_hints["production_environment"])
            check_type(argname="argument backend", value=backend, expected_type=type_hints["backend"])
            check_type(argname="argument source_config", value=source_config, expected_type=type_hints["source_config"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument web", value=web, expected_type=type_hints["web"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_name": app_name,
            "preview_environment": preview_environment,
            "production_environment": production_environment,
        }
        if backend is not None:
            self._values["backend"] = backend
        if source_config is not None:
            self._values["source_config"] = source_config
        if tags is not None:
            self._values["tags"] = tags
        if web is not None:
            self._values["web"] = web

    @builtins.property
    def app_name(self) -> builtins.str:
        '''The name of the app.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-appname
        '''
        result = self._values.get("app_name")
        assert result is not None, "Required property 'app_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def preview_environment(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"]:
        '''Configuration of one of the two environments that every app has.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-previewenvironment
        '''
        result = self._values.get("preview_environment")
        assert result is not None, "Required property 'preview_environment' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"], result)

    @builtins.property
    def production_environment(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"]:
        '''Configuration of one of the two environments that every app has.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-productionenvironment
        '''
        result = self._values.get("production_environment")
        assert result is not None, "Required property 'production_environment' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.PrescribedEnvironmentProperty"], result)

    @builtins.property
    def backend(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppBackendProperty"]]:
        '''The app's backend.

        An empty object adds a backend with default settings. Removing it deletes the backend and its data.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-backend
        '''
        result = self._values.get("backend")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppBackendProperty"]], result)

    @builtins.property
    def source_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppSourceConfigProperty"]]:
        '''The Git repository the app builds from.

        Specify exactly one source.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-sourceconfig
        '''
        result = self._values.get("source_config")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppSourceConfigProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def web(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppWebProperty"]]:
        '''Web hosting settings for the app.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-app.html#cfn-amplifygen3-app-web
        '''
        result = self._values.get("web")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnApp.AppWebProperty"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnAppProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.IDomainAssociationRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnDomainAssociation(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnDomainAssociation",
):
    '''Resource Type definition for AWS::AmplifyGen3::DomainAssociation, a custom domain of an AWS Amplify Gen 3 app.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html
    :cloudformationResource: AWS::AmplifyGen3::DomainAssociation
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        cfn_domain_association = amplifygen3.CfnDomainAssociation(self, "MyCfnDomainAssociation",
            app_name="appName",
            dns_management_type="dnsManagementType",
            domain_name="domainName",
            routing=amplifygen3.CfnDomainAssociation.RoutingProperty(
                alias=amplifygen3.CfnDomainAssociation.AliasRoutingProperty(
                    alias_arn="aliasArn"
                ),
                redirect=amplifygen3.CfnDomainAssociation.RedirectRoutingProperty(
                    status_code="statusCode",
                    target_url="targetUrl"
                )
            ),
        
            # the properties below are optional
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
        app_name: builtins.str,
        dns_management_type: builtins.str,
        domain_name: builtins.str,
        routing: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnDomainAssociation.RoutingProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::DomainAssociation``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param app_name: The name of the app.
        :param dns_management_type: Who manages the domain's DNS records. ROUTE_53: the service creates them in a Route 53 hosted zone of the account. MANUAL: the customer creates the records. NS_DELEGATION: the service creates a hosted zone and the customer delegates the domain to its name servers.
        :param domain_name: The custom domain name.
        :param routing: Where requests for the domain go. Specify exactly one of Alias and Redirect.
        :param tags: Tags to apply to the resource.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__025abfea75b1df0dca22cc1d394c089363c0be62dba9450ba0a592a8e99c5aca)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnDomainAssociationProps(
            app_name=app_name,
            dns_management_type=dns_management_type,
            domain_name=domain_name,
            routing=routing,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForDomainAssociation")
    @builtins.classmethod
    def arn_for_domain_association(
        cls,
        resource: "_aws_amplifygen3_79e48b5f.IDomainAssociationRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7ffcd12d3c3675557e3904c971310db857b6a6f97fefdb1d7875cf0ed4e554fa)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForDomainAssociation", [resource]))

    @jsii.member(jsii_name="isCfnDomainAssociation")
    @builtins.classmethod
    def is_cfn_domain_association(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnDomainAssociation.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__834de0bdc553dfe0d9f15e57b94e677608dfac909891b5d0999718b456dce27b)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnDomainAssociation", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__176a0743282b3ce14bd88b815852466a01182090657b54149f3444921be45859)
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
            type_hints = cached_type_hints(_typecheckingstub__2260d083db7ce68ed8d2e9f7d2f374a8ad9f2d03b7b1e00fa9d942c048ee8d24)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''When the domain association was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrDomainAssociationArn")
    def attr_domain_association_arn(self) -> builtins.str:
        '''The ARN of the domain association.

        :cloudformationAttribute: DomainAssociationArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDomainAssociationArn"))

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
    @jsii.member(jsii_name="domainAssociationRef")
    def domain_association_ref(
        self,
    ) -> "_aws_amplifygen3_79e48b5f.DomainAssociationReference":
        '''A reference to a DomainAssociation resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.DomainAssociationReference", jsii.get(self, "domainAssociationRef"))

    @builtins.property
    @jsii.member(jsii_name="appName")
    def app_name(self) -> builtins.str:
        '''The name of the app.'''
        return typing.cast(builtins.str, jsii.get(self, "appName"))

    @app_name.setter
    def app_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a76bb4afdf9a0f0c464c5952f54d60a63c13f13eeca010653cb03b70009bf32e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "appName", value)

    @builtins.property
    @jsii.member(jsii_name="dnsManagementType")
    def dns_management_type(self) -> builtins.str:
        '''Who manages the domain's DNS records.'''
        return typing.cast(builtins.str, jsii.get(self, "dnsManagementType"))

    @dns_management_type.setter
    def dns_management_type(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__36e6d9403d04b5d042f3938e0d6b758768cddc4caba2a17640124fa2e7c1a748)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dnsManagementType", value)

    @builtins.property
    @jsii.member(jsii_name="domainName")
    def domain_name(self) -> builtins.str:
        '''The custom domain name.'''
        return typing.cast(builtins.str, jsii.get(self, "domainName"))

    @domain_name.setter
    def domain_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8a7780b4e45a10852194ce61c37f5e73f0164f34ceb05d40701ab34ca9b4a0c3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "domainName", value)

    @builtins.property
    @jsii.member(jsii_name="routing")
    def routing(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RoutingProperty"]:
        '''Where requests for the domain go.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RoutingProperty"], jsii.get(self, "routing"))

    @routing.setter
    def routing(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RoutingProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__565c45605558d63f24db5558b7ee5b771672d7a78c13d478ec5e62e0904b6e97)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "routing", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d7360f034af3c72f0e51355e236ac5e8e7ea14d2a10e79d1d3b1d46ceb82df1b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnDomainAssociation.AliasRoutingProperty",
        jsii_struct_bases=[],
        name_mapping={"alias_arn": "aliasArn"},
    )
    class AliasRoutingProperty:
        def __init__(self, *, alias_arn: builtins.str) -> None:
            '''Routes the domain to an alias of an environment.

            :param alias_arn: The ARN of the alias.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-aliasrouting.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                alias_routing_property = amplifygen3.CfnDomainAssociation.AliasRoutingProperty(
                    alias_arn="aliasArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b3e819b2b9b97581be1e91ad900c780d8175829a8509c7ad34845ab0cf3ae920)
                check_type(argname="argument alias_arn", value=alias_arn, expected_type=type_hints["alias_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "alias_arn": alias_arn,
            }

        @builtins.property
        def alias_arn(self) -> builtins.str:
            '''The ARN of the alias.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-aliasrouting.html#cfn-amplifygen3-domainassociation-aliasrouting-aliasarn
            '''
            result = self._values.get("alias_arn")
            assert result is not None, "Required property 'alias_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AliasRoutingProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnDomainAssociation.RedirectRoutingProperty",
        jsii_struct_bases=[],
        name_mapping={"status_code": "statusCode", "target_url": "targetUrl"},
    )
    class RedirectRoutingProperty:
        def __init__(
            self,
            *,
            status_code: builtins.str,
            target_url: builtins.str,
        ) -> None:
            '''Redirects requests for the domain to a URL.

            :param status_code: The HTTP status code of the redirect.
            :param target_url: The URL to redirect to.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-redirectrouting.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                redirect_routing_property = amplifygen3.CfnDomainAssociation.RedirectRoutingProperty(
                    status_code="statusCode",
                    target_url="targetUrl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__41ac1adb2c2ea2251d74993db0371b40320a946ad1a154c2b62288fdf345936c)
                check_type(argname="argument status_code", value=status_code, expected_type=type_hints["status_code"])
                check_type(argname="argument target_url", value=target_url, expected_type=type_hints["target_url"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status_code": status_code,
                "target_url": target_url,
            }

        @builtins.property
        def status_code(self) -> builtins.str:
            '''The HTTP status code of the redirect.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-redirectrouting.html#cfn-amplifygen3-domainassociation-redirectrouting-statuscode
            '''
            result = self._values.get("status_code")
            assert result is not None, "Required property 'status_code' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def target_url(self) -> builtins.str:
            '''The URL to redirect to.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-redirectrouting.html#cfn-amplifygen3-domainassociation-redirectrouting-targeturl
            '''
            result = self._values.get("target_url")
            assert result is not None, "Required property 'target_url' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "RedirectRoutingProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnDomainAssociation.RoutingProperty",
        jsii_struct_bases=[],
        name_mapping={"alias": "alias", "redirect": "redirect"},
    )
    class RoutingProperty:
        def __init__(
            self,
            *,
            alias: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnDomainAssociation.AliasRoutingProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            redirect: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnDomainAssociation.RedirectRoutingProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Where requests for the domain go.

            Specify exactly one of Alias and Redirect.

            :param alias: Routes the domain to an alias of an environment.
            :param redirect: Redirects requests for the domain to a URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-routing.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                routing_property = amplifygen3.CfnDomainAssociation.RoutingProperty(
                    alias=amplifygen3.CfnDomainAssociation.AliasRoutingProperty(
                        alias_arn="aliasArn"
                    ),
                    redirect=amplifygen3.CfnDomainAssociation.RedirectRoutingProperty(
                        status_code="statusCode",
                        target_url="targetUrl"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__3e811c9b9efc2a2b713263c3269369250756e8555979f108363e9fe40d724933)
                check_type(argname="argument alias", value=alias, expected_type=type_hints["alias"])
                check_type(argname="argument redirect", value=redirect, expected_type=type_hints["redirect"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if alias is not None:
                self._values["alias"] = alias
            if redirect is not None:
                self._values["redirect"] = redirect

        @builtins.property
        def alias(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.AliasRoutingProperty"]]:
            '''Routes the domain to an alias of an environment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-routing.html#cfn-amplifygen3-domainassociation-routing-alias
            '''
            result = self._values.get("alias")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.AliasRoutingProperty"]], result)

        @builtins.property
        def redirect(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RedirectRoutingProperty"]]:
            '''Redirects requests for the domain to a URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-domainassociation-routing.html#cfn-amplifygen3-domainassociation-routing-redirect
            '''
            result = self._values.get("redirect")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RedirectRoutingProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "RoutingProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnDomainAssociationProps",
    jsii_struct_bases=[],
    name_mapping={
        "app_name": "appName",
        "dns_management_type": "dnsManagementType",
        "domain_name": "domainName",
        "routing": "routing",
        "tags": "tags",
    },
)
class CfnDomainAssociationProps:
    def __init__(
        self,
        *,
        app_name: builtins.str,
        dns_management_type: builtins.str,
        domain_name: builtins.str,
        routing: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnDomainAssociation.RoutingProperty", typing.Dict[builtins.str, typing.Any]]],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnDomainAssociation``.

        :param app_name: The name of the app.
        :param dns_management_type: Who manages the domain's DNS records. ROUTE_53: the service creates them in a Route 53 hosted zone of the account. MANUAL: the customer creates the records. NS_DELEGATION: the service creates a hosted zone and the customer delegates the domain to its name servers.
        :param domain_name: The custom domain name.
        :param routing: Where requests for the domain go. Specify exactly one of Alias and Redirect.
        :param tags: Tags to apply to the resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            cfn_domain_association_props = amplifygen3.CfnDomainAssociationProps(
                app_name="appName",
                dns_management_type="dnsManagementType",
                domain_name="domainName",
                routing=amplifygen3.CfnDomainAssociation.RoutingProperty(
                    alias=amplifygen3.CfnDomainAssociation.AliasRoutingProperty(
                        alias_arn="aliasArn"
                    ),
                    redirect=amplifygen3.CfnDomainAssociation.RedirectRoutingProperty(
                        status_code="statusCode",
                        target_url="targetUrl"
                    )
                ),
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__12dd2fe0abe0c8cf7075e805752fb100ad955c1f1fb66b764e5f1bf7b6e1c48d)
            check_type(argname="argument app_name", value=app_name, expected_type=type_hints["app_name"])
            check_type(argname="argument dns_management_type", value=dns_management_type, expected_type=type_hints["dns_management_type"])
            check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
            check_type(argname="argument routing", value=routing, expected_type=type_hints["routing"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_name": app_name,
            "dns_management_type": dns_management_type,
            "domain_name": domain_name,
            "routing": routing,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def app_name(self) -> builtins.str:
        '''The name of the app.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html#cfn-amplifygen3-domainassociation-appname
        '''
        result = self._values.get("app_name")
        assert result is not None, "Required property 'app_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def dns_management_type(self) -> builtins.str:
        '''Who manages the domain's DNS records.

        ROUTE_53: the service creates them in a Route 53 hosted zone of the account. MANUAL: the customer creates the records. NS_DELEGATION: the service creates a hosted zone and the customer delegates the domain to its name servers.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html#cfn-amplifygen3-domainassociation-dnsmanagementtype
        '''
        result = self._values.get("dns_management_type")
        assert result is not None, "Required property 'dns_management_type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def domain_name(self) -> builtins.str:
        '''The custom domain name.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html#cfn-amplifygen3-domainassociation-domainname
        '''
        result = self._values.get("domain_name")
        assert result is not None, "Required property 'domain_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def routing(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RoutingProperty"]:
        '''Where requests for the domain go.

        Specify exactly one of Alias and Redirect.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html#cfn-amplifygen3-domainassociation-routing
        '''
        result = self._values.get("routing")
        assert result is not None, "Required property 'routing' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnDomainAssociation.RoutingProperty"], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-domainassociation.html#cfn-amplifygen3-domainassociation-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnDomainAssociationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.IEnvironmentRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnEnvironment(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment",
):
    '''Resource Type definition for AWS::AmplifyGen3::Environment, a custom environment of an AWS Amplify Gen 3 app.

    The production and preview environments that every app has are configured on AWS::AmplifyGen3::App.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html
    :cloudformationResource: AWS::AmplifyGen3::Environment
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        # auth: Any
        
        cfn_environment = amplifygen3.CfnEnvironment(self, "MyCfnEnvironment",
            app_name="appName",
            environment_name="environmentName",
            environment_role_arn="environmentRoleArn",
        
            # the properties below are optional
            backend=amplifygen3.CfnEnvironment.EnvironmentBackendProperty(
                auth=auth,
                database=amplifygen3.CfnEnvironment.DatabaseConfigProperty(
                    backup_retention_days=123,
                    max_backend_capacity_units=123
                ),
                database_log_config=amplifygen3.CfnEnvironment.DatabaseLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                )
            ),
            environment_role_permission_mode="environmentRolePermissionMode",
            environment_variables=[amplifygen3.CfnEnvironment.EnvironmentVariableProperty(
                key="key",
                type="type",
        
                # the properties below are optional
                comment="comment",
                scope="scope",
                value="value"
            )],
            gradual_rollout_config=amplifygen3.CfnEnvironment.GradualRolloutConfigProperty(
                preset_config=amplifygen3.CfnEnvironment.PresetConfigProperty(
                    preset="preset"
                )
            ),
            network_config=amplifygen3.CfnEnvironment.NetworkConfigProperty(
                build_network_connector_arn="buildNetworkConnectorArn",
                compute_network_connector_arn="computeNetworkConnectorArn"
            ),
            source_config=amplifygen3.CfnEnvironment.EnvironmentSourceConfigProperty(
                git_source=amplifygen3.CfnEnvironment.GitSourceProperty(
                    branch_match_patterns=["branchMatchPatterns"],
        
                    # the properties below are optional
                    deployment_trigger_events=["deploymentTriggerEvents"]
                )
            ),
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            waf_log_configs=[amplifygen3.CfnEnvironment.WafLogConfigProperty(
                cloud_watch_logs_config=amplifygen3.CfnEnvironment.WafCloudWatchLogsConfigProperty(
                    status="status",
        
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123,
                    scope="scope"
                ),
                s3_config=amplifygen3.CfnEnvironment.WafS3ConfigProperty(
                    status="status",
        
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123,
                    scope="scope"
                )
            )],
            web=amplifygen3.CfnEnvironment.EnvironmentWebProperty(
                access_log_config=amplifygen3.CfnEnvironment.AccessLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty(
                        status="status",
        
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                ),
                environment_alias_config=amplifygen3.CfnEnvironment.EnvironmentAliasConfigProperty(
                    routing_mode="routingMode"
                ),
                skew_protection_config=amplifygen3.CfnEnvironment.SkewProtectionConfigProperty(
                    cookie_max_age_seconds=123,
                    status="status"
                )
            )
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        app_name: builtins.str,
        environment_name: builtins.str,
        environment_role_arn: builtins.str,
        backend: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentBackendProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        environment_role_permission_mode: typing.Optional[builtins.str] = None,
        environment_variables: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentVariableProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        gradual_rollout_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.GradualRolloutConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        network_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.NetworkConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        source_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentSourceConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        waf_log_configs: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.WafLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        web: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentWebProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::Environment``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param app_name: The name of the app the environment belongs to.
        :param environment_name: The name of the environment.
        :param environment_role_arn: The ARN of the IAM role that the environment's compute assumes.
        :param backend: Backend settings for the environment.
        :param environment_role_permission_mode: SCOPED limits the role with session policies; FULL assumes it with its full permissions.
        :param environment_variables: Environment variables for the environment. Changes take effect on the next deployment.
        :param gradual_rollout_config: How deployments roll out to the environment.
        :param network_config: The network connectors that the environment's build and runtime compute use.
        :param source_config: The source configuration of the environment.
        :param tags: Tags to apply to the resource.
        :param waf_log_configs: WAF log delivery settings.
        :param web: Web hosting settings for the environment.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3ae3235908e40e8f92f4ead79737a4777aacc89bd51d767ba439912bb0f963b3)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnEnvironmentProps(
            app_name=app_name,
            environment_name=environment_name,
            environment_role_arn=environment_role_arn,
            backend=backend,
            environment_role_permission_mode=environment_role_permission_mode,
            environment_variables=environment_variables,
            gradual_rollout_config=gradual_rollout_config,
            network_config=network_config,
            source_config=source_config,
            tags=tags,
            waf_log_configs=waf_log_configs,
            web=web,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForEnvironment")
    @builtins.classmethod
    def arn_for_environment(
        cls,
        resource: "_aws_amplifygen3_79e48b5f.IEnvironmentRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__70ab99591f519ac8e50833e8498c8185d2d12b943b5fe8501e66de2c498db860)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForEnvironment", [resource]))

    @jsii.member(jsii_name="isCfnEnvironment")
    @builtins.classmethod
    def is_cfn_environment(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnEnvironment.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f68d57dddcf5de44a839f9bb7f11ab4dc37840533d2f5ef89c81228b055c3772)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnEnvironment", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5b6561d8f47e5d88d4bcf3c2285328a62b23bb0faa8bc59f32ea4b4319457815)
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
            type_hints = cached_type_hints(_typecheckingstub__d4929974d9a37fcf0cb371d02731ac7d2bb0e26329975334836955b36b53a583)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_backend_database_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: Backend.DatabaseLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrBackendDatabaseLogConfigCloudWatchLogsConfigLogGroupArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''When the environment was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrEnvironmentArn")
    def attr_environment_arn(self) -> builtins.str:
        '''The ARN of the environment.

        :cloudformationAttribute: EnvironmentArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrEnvironmentArn"))

    @builtins.property
    @jsii.member(jsii_name="attrType")
    def attr_type(self) -> builtins.str:
        '''The type of the environment.

        Always CUSTOM for this resource.

        :cloudformationAttribute: Type
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrType"))

    @builtins.property
    @jsii.member(jsii_name="attrWebAccessLogConfigCloudWatchLogsConfigLogGroupArn")
    def attr_web_access_log_config_cloud_watch_logs_config_log_group_arn(
        self,
    ) -> builtins.str:
        '''The ARN of the log group that receives the logs.

        :cloudformationAttribute: Web.AccessLogConfig.CloudWatchLogsConfig.LogGroupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrWebAccessLogConfigCloudWatchLogsConfigLogGroupArn"))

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
    @jsii.member(jsii_name="environmentRef")
    def environment_ref(self) -> "_aws_amplifygen3_79e48b5f.EnvironmentReference":
        '''A reference to a Environment resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.EnvironmentReference", jsii.get(self, "environmentRef"))

    @builtins.property
    @jsii.member(jsii_name="appName")
    def app_name(self) -> builtins.str:
        '''The name of the app the environment belongs to.'''
        return typing.cast(builtins.str, jsii.get(self, "appName"))

    @app_name.setter
    def app_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a654370c0ae764dc282527be4abfbc93ee920d4c7d6f1ac48ef0229777d9944a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "appName", value)

    @builtins.property
    @jsii.member(jsii_name="environmentName")
    def environment_name(self) -> builtins.str:
        '''The name of the environment.'''
        return typing.cast(builtins.str, jsii.get(self, "environmentName"))

    @environment_name.setter
    def environment_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__15199e87101bbd3f543d81adcc210ce5eecc6ce3e88a37b3944c85622d9fc64e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentName", value)

    @builtins.property
    @jsii.member(jsii_name="environmentRoleArn")
    def environment_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role that the environment's compute assumes.'''
        return typing.cast(builtins.str, jsii.get(self, "environmentRoleArn"))

    @environment_role_arn.setter
    def environment_role_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__18f32c0cf7fc0bf6c3bc1f886c4d160bf1413af125d8eb84915aaf13a04a77ca)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentRoleArn", value)

    @builtins.property
    @jsii.member(jsii_name="backend")
    def backend(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentBackendProperty"]]:
        '''Backend settings for the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentBackendProperty"]], jsii.get(self, "backend"))

    @backend.setter
    def backend(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentBackendProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ec73db025437a2049bc4f9f0b0d0e1ed06fe730ff4b509333104b2efc6cbb520)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "backend", value)

    @builtins.property
    @jsii.member(jsii_name="environmentRolePermissionMode")
    def environment_role_permission_mode(self) -> typing.Optional[builtins.str]:
        '''SCOPED limits the role with session policies;'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "environmentRolePermissionMode"))

    @environment_role_permission_mode.setter
    def environment_role_permission_mode(
        self,
        value: typing.Optional[builtins.str],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d92a4be05344bca513e09c23bb8b7f00bd03a15bbdce4de7f29e8b522e1c5363)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentRolePermissionMode", value)

    @builtins.property
    @jsii.member(jsii_name="environmentVariables")
    def environment_variables(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentVariableProperty"]]]]:
        '''Environment variables for the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentVariableProperty"]]]], jsii.get(self, "environmentVariables"))

    @environment_variables.setter
    def environment_variables(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentVariableProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e1f6ea4ba8835e3c08a5f886b60f880470f1906c0edb2b7073df694b0bef5c60)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentVariables", value)

    @builtins.property
    @jsii.member(jsii_name="gradualRolloutConfig")
    def gradual_rollout_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GradualRolloutConfigProperty"]]:
        '''How deployments roll out to the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GradualRolloutConfigProperty"]], jsii.get(self, "gradualRolloutConfig"))

    @gradual_rollout_config.setter
    def gradual_rollout_config(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GradualRolloutConfigProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7b78dabe32b6ea1c71647230e0daab32a11257f25291e35073636a8953c84b9b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "gradualRolloutConfig", value)

    @builtins.property
    @jsii.member(jsii_name="networkConfig")
    def network_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.NetworkConfigProperty"]]:
        '''The network connectors that the environment's build and runtime compute use.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.NetworkConfigProperty"]], jsii.get(self, "networkConfig"))

    @network_config.setter
    def network_config(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.NetworkConfigProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__23c63e7dbee07259e5eac7733bde55a735744b3ead93cdc34ccdf9ccdc93b72e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "networkConfig", value)

    @builtins.property
    @jsii.member(jsii_name="sourceConfig")
    def source_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentSourceConfigProperty"]]:
        '''The source configuration of the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentSourceConfigProperty"]], jsii.get(self, "sourceConfig"))

    @source_config.setter
    def source_config(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentSourceConfigProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ffe1b34bcd4e63e5045333da8954ce4baa74c3d0787638004fdf7cd057d55ffb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "sourceConfig", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__143636182275e40a193fb09a7d0a67be5a9b196a449d9e456ed3fd9cba528987)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="wafLogConfigs")
    def waf_log_configs(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafLogConfigProperty"]]]]:
        '''WAF log delivery settings.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafLogConfigProperty"]]]], jsii.get(self, "wafLogConfigs"))

    @waf_log_configs.setter
    def waf_log_configs(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafLogConfigProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__132ca9424f24c1da9f7442284a5b3f6e1a5bb20053de7ca6e7957a6b903e2e51)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "wafLogConfigs", value)

    @builtins.property
    @jsii.member(jsii_name="web")
    def web(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentWebProperty"]]:
        '''Web hosting settings for the environment.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentWebProperty"]], jsii.get(self, "web"))

    @web.setter
    def web(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentWebProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8ed47817c6407606f95afab62575c0bbb528cd9ff05b1744b1eb190a357ce903)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "web", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
        },
    )
    class AccessLogCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of access logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_cloud_watch_logs_config_property = amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__73d4b4992bf8888b1ff7274b46fd8b06dce025a930b9ff11cd8db58b4cb680c6)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.html#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.AccessLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class AccessLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.AccessLogCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.AccessLogS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Access log delivery settings.

            :param cloud_watch_logs_config: Delivery of access logs to CloudWatch Logs.
            :param s3_config: Delivery of access logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_config_property = amplifygen3.CfnEnvironment.AccessLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4c78d1bb29b902987e9559fea97baaabc45a56ddc83b2acbe8ef17a4e1de8ae2)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogCloudWatchLogsConfigProperty"]]:
            '''Delivery of access logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogconfig.html#cfn-amplifygen3-environment-accesslogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogS3ConfigProperty"]]:
            '''Delivery of access logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogconfig.html#cfn-amplifygen3-environment-accesslogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
        },
    )
    class AccessLogS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of access logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogs3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                access_log_s3_config_property = amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__85434a8d79477e992052cb93186fe72d145ac9a0501acd7f9c82be22067c92b5)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogs3config.html#cfn-amplifygen3-environment-accesslogs3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogs3config.html#cfn-amplifygen3-environment-accesslogs3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-accesslogs3config.html#cfn-amplifygen3-environment-accesslogs3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AccessLogS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
        },
    )
    class DatabaseCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of database logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_cloud_watch_logs_config_property = amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7f43816c731c12503ce0ab5f86ccc962176a7f2ebf7c4bcba1b15af36c93148a)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig.html#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig.html#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig.html#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.DatabaseConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "backup_retention_days": "backupRetentionDays",
            "max_backend_capacity_units": "maxBackendCapacityUnits",
        },
    )
    class DatabaseConfigProperty:
        def __init__(
            self,
            *,
            backup_retention_days: typing.Optional[jsii.Number] = None,
            max_backend_capacity_units: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Database settings for the environment's backend.

            :param backup_retention_days: The number of days to keep database backups.
            :param max_backend_capacity_units: The maximum backend capacity units.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaseconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_config_property = amplifygen3.CfnEnvironment.DatabaseConfigProperty(
                    backup_retention_days=123,
                    max_backend_capacity_units=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__4162c2644dc36b102a32e8c67efb89a7acf5998bcc872342c5743e502004dbdb)
                check_type(argname="argument backup_retention_days", value=backup_retention_days, expected_type=type_hints["backup_retention_days"])
                check_type(argname="argument max_backend_capacity_units", value=max_backend_capacity_units, expected_type=type_hints["max_backend_capacity_units"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if backup_retention_days is not None:
                self._values["backup_retention_days"] = backup_retention_days
            if max_backend_capacity_units is not None:
                self._values["max_backend_capacity_units"] = max_backend_capacity_units

        @builtins.property
        def backup_retention_days(self) -> typing.Optional[jsii.Number]:
            '''The number of days to keep database backups.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaseconfig.html#cfn-amplifygen3-environment-databaseconfig-backupretentiondays
            '''
            result = self._values.get("backup_retention_days")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def max_backend_capacity_units(self) -> typing.Optional[jsii.Number]:
            '''The maximum backend capacity units.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaseconfig.html#cfn-amplifygen3-environment-databaseconfig-maxbackendcapacityunits
            '''
            result = self._values.get("max_backend_capacity_units")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.DatabaseLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class DatabaseLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.DatabaseCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.DatabaseS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Database log delivery settings.

            :param cloud_watch_logs_config: Delivery of database logs to CloudWatch Logs.
            :param s3_config: Delivery of database logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaselogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_log_config_property = amplifygen3.CfnEnvironment.DatabaseLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123
                    ),
                    s3_config=amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__629ad1cfc7748aabfc71de6fc5bf50d4a63179767a0ae7e47b4373137de50f44)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseCloudWatchLogsConfigProperty"]]:
            '''Delivery of database logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaselogconfig.html#cfn-amplifygen3-environment-databaselogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseS3ConfigProperty"]]:
            '''Delivery of database logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databaselogconfig.html#cfn-amplifygen3-environment-databaselogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
        },
    )
    class DatabaseS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Delivery of database logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databases3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                database_s3_config_property = amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__abfa1493b4a4aee3c63256e130c64ff20b3848edd9fef5b80fba679fe27291ca)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databases3config.html#cfn-amplifygen3-environment-databases3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databases3config.html#cfn-amplifygen3-environment-databases3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-databases3config.html#cfn-amplifygen3-environment-databases3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.EnvironmentAliasConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"routing_mode": "routingMode"},
    )
    class EnvironmentAliasConfigProperty:
        def __init__(
            self,
            *,
            routing_mode: typing.Optional[builtins.str] = None,
        ) -> None:
            '''How the environment alias routes traffic.

            :param routing_mode: The routing mode.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentaliasconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_alias_config_property = amplifygen3.CfnEnvironment.EnvironmentAliasConfigProperty(
                    routing_mode="routingMode"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7d5aa28016fd920a0c6f5d41b2131e6a3ed3ec3935f24959b5d46f42540e889f)
                check_type(argname="argument routing_mode", value=routing_mode, expected_type=type_hints["routing_mode"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if routing_mode is not None:
                self._values["routing_mode"] = routing_mode

        @builtins.property
        def routing_mode(self) -> typing.Optional[builtins.str]:
            '''The routing mode.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentaliasconfig.html#cfn-amplifygen3-environment-environmentaliasconfig-routingmode
            '''
            result = self._values.get("routing_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentAliasConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.EnvironmentBackendProperty",
        jsii_struct_bases=[],
        name_mapping={
            "auth": "auth",
            "database": "database",
            "database_log_config": "databaseLogConfig",
        },
    )
    class EnvironmentBackendProperty:
        def __init__(
            self,
            *,
            auth: typing.Any = None,
            database: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.DatabaseConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            database_log_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.DatabaseLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Backend settings for the environment.

            :param auth: The authentication configuration document.
            :param database: Database settings for the environment's backend.
            :param database_log_config: Database log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentbackend.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                # auth: Any
                
                environment_backend_property = amplifygen3.CfnEnvironment.EnvironmentBackendProperty(
                    auth=auth,
                    database=amplifygen3.CfnEnvironment.DatabaseConfigProperty(
                        backup_retention_days=123,
                        max_backend_capacity_units=123
                    ),
                    database_log_config=amplifygen3.CfnEnvironment.DatabaseLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c488c15aa32278cad09a03b4c7ad285023bd7da1121ce0d8a13fcc9be98d6cf0)
                check_type(argname="argument auth", value=auth, expected_type=type_hints["auth"])
                check_type(argname="argument database", value=database, expected_type=type_hints["database"])
                check_type(argname="argument database_log_config", value=database_log_config, expected_type=type_hints["database_log_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if auth is not None:
                self._values["auth"] = auth
            if database is not None:
                self._values["database"] = database
            if database_log_config is not None:
                self._values["database_log_config"] = database_log_config

        @builtins.property
        def auth(self) -> typing.Any:
            '''The authentication configuration document.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentbackend.html#cfn-amplifygen3-environment-environmentbackend-auth
            '''
            result = self._values.get("auth")
            return typing.cast(typing.Any, result)

        @builtins.property
        def database(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseConfigProperty"]]:
            '''Database settings for the environment's backend.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentbackend.html#cfn-amplifygen3-environment-environmentbackend-database
            '''
            result = self._values.get("database")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseConfigProperty"]], result)

        @builtins.property
        def database_log_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseLogConfigProperty"]]:
            '''Database log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentbackend.html#cfn-amplifygen3-environment-environmentbackend-databaselogconfig
            '''
            result = self._values.get("database_log_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.DatabaseLogConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentBackendProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.EnvironmentSourceConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"git_source": "gitSource"},
    )
    class EnvironmentSourceConfigProperty:
        def __init__(
            self,
            *,
            git_source: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.GitSourceProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''The source configuration of the environment.

            :param git_source: The Git branches the environment deploys from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentsourceconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_source_config_property = amplifygen3.CfnEnvironment.EnvironmentSourceConfigProperty(
                    git_source=amplifygen3.CfnEnvironment.GitSourceProperty(
                        branch_match_patterns=["branchMatchPatterns"],
                
                        # the properties below are optional
                        deployment_trigger_events=["deploymentTriggerEvents"]
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8f4315699a17cfafb5e0631ddd7a0248cfb72a71cf68afa0ca570da32e9a02da)
                check_type(argname="argument git_source", value=git_source, expected_type=type_hints["git_source"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "git_source": git_source,
            }

        @builtins.property
        def git_source(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GitSourceProperty"]:
            '''The Git branches the environment deploys from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentsourceconfig.html#cfn-amplifygen3-environment-environmentsourceconfig-gitsource
            '''
            result = self._values.get("git_source")
            assert result is not None, "Required property 'git_source' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GitSourceProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentSourceConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.EnvironmentVariableProperty",
        jsii_struct_bases=[],
        name_mapping={
            "key": "key",
            "type": "type",
            "comment": "comment",
            "scope": "scope",
            "value": "value",
        },
    )
    class EnvironmentVariableProperty:
        def __init__(
            self,
            *,
            key: builtins.str,
            type: builtins.str,
            comment: typing.Optional[builtins.str] = None,
            scope: typing.Optional[builtins.str] = None,
            value: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An environment variable for the environment.

            :param key: The name of the environment variable.
            :param type: Whether the value is plaintext or sensitive.
            :param comment: A comment about the environment variable.
            :param scope: Where the environment variable is available.
            :param value: The write-only value of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_variable_property = amplifygen3.CfnEnvironment.EnvironmentVariableProperty(
                    key="key",
                    type="type",
                
                    # the properties below are optional
                    comment="comment",
                    scope="scope",
                    value="value"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__85e82685d0f2061d91dc75ca59e4b5e06d5034276f04b133b37996dbb5bfc65d)
                check_type(argname="argument key", value=key, expected_type=type_hints["key"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument comment", value=comment, expected_type=type_hints["comment"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
                check_type(argname="argument value", value=value, expected_type=type_hints["value"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "key": key,
                "type": type,
            }
            if comment is not None:
                self._values["comment"] = comment
            if scope is not None:
                self._values["scope"] = scope
            if value is not None:
                self._values["value"] = value

        @builtins.property
        def key(self) -> builtins.str:
            '''The name of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html#cfn-amplifygen3-environment-environmentvariable-key
            '''
            result = self._values.get("key")
            assert result is not None, "Required property 'key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def type(self) -> builtins.str:
            '''Whether the value is plaintext or sensitive.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html#cfn-amplifygen3-environment-environmentvariable-type
            '''
            result = self._values.get("type")
            assert result is not None, "Required property 'type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def comment(self) -> typing.Optional[builtins.str]:
            '''A comment about the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html#cfn-amplifygen3-environment-environmentvariable-comment
            '''
            result = self._values.get("comment")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Where the environment variable is available.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html#cfn-amplifygen3-environment-environmentvariable-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def value(self) -> typing.Optional[builtins.str]:
            '''The write-only value of the environment variable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentvariable.html#cfn-amplifygen3-environment-environmentvariable-value
            '''
            result = self._values.get("value")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentVariableProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.EnvironmentWebProperty",
        jsii_struct_bases=[],
        name_mapping={
            "access_log_config": "accessLogConfig",
            "environment_alias_config": "environmentAliasConfig",
            "skew_protection_config": "skewProtectionConfig",
        },
    )
    class EnvironmentWebProperty:
        def __init__(
            self,
            *,
            access_log_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.AccessLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            environment_alias_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentAliasConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            skew_protection_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.SkewProtectionConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''Web hosting settings for the environment.

            :param access_log_config: Access log delivery settings.
            :param environment_alias_config: How the environment alias routes traffic.
            :param skew_protection_config: Skew protection settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentweb.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_web_property = amplifygen3.CfnEnvironment.EnvironmentWebProperty(
                    access_log_config=amplifygen3.CfnEnvironment.AccessLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty(
                            status="status",
                
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    ),
                    environment_alias_config=amplifygen3.CfnEnvironment.EnvironmentAliasConfigProperty(
                        routing_mode="routingMode"
                    ),
                    skew_protection_config=amplifygen3.CfnEnvironment.SkewProtectionConfigProperty(
                        cookie_max_age_seconds=123,
                        status="status"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__266669bf5e8874653fbfcf3c18b5320556b8d1fd8737e10f1fae3c4b8d5faa53)
                check_type(argname="argument access_log_config", value=access_log_config, expected_type=type_hints["access_log_config"])
                check_type(argname="argument environment_alias_config", value=environment_alias_config, expected_type=type_hints["environment_alias_config"])
                check_type(argname="argument skew_protection_config", value=skew_protection_config, expected_type=type_hints["skew_protection_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if access_log_config is not None:
                self._values["access_log_config"] = access_log_config
            if environment_alias_config is not None:
                self._values["environment_alias_config"] = environment_alias_config
            if skew_protection_config is not None:
                self._values["skew_protection_config"] = skew_protection_config

        @builtins.property
        def access_log_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogConfigProperty"]]:
            '''Access log delivery settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentweb.html#cfn-amplifygen3-environment-environmentweb-accesslogconfig
            '''
            result = self._values.get("access_log_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.AccessLogConfigProperty"]], result)

        @builtins.property
        def environment_alias_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentAliasConfigProperty"]]:
            '''How the environment alias routes traffic.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentweb.html#cfn-amplifygen3-environment-environmentweb-environmentaliasconfig
            '''
            result = self._values.get("environment_alias_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentAliasConfigProperty"]], result)

        @builtins.property
        def skew_protection_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.SkewProtectionConfigProperty"]]:
            '''Skew protection settings.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-environmentweb.html#cfn-amplifygen3-environment-environmentweb-skewprotectionconfig
            '''
            result = self._values.get("skew_protection_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.SkewProtectionConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentWebProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.GitSourceProperty",
        jsii_struct_bases=[],
        name_mapping={
            "branch_match_patterns": "branchMatchPatterns",
            "deployment_trigger_events": "deploymentTriggerEvents",
        },
    )
    class GitSourceProperty:
        def __init__(
            self,
            *,
            branch_match_patterns: typing.Sequence[builtins.str],
            deployment_trigger_events: typing.Optional[typing.Sequence[builtins.str]] = None,
        ) -> None:
            '''The Git branches the environment deploys from.

            :param branch_match_patterns: Patterns of the branches that the environment deploys.
            :param deployment_trigger_events: The Git events that start a deployment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-gitsource.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                git_source_property = amplifygen3.CfnEnvironment.GitSourceProperty(
                    branch_match_patterns=["branchMatchPatterns"],
                
                    # the properties below are optional
                    deployment_trigger_events=["deploymentTriggerEvents"]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c441835a8d2726b126cba6b850498c34eb270cbb4dea54d0a4b77d11bc5ec26a)
                check_type(argname="argument branch_match_patterns", value=branch_match_patterns, expected_type=type_hints["branch_match_patterns"])
                check_type(argname="argument deployment_trigger_events", value=deployment_trigger_events, expected_type=type_hints["deployment_trigger_events"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "branch_match_patterns": branch_match_patterns,
            }
            if deployment_trigger_events is not None:
                self._values["deployment_trigger_events"] = deployment_trigger_events

        @builtins.property
        def branch_match_patterns(self) -> typing.List[builtins.str]:
            '''Patterns of the branches that the environment deploys.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-gitsource.html#cfn-amplifygen3-environment-gitsource-branchmatchpatterns
            '''
            result = self._values.get("branch_match_patterns")
            assert result is not None, "Required property 'branch_match_patterns' is missing"
            return typing.cast(typing.List[builtins.str], result)

        @builtins.property
        def deployment_trigger_events(
            self,
        ) -> typing.Optional[typing.List[builtins.str]]:
            '''The Git events that start a deployment.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-gitsource.html#cfn-amplifygen3-environment-gitsource-deploymenttriggerevents
            '''
            result = self._values.get("deployment_trigger_events")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GitSourceProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.GradualRolloutConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"preset_config": "presetConfig"},
    )
    class GradualRolloutConfigProperty:
        def __init__(
            self,
            *,
            preset_config: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.PresetConfigProperty", typing.Dict[builtins.str, typing.Any]]],
        ) -> None:
            '''How deployments roll out to the environment.

            :param preset_config: A preset gradual rollout strategy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-gradualrolloutconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                gradual_rollout_config_property = amplifygen3.CfnEnvironment.GradualRolloutConfigProperty(
                    preset_config=amplifygen3.CfnEnvironment.PresetConfigProperty(
                        preset="preset"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ee91cca38f1dc8e7ce43ddad9723868ab413694429c8889a5aea6d206e77a6fb)
                check_type(argname="argument preset_config", value=preset_config, expected_type=type_hints["preset_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "preset_config": preset_config,
            }

        @builtins.property
        def preset_config(
            self,
        ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.PresetConfigProperty"]:
            '''A preset gradual rollout strategy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-gradualrolloutconfig.html#cfn-amplifygen3-environment-gradualrolloutconfig-presetconfig
            '''
            result = self._values.get("preset_config")
            assert result is not None, "Required property 'preset_config' is missing"
            return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.PresetConfigProperty"], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "GradualRolloutConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.NetworkConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "build_network_connector_arn": "buildNetworkConnectorArn",
            "compute_network_connector_arn": "computeNetworkConnectorArn",
        },
    )
    class NetworkConfigProperty:
        def __init__(
            self,
            *,
            build_network_connector_arn: typing.Optional[builtins.str] = None,
            compute_network_connector_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The network connectors that the environment's build and runtime compute use.

            :param build_network_connector_arn: The ARN of the network connector that builds use.
            :param compute_network_connector_arn: The ARN of the network connector that runtime compute uses.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-networkconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                network_config_property = amplifygen3.CfnEnvironment.NetworkConfigProperty(
                    build_network_connector_arn="buildNetworkConnectorArn",
                    compute_network_connector_arn="computeNetworkConnectorArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bbd706ed8cb4583f71a4c24ac4d019dc6963fae98c82307e3c95821373732e35)
                check_type(argname="argument build_network_connector_arn", value=build_network_connector_arn, expected_type=type_hints["build_network_connector_arn"])
                check_type(argname="argument compute_network_connector_arn", value=compute_network_connector_arn, expected_type=type_hints["compute_network_connector_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if build_network_connector_arn is not None:
                self._values["build_network_connector_arn"] = build_network_connector_arn
            if compute_network_connector_arn is not None:
                self._values["compute_network_connector_arn"] = compute_network_connector_arn

        @builtins.property
        def build_network_connector_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the network connector that builds use.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-networkconfig.html#cfn-amplifygen3-environment-networkconfig-buildnetworkconnectorarn
            '''
            result = self._values.get("build_network_connector_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def compute_network_connector_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the network connector that runtime compute uses.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-networkconfig.html#cfn-amplifygen3-environment-networkconfig-computenetworkconnectorarn
            '''
            result = self._values.get("compute_network_connector_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "NetworkConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.PresetConfigProperty",
        jsii_struct_bases=[],
        name_mapping={"preset": "preset"},
    )
    class PresetConfigProperty:
        def __init__(self, *, preset: builtins.str) -> None:
            '''A preset gradual rollout strategy.

            :param preset: The rollout preset.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-presetconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                preset_config_property = amplifygen3.CfnEnvironment.PresetConfigProperty(
                    preset="preset"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__34c90eb648fdae41fc7396e629e9585c0d25dfdc1a5dab66c27e121e605dc238)
                check_type(argname="argument preset", value=preset, expected_type=type_hints["preset"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "preset": preset,
            }

        @builtins.property
        def preset(self) -> builtins.str:
            '''The rollout preset.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-presetconfig.html#cfn-amplifygen3-environment-presetconfig-preset
            '''
            result = self._values.get("preset")
            assert result is not None, "Required property 'preset' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PresetConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.SkewProtectionConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cookie_max_age_seconds": "cookieMaxAgeSeconds",
            "status": "status",
        },
    )
    class SkewProtectionConfigProperty:
        def __init__(
            self,
            *,
            cookie_max_age_seconds: typing.Optional[jsii.Number] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Skew protection settings.

            :param cookie_max_age_seconds: The maximum age of the skew protection cookie, in seconds.
            :param status: Whether skew protection is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-skewprotectionconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                skew_protection_config_property = amplifygen3.CfnEnvironment.SkewProtectionConfigProperty(
                    cookie_max_age_seconds=123,
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__31d72a483c53a5b1c151b9ab33ce6e9b5af985b37098d65b5941a1a5979b0109)
                check_type(argname="argument cookie_max_age_seconds", value=cookie_max_age_seconds, expected_type=type_hints["cookie_max_age_seconds"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cookie_max_age_seconds is not None:
                self._values["cookie_max_age_seconds"] = cookie_max_age_seconds
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def cookie_max_age_seconds(self) -> typing.Optional[jsii.Number]:
            '''The maximum age of the skew protection cookie, in seconds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-skewprotectionconfig.html#cfn-amplifygen3-environment-skewprotectionconfig-cookiemaxageseconds
            '''
            result = self._values.get("cookie_max_age_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''Whether skew protection is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-skewprotectionconfig.html#cfn-amplifygen3-environment-skewprotectionconfig-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SkewProtectionConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.WafCloudWatchLogsConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "log_group_arn": "logGroupArn",
            "sampling_rate": "samplingRate",
            "scope": "scope",
        },
    )
    class WafCloudWatchLogsConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            log_group_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
            scope: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Delivery of WAF logs to CloudWatch Logs.

            :param status: Whether delivery is enabled.
            :param log_group_arn: The ARN of the log group that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.
            :param scope: Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_cloud_watch_logs_config_property = amplifygen3.CfnEnvironment.WafCloudWatchLogsConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    log_group_arn="logGroupArn",
                    sampling_rate=123,
                    scope="scope"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f35b7b6901c15e9abbe3488d2123f7306a50614d0cb6b4e925769017324915c3)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument log_group_arn", value=log_group_arn, expected_type=type_hints["log_group_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if log_group_arn is not None:
                self._values["log_group_arn"] = log_group_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate
            if scope is not None:
                self._values["scope"] = scope

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def log_group_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the log group that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-loggrouparn
            '''
            result = self._values.get("log_group_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafCloudWatchLogsConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.WafLogConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cloud_watch_logs_config": "cloudWatchLogsConfig",
            "s3_config": "s3Config",
        },
    )
    class WafLogConfigProperty:
        def __init__(
            self,
            *,
            cloud_watch_logs_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.WafCloudWatchLogsConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.WafS3ConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''WAF log delivery settings.

            :param cloud_watch_logs_config: Delivery of WAF logs to CloudWatch Logs.
            :param s3_config: Delivery of WAF logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-waflogconfig.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_log_config_property = amplifygen3.CfnEnvironment.WafLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.WafCloudWatchLogsConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123,
                        scope="scope"
                    ),
                    s3_config=amplifygen3.CfnEnvironment.WafS3ConfigProperty(
                        status="status",
                
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123,
                        scope="scope"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__09607d1e3e2821bc56c7271ba8b51d625c2f0dd9fe3d0a571325e94718acfa3e)
                check_type(argname="argument cloud_watch_logs_config", value=cloud_watch_logs_config, expected_type=type_hints["cloud_watch_logs_config"])
                check_type(argname="argument s3_config", value=s3_config, expected_type=type_hints["s3_config"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cloud_watch_logs_config is not None:
                self._values["cloud_watch_logs_config"] = cloud_watch_logs_config
            if s3_config is not None:
                self._values["s3_config"] = s3_config

        @builtins.property
        def cloud_watch_logs_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafCloudWatchLogsConfigProperty"]]:
            '''Delivery of WAF logs to CloudWatch Logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-waflogconfig.html#cfn-amplifygen3-environment-waflogconfig-cloudwatchlogsconfig
            '''
            result = self._values.get("cloud_watch_logs_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafCloudWatchLogsConfigProperty"]], result)

        @builtins.property
        def s3_config(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafS3ConfigProperty"]]:
            '''Delivery of WAF logs to Amazon S3.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-waflogconfig.html#cfn-amplifygen3-environment-waflogconfig-s3config
            '''
            result = self._values.get("s3_config")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafS3ConfigProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafLogConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironment.WafS3ConfigProperty",
        jsii_struct_bases=[],
        name_mapping={
            "status": "status",
            "bucket_arn": "bucketArn",
            "sampling_rate": "samplingRate",
            "scope": "scope",
        },
    )
    class WafS3ConfigProperty:
        def __init__(
            self,
            *,
            status: builtins.str,
            bucket_arn: typing.Optional[builtins.str] = None,
            sampling_rate: typing.Optional[jsii.Number] = None,
            scope: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Delivery of WAF logs to Amazon S3.

            :param status: Whether delivery is enabled.
            :param bucket_arn: The ARN of the bucket that receives the logs.
            :param sampling_rate: The percentage of requests to log, from 0 to 100.
            :param scope: Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafs3config.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                waf_s3_config_property = amplifygen3.CfnEnvironment.WafS3ConfigProperty(
                    status="status",
                
                    # the properties below are optional
                    bucket_arn="bucketArn",
                    sampling_rate=123,
                    scope="scope"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6fc0dabaf29bf2747de99ff02da44ff8c3a65a2ce43647a8534fe304cfe4ee99)
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
                check_type(argname="argument sampling_rate", value=sampling_rate, expected_type=type_hints["sampling_rate"])
                check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "status": status,
            }
            if bucket_arn is not None:
                self._values["bucket_arn"] = bucket_arn
            if sampling_rate is not None:
                self._values["sampling_rate"] = sampling_rate
            if scope is not None:
                self._values["scope"] = scope

        @builtins.property
        def status(self) -> builtins.str:
            '''Whether delivery is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafs3config.html#cfn-amplifygen3-environment-wafs3config-status
            '''
            result = self._values.get("status")
            assert result is not None, "Required property 'status' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def bucket_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the bucket that receives the logs.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafs3config.html#cfn-amplifygen3-environment-wafs3config-bucketarn
            '''
            result = self._values.get("bucket_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sampling_rate(self) -> typing.Optional[jsii.Number]:
            '''The percentage of requests to log, from 0 to 100.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafs3config.html#cfn-amplifygen3-environment-wafs3config-samplingrate
            '''
            result = self._values.get("sampling_rate")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def scope(self) -> typing.Optional[builtins.str]:
            '''Which requests to log.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-environment-wafs3config.html#cfn-amplifygen3-environment-wafs3config-scope
            '''
            result = self._values.get("scope")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "WafS3ConfigProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnEnvironmentProps",
    jsii_struct_bases=[],
    name_mapping={
        "app_name": "appName",
        "environment_name": "environmentName",
        "environment_role_arn": "environmentRoleArn",
        "backend": "backend",
        "environment_role_permission_mode": "environmentRolePermissionMode",
        "environment_variables": "environmentVariables",
        "gradual_rollout_config": "gradualRolloutConfig",
        "network_config": "networkConfig",
        "source_config": "sourceConfig",
        "tags": "tags",
        "waf_log_configs": "wafLogConfigs",
        "web": "web",
    },
)
class CfnEnvironmentProps:
    def __init__(
        self,
        *,
        app_name: builtins.str,
        environment_name: builtins.str,
        environment_role_arn: builtins.str,
        backend: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentBackendProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        environment_role_permission_mode: typing.Optional[builtins.str] = None,
        environment_variables: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentVariableProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        gradual_rollout_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.GradualRolloutConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        network_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.NetworkConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        source_config: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentSourceConfigProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        waf_log_configs: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.WafLogConfigProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        web: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnEnvironment.EnvironmentWebProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnEnvironment``.

        :param app_name: The name of the app the environment belongs to.
        :param environment_name: The name of the environment.
        :param environment_role_arn: The ARN of the IAM role that the environment's compute assumes.
        :param backend: Backend settings for the environment.
        :param environment_role_permission_mode: SCOPED limits the role with session policies; FULL assumes it with its full permissions.
        :param environment_variables: Environment variables for the environment. Changes take effect on the next deployment.
        :param gradual_rollout_config: How deployments roll out to the environment.
        :param network_config: The network connectors that the environment's build and runtime compute use.
        :param source_config: The source configuration of the environment.
        :param tags: Tags to apply to the resource.
        :param waf_log_configs: WAF log delivery settings.
        :param web: Web hosting settings for the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            # auth: Any
            
            cfn_environment_props = amplifygen3.CfnEnvironmentProps(
                app_name="appName",
                environment_name="environmentName",
                environment_role_arn="environmentRoleArn",
            
                # the properties below are optional
                backend=amplifygen3.CfnEnvironment.EnvironmentBackendProperty(
                    auth=auth,
                    database=amplifygen3.CfnEnvironment.DatabaseConfigProperty(
                        backup_retention_days=123,
                        max_backend_capacity_units=123
                    ),
                    database_log_config=amplifygen3.CfnEnvironment.DatabaseLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnEnvironment.DatabaseCloudWatchLogsConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnEnvironment.DatabaseS3ConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    )
                ),
                environment_role_permission_mode="environmentRolePermissionMode",
                environment_variables=[amplifygen3.CfnEnvironment.EnvironmentVariableProperty(
                    key="key",
                    type="type",
            
                    # the properties below are optional
                    comment="comment",
                    scope="scope",
                    value="value"
                )],
                gradual_rollout_config=amplifygen3.CfnEnvironment.GradualRolloutConfigProperty(
                    preset_config=amplifygen3.CfnEnvironment.PresetConfigProperty(
                        preset="preset"
                    )
                ),
                network_config=amplifygen3.CfnEnvironment.NetworkConfigProperty(
                    build_network_connector_arn="buildNetworkConnectorArn",
                    compute_network_connector_arn="computeNetworkConnectorArn"
                ),
                source_config=amplifygen3.CfnEnvironment.EnvironmentSourceConfigProperty(
                    git_source=amplifygen3.CfnEnvironment.GitSourceProperty(
                        branch_match_patterns=["branchMatchPatterns"],
            
                        # the properties below are optional
                        deployment_trigger_events=["deploymentTriggerEvents"]
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                waf_log_configs=[amplifygen3.CfnEnvironment.WafLogConfigProperty(
                    cloud_watch_logs_config=amplifygen3.CfnEnvironment.WafCloudWatchLogsConfigProperty(
                        status="status",
            
                        # the properties below are optional
                        log_group_arn="logGroupArn",
                        sampling_rate=123,
                        scope="scope"
                    ),
                    s3_config=amplifygen3.CfnEnvironment.WafS3ConfigProperty(
                        status="status",
            
                        # the properties below are optional
                        bucket_arn="bucketArn",
                        sampling_rate=123,
                        scope="scope"
                    )
                )],
                web=amplifygen3.CfnEnvironment.EnvironmentWebProperty(
                    access_log_config=amplifygen3.CfnEnvironment.AccessLogConfigProperty(
                        cloud_watch_logs_config=amplifygen3.CfnEnvironment.AccessLogCloudWatchLogsConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            log_group_arn="logGroupArn",
                            sampling_rate=123
                        ),
                        s3_config=amplifygen3.CfnEnvironment.AccessLogS3ConfigProperty(
                            status="status",
            
                            # the properties below are optional
                            bucket_arn="bucketArn",
                            sampling_rate=123
                        )
                    ),
                    environment_alias_config=amplifygen3.CfnEnvironment.EnvironmentAliasConfigProperty(
                        routing_mode="routingMode"
                    ),
                    skew_protection_config=amplifygen3.CfnEnvironment.SkewProtectionConfigProperty(
                        cookie_max_age_seconds=123,
                        status="status"
                    )
                )
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fcfd0c2ec3d1ad1591ea3a11f200fdb21e8e6eb4bec1cedf0fd8509623928006)
            check_type(argname="argument app_name", value=app_name, expected_type=type_hints["app_name"])
            check_type(argname="argument environment_name", value=environment_name, expected_type=type_hints["environment_name"])
            check_type(argname="argument environment_role_arn", value=environment_role_arn, expected_type=type_hints["environment_role_arn"])
            check_type(argname="argument backend", value=backend, expected_type=type_hints["backend"])
            check_type(argname="argument environment_role_permission_mode", value=environment_role_permission_mode, expected_type=type_hints["environment_role_permission_mode"])
            check_type(argname="argument environment_variables", value=environment_variables, expected_type=type_hints["environment_variables"])
            check_type(argname="argument gradual_rollout_config", value=gradual_rollout_config, expected_type=type_hints["gradual_rollout_config"])
            check_type(argname="argument network_config", value=network_config, expected_type=type_hints["network_config"])
            check_type(argname="argument source_config", value=source_config, expected_type=type_hints["source_config"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument waf_log_configs", value=waf_log_configs, expected_type=type_hints["waf_log_configs"])
            check_type(argname="argument web", value=web, expected_type=type_hints["web"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "app_name": app_name,
            "environment_name": environment_name,
            "environment_role_arn": environment_role_arn,
        }
        if backend is not None:
            self._values["backend"] = backend
        if environment_role_permission_mode is not None:
            self._values["environment_role_permission_mode"] = environment_role_permission_mode
        if environment_variables is not None:
            self._values["environment_variables"] = environment_variables
        if gradual_rollout_config is not None:
            self._values["gradual_rollout_config"] = gradual_rollout_config
        if network_config is not None:
            self._values["network_config"] = network_config
        if source_config is not None:
            self._values["source_config"] = source_config
        if tags is not None:
            self._values["tags"] = tags
        if waf_log_configs is not None:
            self._values["waf_log_configs"] = waf_log_configs
        if web is not None:
            self._values["web"] = web

    @builtins.property
    def app_name(self) -> builtins.str:
        '''The name of the app the environment belongs to.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-appname
        '''
        result = self._values.get("app_name")
        assert result is not None, "Required property 'app_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_name(self) -> builtins.str:
        '''The name of the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-environmentname
        '''
        result = self._values.get("environment_name")
        assert result is not None, "Required property 'environment_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role that the environment's compute assumes.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-environmentrolearn
        '''
        result = self._values.get("environment_role_arn")
        assert result is not None, "Required property 'environment_role_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def backend(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentBackendProperty"]]:
        '''Backend settings for the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-backend
        '''
        result = self._values.get("backend")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentBackendProperty"]], result)

    @builtins.property
    def environment_role_permission_mode(self) -> typing.Optional[builtins.str]:
        '''SCOPED limits the role with session policies;

        FULL assumes it with its full permissions.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-environmentrolepermissionmode
        '''
        result = self._values.get("environment_role_permission_mode")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def environment_variables(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentVariableProperty"]]]]:
        '''Environment variables for the environment.

        Changes take effect on the next deployment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-environmentvariables
        '''
        result = self._values.get("environment_variables")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentVariableProperty"]]]], result)

    @builtins.property
    def gradual_rollout_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GradualRolloutConfigProperty"]]:
        '''How deployments roll out to the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-gradualrolloutconfig
        '''
        result = self._values.get("gradual_rollout_config")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.GradualRolloutConfigProperty"]], result)

    @builtins.property
    def network_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.NetworkConfigProperty"]]:
        '''The network connectors that the environment's build and runtime compute use.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-networkconfig
        '''
        result = self._values.get("network_config")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.NetworkConfigProperty"]], result)

    @builtins.property
    def source_config(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentSourceConfigProperty"]]:
        '''The source configuration of the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-sourceconfig
        '''
        result = self._values.get("source_config")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentSourceConfigProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to apply to the resource.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def waf_log_configs(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafLogConfigProperty"]]]]:
        '''WAF log delivery settings.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-waflogconfigs
        '''
        result = self._values.get("waf_log_configs")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.WafLogConfigProperty"]]]], result)

    @builtins.property
    def web(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentWebProperty"]]:
        '''Web hosting settings for the environment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-environment.html#cfn-amplifygen3-environment-web
        '''
        result = self._values.get("web")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnEnvironment.EnvironmentWebProperty"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnEnvironmentProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.IIntegrationConfigurationRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnIntegrationConfiguration(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration",
):
    '''Resource Type definition for AWS::AmplifyGen3::IntegrationConfiguration.

    An integration configuration describes a resource, such as an Amazon S3 bucket, an Amazon Aurora DSQL cluster or an Amazon Bedrock model, that AWS Amplify Gen 3 apps can connect to.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html
    :cloudformationResource: AWS::AmplifyGen3::IntegrationConfiguration
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        cfn_integration_configuration = amplifygen3.CfnIntegrationConfiguration(self, "MyCfnIntegrationConfiguration",
            integration_name="integrationName",
            integration_type_id="integrationTypeId",
        
            # the properties below are optional
            environment_variables=[amplifygen3.CfnIntegrationConfiguration.EnvironmentVariableProperty(
                key="key",
        
                # the properties below are optional
                key_override="keyOverride",
                type="type",
                value="value"
            )],
            resource_configuration=amplifygen3.CfnIntegrationConfiguration.ResourceConfigurationProperty(
                bedrock=amplifygen3.CfnIntegrationConfiguration.BedrockConfigurationProperty(
                    region_name="regionName",
        
                    # the properties below are optional
                    model_id="modelId"
                ),
                custom=amplifygen3.CfnIntegrationConfiguration.CustomConfigurationProperty(
                    resource_arn="resourceArn"
                ),
                dsql=amplifygen3.CfnIntegrationConfiguration.DsqlConfigurationProperty(
                    cluster_arn="clusterArn",
                    database_user="databaseUser"
                ),
                s3=amplifygen3.CfnIntegrationConfiguration.S3ConfigurationProperty(
                    bucket_arn="bucketArn"
                )
            ),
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
        integration_name: builtins.str,
        integration_type_id: builtins.str,
        environment_variables: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.EnvironmentVariableProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        resource_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.ResourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::IntegrationConfiguration``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param integration_name: The name of the integration configuration. The name must be unique within the account and Region.
        :param integration_type_id: The integration type, from the catalog that ListIntegrationTypes returns: aws:s3:bucket, aws:dsql:cluster, aws:bedrock:model or custom.
        :param environment_variables: The environment variables the integration provides to connected apps.
        :param resource_configuration: The resource the integration targets. Specify exactly one member, matching IntegrationTypeId.
        :param tags: The tags to apply to the integration configuration.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b157adbc432f0390e1ec3e772fbc5d5abb1d2b09870fcf9b4c80e7f51807fdd3)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnIntegrationConfigurationProps(
            integration_name=integration_name,
            integration_type_id=integration_type_id,
            environment_variables=environment_variables,
            resource_configuration=resource_configuration,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForIntegrationConfiguration")
    @builtins.classmethod
    def arn_for_integration_configuration(
        cls,
        resource: "_aws_amplifygen3_79e48b5f.IIntegrationConfigurationRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6de245798b2707d20efd06b3e946489ac797bd2d56cc5c55832d461423e9c11e)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForIntegrationConfiguration", [resource]))

    @jsii.member(jsii_name="fromIntegrationName")
    @builtins.classmethod
    def from_integration_name(
        cls,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        integration_name: builtins.str,
    ) -> "_aws_amplifygen3_79e48b5f.IIntegrationConfigurationRef":
        '''Creates a new IIntegrationConfigurationRef from a integrationName.

        :param scope: -
        :param id: -
        :param integration_name: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8854850bb993d51216cfde6dbe4c9607b9fcea9fbd9ab4514bdea1ee275acdd3)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
            check_type(argname="argument integration_name", value=integration_name, expected_type=type_hints["integration_name"])
        return typing.cast("_aws_amplifygen3_79e48b5f.IIntegrationConfigurationRef", jsii.sinvoke(cls, "fromIntegrationName", [scope, id, integration_name]))

    @jsii.member(jsii_name="isCfnIntegrationConfiguration")
    @builtins.classmethod
    def is_cfn_integration_configuration(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnIntegrationConfiguration.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__17fbd308090846e9d9e85b142092f4d7c4160cf488879cc50f244e5c06d12e1e)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnIntegrationConfiguration", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f332afc220b104f652a229cf5a8799bc5b56c0b1ca45dba7cad864601c55094e)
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
            type_hints = cached_type_hints(_typecheckingstub__91e371721f62700ef3919de7ca2726df6192605ecb01275f0c1ad8613b1ceed3)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the integration configuration was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrIntegrationArn")
    def attr_integration_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the integration configuration.

        :cloudformationAttribute: IntegrationArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIntegrationArn"))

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
    @jsii.member(jsii_name="integrationConfigurationRef")
    def integration_configuration_ref(
        self,
    ) -> "_aws_amplifygen3_79e48b5f.IntegrationConfigurationReference":
        '''A reference to a IntegrationConfiguration resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.IntegrationConfigurationReference", jsii.get(self, "integrationConfigurationRef"))

    @builtins.property
    @jsii.member(jsii_name="integrationName")
    def integration_name(self) -> builtins.str:
        '''The name of the integration configuration.'''
        return typing.cast(builtins.str, jsii.get(self, "integrationName"))

    @integration_name.setter
    def integration_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6dff6ff783c94a671422aadcfbde991d93e8d0d5f8baa9f52ba576e238b85391)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "integrationName", value)

    @builtins.property
    @jsii.member(jsii_name="integrationTypeId")
    def integration_type_id(self) -> builtins.str:
        '''The integration type, from the catalog that ListIntegrationTypes returns: aws:s3:bucket, aws:dsql:cluster, aws:bedrock:model or custom.'''
        return typing.cast(builtins.str, jsii.get(self, "integrationTypeId"))

    @integration_type_id.setter
    def integration_type_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cdf236f083fb2bf8d6699fe08ad84720c73ea79d380c443d615616d89f211e50)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "integrationTypeId", value)

    @builtins.property
    @jsii.member(jsii_name="environmentVariables")
    def environment_variables(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.EnvironmentVariableProperty"]]]]:
        '''The environment variables the integration provides to connected apps.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.EnvironmentVariableProperty"]]]], jsii.get(self, "environmentVariables"))

    @environment_variables.setter
    def environment_variables(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.EnvironmentVariableProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7bb0ada613c07faba131eb6622641c95857638a41338e3127a2cc37a88e1b627)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentVariables", value)

    @builtins.property
    @jsii.member(jsii_name="resourceConfiguration")
    def resource_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.ResourceConfigurationProperty"]]:
        '''The resource the integration targets.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.ResourceConfigurationProperty"]], jsii.get(self, "resourceConfiguration"))

    @resource_configuration.setter
    def resource_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.ResourceConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1eb9de156a3f9207f82dfe48d0600502012690c850865f3f7ddf44c684ec2682)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "resourceConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to apply to the integration configuration.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a3eac3cd16b5287d79b1e7cb4195b7417d94b2100cf3151ba14fb8112792db15)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.BedrockConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"region_name": "regionName", "model_id": "modelId"},
    )
    class BedrockConfigurationProperty:
        def __init__(
            self,
            *,
            region_name: builtins.str,
            model_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An Amazon Bedrock model integration.

            :param region_name: The Region that apps invoke Amazon Bedrock in.
            :param model_id: The ID of the foundation model or system-defined inference profile.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                bedrock_configuration_property = amplifygen3.CfnIntegrationConfiguration.BedrockConfigurationProperty(
                    region_name="regionName",
                
                    # the properties below are optional
                    model_id="modelId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__311ab91dfdb568f6c34d4d8d024a7445d1de8ea54aa2d966fc585c33180577d4)
                check_type(argname="argument region_name", value=region_name, expected_type=type_hints["region_name"])
                check_type(argname="argument model_id", value=model_id, expected_type=type_hints["model_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "region_name": region_name,
            }
            if model_id is not None:
                self._values["model_id"] = model_id

        @builtins.property
        def region_name(self) -> builtins.str:
            '''The Region that apps invoke Amazon Bedrock in.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration.html#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-regionname
            '''
            result = self._values.get("region_name")
            assert result is not None, "Required property 'region_name' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def model_id(self) -> typing.Optional[builtins.str]:
            '''The ID of the foundation model or system-defined inference profile.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration.html#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-modelid
            '''
            result = self._values.get("model_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "BedrockConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.CustomConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"resource_arn": "resourceArn"},
    )
    class CustomConfigurationProperty:
        def __init__(
            self,
            *,
            resource_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''A custom resource integration.

            :param resource_arn: The ARN of the custom resource, when the target is ARN-addressable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-customconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                custom_configuration_property = amplifygen3.CfnIntegrationConfiguration.CustomConfigurationProperty(
                    resource_arn="resourceArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__97394ef15bc7e8d7fa8448707d266083e9df12ae37a097202bf7ba5561aa2b38)
                check_type(argname="argument resource_arn", value=resource_arn, expected_type=type_hints["resource_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if resource_arn is not None:
                self._values["resource_arn"] = resource_arn

        @builtins.property
        def resource_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the custom resource, when the target is ARN-addressable.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-customconfiguration.html#cfn-amplifygen3-integrationconfiguration-customconfiguration-resourcearn
            '''
            result = self._values.get("resource_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.DsqlConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"cluster_arn": "clusterArn", "database_user": "databaseUser"},
    )
    class DsqlConfigurationProperty:
        def __init__(
            self,
            *,
            cluster_arn: builtins.str,
            database_user: builtins.str,
        ) -> None:
            '''An Amazon Aurora DSQL cluster integration.

            :param cluster_arn: The ARN of the Aurora DSQL cluster.
            :param database_user: The database user that apps connect as.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                dsql_configuration_property = amplifygen3.CfnIntegrationConfiguration.DsqlConfigurationProperty(
                    cluster_arn="clusterArn",
                    database_user="databaseUser"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9d995140f01933029cd6a4b734520ca11ee756e98d960b8b6f58ae65431008b4)
                check_type(argname="argument cluster_arn", value=cluster_arn, expected_type=type_hints["cluster_arn"])
                check_type(argname="argument database_user", value=database_user, expected_type=type_hints["database_user"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "cluster_arn": cluster_arn,
                "database_user": database_user,
            }

        @builtins.property
        def cluster_arn(self) -> builtins.str:
            '''The ARN of the Aurora DSQL cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration.html#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-clusterarn
            '''
            result = self._values.get("cluster_arn")
            assert result is not None, "Required property 'cluster_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def database_user(self) -> builtins.str:
            '''The database user that apps connect as.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration.html#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-databaseuser
            '''
            result = self._values.get("database_user")
            assert result is not None, "Required property 'database_user' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DsqlConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.EnvironmentVariableProperty",
        jsii_struct_bases=[],
        name_mapping={
            "key": "key",
            "key_override": "keyOverride",
            "type": "type",
            "value": "value",
        },
    )
    class EnvironmentVariableProperty:
        def __init__(
            self,
            *,
            key: builtins.str,
            key_override: typing.Optional[builtins.str] = None,
            type: typing.Optional[builtins.str] = None,
            value: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An environment variable the integration provides to connected apps.

            For a custom integration, the customer defines each variable with Value and Type. For other integration types, the type provides the variables, and an entry can only rename one with KeyOverride.

            :param key: The name of a variable the integration type provides.
            :param key_override: The name that connected apps see the variable as, in place of Key. Must differ from Key. Required for integration types other than custom.
            :param type: Whether a custom integration's variable value is plaintext or sensitive. Required for custom integrations and can't be changed for an existing Key. Not allowed for other integration types.
            :param value: The value of a custom integration's variable. Write-only. CloudFormation can't detect drift on it. Not allowed for other integration types.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-environmentvariable.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                environment_variable_property = amplifygen3.CfnIntegrationConfiguration.EnvironmentVariableProperty(
                    key="key",
                
                    # the properties below are optional
                    key_override="keyOverride",
                    type="type",
                    value="value"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__d61a0cfbc9c04f731409308c2c1d2f3f8fa46df3fcaccc951c178f2b8d6373cc)
                check_type(argname="argument key", value=key, expected_type=type_hints["key"])
                check_type(argname="argument key_override", value=key_override, expected_type=type_hints["key_override"])
                check_type(argname="argument type", value=type, expected_type=type_hints["type"])
                check_type(argname="argument value", value=value, expected_type=type_hints["value"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "key": key,
            }
            if key_override is not None:
                self._values["key_override"] = key_override
            if type is not None:
                self._values["type"] = type
            if value is not None:
                self._values["value"] = value

        @builtins.property
        def key(self) -> builtins.str:
            '''The name of a variable the integration type provides.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-environmentvariable.html#cfn-amplifygen3-integrationconfiguration-environmentvariable-key
            '''
            result = self._values.get("key")
            assert result is not None, "Required property 'key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def key_override(self) -> typing.Optional[builtins.str]:
            '''The name that connected apps see the variable as, in place of Key.

            Must differ from Key. Required for integration types other than custom.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-environmentvariable.html#cfn-amplifygen3-integrationconfiguration-environmentvariable-keyoverride
            '''
            result = self._values.get("key_override")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def type(self) -> typing.Optional[builtins.str]:
            '''Whether a custom integration's variable value is plaintext or sensitive.

            Required for custom integrations and can't be changed for an existing Key. Not allowed for other integration types.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-environmentvariable.html#cfn-amplifygen3-integrationconfiguration-environmentvariable-type
            '''
            result = self._values.get("type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def value(self) -> typing.Optional[builtins.str]:
            '''The value of a custom integration's variable.

            Write-only. CloudFormation can't detect drift on it. Not allowed for other integration types.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-environmentvariable.html#cfn-amplifygen3-integrationconfiguration-environmentvariable-value
            '''
            result = self._values.get("value")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EnvironmentVariableProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.ResourceConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "bedrock": "bedrock",
            "custom": "custom",
            "dsql": "dsql",
            "s3": "s3",
        },
    )
    class ResourceConfigurationProperty:
        def __init__(
            self,
            *,
            bedrock: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.BedrockConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            custom: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.CustomConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            dsql: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.DsqlConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            s3: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.S3ConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The resource the integration targets.

            Specify exactly one member, matching IntegrationTypeId.

            :param bedrock: An Amazon Bedrock model integration.
            :param custom: A custom resource integration.
            :param dsql: An Amazon Aurora DSQL cluster integration.
            :param s3: An Amazon S3 bucket integration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                resource_configuration_property = amplifygen3.CfnIntegrationConfiguration.ResourceConfigurationProperty(
                    bedrock=amplifygen3.CfnIntegrationConfiguration.BedrockConfigurationProperty(
                        region_name="regionName",
                
                        # the properties below are optional
                        model_id="modelId"
                    ),
                    custom=amplifygen3.CfnIntegrationConfiguration.CustomConfigurationProperty(
                        resource_arn="resourceArn"
                    ),
                    dsql=amplifygen3.CfnIntegrationConfiguration.DsqlConfigurationProperty(
                        cluster_arn="clusterArn",
                        database_user="databaseUser"
                    ),
                    s3=amplifygen3.CfnIntegrationConfiguration.S3ConfigurationProperty(
                        bucket_arn="bucketArn"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__86fdc3e93370db715fe65bdf9de9238a091cde1ad3c12f93453b872c175ca582)
                check_type(argname="argument bedrock", value=bedrock, expected_type=type_hints["bedrock"])
                check_type(argname="argument custom", value=custom, expected_type=type_hints["custom"])
                check_type(argname="argument dsql", value=dsql, expected_type=type_hints["dsql"])
                check_type(argname="argument s3", value=s3, expected_type=type_hints["s3"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if bedrock is not None:
                self._values["bedrock"] = bedrock
            if custom is not None:
                self._values["custom"] = custom
            if dsql is not None:
                self._values["dsql"] = dsql
            if s3 is not None:
                self._values["s3"] = s3

        @builtins.property
        def bedrock(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.BedrockConfigurationProperty"]]:
            '''An Amazon Bedrock model integration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-bedrock
            '''
            result = self._values.get("bedrock")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.BedrockConfigurationProperty"]], result)

        @builtins.property
        def custom(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.CustomConfigurationProperty"]]:
            '''A custom resource integration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-custom
            '''
            result = self._values.get("custom")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.CustomConfigurationProperty"]], result)

        @builtins.property
        def dsql(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.DsqlConfigurationProperty"]]:
            '''An Amazon Aurora DSQL cluster integration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-dsql
            '''
            result = self._values.get("dsql")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.DsqlConfigurationProperty"]], result)

        @builtins.property
        def s3(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.S3ConfigurationProperty"]]:
            '''An Amazon S3 bucket integration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-s3
            '''
            result = self._values.get("s3")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.S3ConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ResourceConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfiguration.S3ConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"bucket_arn": "bucketArn"},
    )
    class S3ConfigurationProperty:
        def __init__(self, *, bucket_arn: builtins.str) -> None:
            '''An Amazon S3 bucket integration.

            :param bucket_arn: The ARN of the Amazon S3 bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-s3configuration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_amplifygen3 as amplifygen3
                
                s3_configuration_property = amplifygen3.CfnIntegrationConfiguration.S3ConfigurationProperty(
                    bucket_arn="bucketArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__981f80197e837ec6a5a32ae1055105609db13eca714531bc79ebc66a5782c74a)
                check_type(argname="argument bucket_arn", value=bucket_arn, expected_type=type_hints["bucket_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "bucket_arn": bucket_arn,
            }

        @builtins.property
        def bucket_arn(self) -> builtins.str:
            '''The ARN of the Amazon S3 bucket.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-amplifygen3-integrationconfiguration-s3configuration.html#cfn-amplifygen3-integrationconfiguration-s3configuration-bucketarn
            '''
            result = self._values.get("bucket_arn")
            assert result is not None, "Required property 'bucket_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "S3ConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConfigurationProps",
    jsii_struct_bases=[],
    name_mapping={
        "integration_name": "integrationName",
        "integration_type_id": "integrationTypeId",
        "environment_variables": "environmentVariables",
        "resource_configuration": "resourceConfiguration",
        "tags": "tags",
    },
)
class CfnIntegrationConfigurationProps:
    def __init__(
        self,
        *,
        integration_name: builtins.str,
        integration_type_id: builtins.str,
        environment_variables: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.EnvironmentVariableProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        resource_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnIntegrationConfiguration.ResourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnIntegrationConfiguration``.

        :param integration_name: The name of the integration configuration. The name must be unique within the account and Region.
        :param integration_type_id: The integration type, from the catalog that ListIntegrationTypes returns: aws:s3:bucket, aws:dsql:cluster, aws:bedrock:model or custom.
        :param environment_variables: The environment variables the integration provides to connected apps.
        :param resource_configuration: The resource the integration targets. Specify exactly one member, matching IntegrationTypeId.
        :param tags: The tags to apply to the integration configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            cfn_integration_configuration_props = amplifygen3.CfnIntegrationConfigurationProps(
                integration_name="integrationName",
                integration_type_id="integrationTypeId",
            
                # the properties below are optional
                environment_variables=[amplifygen3.CfnIntegrationConfiguration.EnvironmentVariableProperty(
                    key="key",
            
                    # the properties below are optional
                    key_override="keyOverride",
                    type="type",
                    value="value"
                )],
                resource_configuration=amplifygen3.CfnIntegrationConfiguration.ResourceConfigurationProperty(
                    bedrock=amplifygen3.CfnIntegrationConfiguration.BedrockConfigurationProperty(
                        region_name="regionName",
            
                        # the properties below are optional
                        model_id="modelId"
                    ),
                    custom=amplifygen3.CfnIntegrationConfiguration.CustomConfigurationProperty(
                        resource_arn="resourceArn"
                    ),
                    dsql=amplifygen3.CfnIntegrationConfiguration.DsqlConfigurationProperty(
                        cluster_arn="clusterArn",
                        database_user="databaseUser"
                    ),
                    s3=amplifygen3.CfnIntegrationConfiguration.S3ConfigurationProperty(
                        bucket_arn="bucketArn"
                    )
                ),
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__316ae684e2af06ec1bacc6b9c96b6e8471438587f86a392bfcb5e87927a752ab)
            check_type(argname="argument integration_name", value=integration_name, expected_type=type_hints["integration_name"])
            check_type(argname="argument integration_type_id", value=integration_type_id, expected_type=type_hints["integration_type_id"])
            check_type(argname="argument environment_variables", value=environment_variables, expected_type=type_hints["environment_variables"])
            check_type(argname="argument resource_configuration", value=resource_configuration, expected_type=type_hints["resource_configuration"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "integration_name": integration_name,
            "integration_type_id": integration_type_id,
        }
        if environment_variables is not None:
            self._values["environment_variables"] = environment_variables
        if resource_configuration is not None:
            self._values["resource_configuration"] = resource_configuration
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def integration_name(self) -> builtins.str:
        '''The name of the integration configuration.

        The name must be unique within the account and Region.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html#cfn-amplifygen3-integrationconfiguration-integrationname
        '''
        result = self._values.get("integration_name")
        assert result is not None, "Required property 'integration_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def integration_type_id(self) -> builtins.str:
        '''The integration type, from the catalog that ListIntegrationTypes returns: aws:s3:bucket, aws:dsql:cluster, aws:bedrock:model or custom.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html#cfn-amplifygen3-integrationconfiguration-integrationtypeid
        '''
        result = self._values.get("integration_type_id")
        assert result is not None, "Required property 'integration_type_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def environment_variables(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.EnvironmentVariableProperty"]]]]:
        '''The environment variables the integration provides to connected apps.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html#cfn-amplifygen3-integrationconfiguration-environmentvariables
        '''
        result = self._values.get("environment_variables")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.EnvironmentVariableProperty"]]]], result)

    @builtins.property
    def resource_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.ResourceConfigurationProperty"]]:
        '''The resource the integration targets.

        Specify exactly one member, matching IntegrationTypeId.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html#cfn-amplifygen3-integrationconfiguration-resourceconfiguration
        '''
        result = self._values.get("resource_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnIntegrationConfiguration.ResourceConfigurationProperty"]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to apply to the integration configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconfiguration.html#cfn-amplifygen3-integrationconfiguration-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnIntegrationConfigurationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.IIntegrationConnectionRef)
class CfnIntegrationConnection(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConnection",
):
    '''Resource Type definition for AWS::AmplifyGen3::IntegrationConnection.

    An integration connection connects an AWS Amplify Gen 3 integration configuration to an environment, which gives the environment the integration's environment variables.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconnection.html
    :cloudformationResource: AWS::AmplifyGen3::IntegrationConnection
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        cfn_integration_connection = amplifygen3.CfnIntegrationConnection(self, "MyCfnIntegrationConnection",
            environment_arn="environmentArn",
            integration_arn="integrationArn"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        environment_arn: builtins.str,
        integration_arn: builtins.str,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::IntegrationConnection``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param environment_arn: The ARN of the environment to connect the integration configuration to.
        :param integration_arn: The ARN of the integration configuration to connect.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__76624bfbbb4ac67382155651e67331fcf50344403660309fb442fb954bbddef4)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnIntegrationConnectionProps(
            environment_arn=environment_arn, integration_arn=integration_arn
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="isCfnIntegrationConnection")
    @builtins.classmethod
    def is_cfn_integration_connection(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnIntegrationConnection.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aac4e023e25c85a39d62cf2702a68e2771a6635ca8da661b8d7601e3f4bd2d12)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnIntegrationConnection", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5544e1439af787cab8a2e02c8b642efa49244d839555d9a5f2f598d217ba25e8)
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
            type_hints = cached_type_hints(_typecheckingstub__2474af155bd12125dd0ccba9ec9c474ee8bf767c61059a01598c2b43a224918f)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrConnectionId")
    def attr_connection_id(self) -> builtins.str:
        '''The ID of the integration connection.

        :cloudformationAttribute: ConnectionId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrConnectionId"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the integration connection was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrIntegrationName")
    def attr_integration_name(self) -> builtins.str:
        '''The name of the connected integration configuration.

        :cloudformationAttribute: IntegrationName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrIntegrationName"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="integrationConnectionRef")
    def integration_connection_ref(
        self,
    ) -> "_aws_amplifygen3_79e48b5f.IntegrationConnectionReference":
        '''A reference to a IntegrationConnection resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.IntegrationConnectionReference", jsii.get(self, "integrationConnectionRef"))

    @builtins.property
    @jsii.member(jsii_name="environmentArn")
    def environment_arn(self) -> builtins.str:
        '''The ARN of the environment to connect the integration configuration to.'''
        return typing.cast(builtins.str, jsii.get(self, "environmentArn"))

    @environment_arn.setter
    def environment_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__600ab3fc1773e7db9b1ef083eaeab443caa64030366070e6d48e7e364c0ced32)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "environmentArn", value)

    @builtins.property
    @jsii.member(jsii_name="integrationArn")
    def integration_arn(self) -> builtins.str:
        '''The ARN of the integration configuration to connect.'''
        return typing.cast(builtins.str, jsii.get(self, "integrationArn"))

    @integration_arn.setter
    def integration_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f3102e9d0ccc14fa9e20cb2d6d4072056d10b873c9d87509f4c5398802014c32)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "integrationArn", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnIntegrationConnectionProps",
    jsii_struct_bases=[],
    name_mapping={
        "environment_arn": "environmentArn",
        "integration_arn": "integrationArn",
    },
)
class CfnIntegrationConnectionProps:
    def __init__(
        self,
        *,
        environment_arn: builtins.str,
        integration_arn: builtins.str,
    ) -> None:
        '''Properties for defining a ``CfnIntegrationConnection``.

        :param environment_arn: The ARN of the environment to connect the integration configuration to.
        :param integration_arn: The ARN of the integration configuration to connect.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconnection.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            cfn_integration_connection_props = amplifygen3.CfnIntegrationConnectionProps(
                environment_arn="environmentArn",
                integration_arn="integrationArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7a27a18a69d8d81968566cab8886e52cf36c7147ae26b40948a106133b1ec26a)
            check_type(argname="argument environment_arn", value=environment_arn, expected_type=type_hints["environment_arn"])
            check_type(argname="argument integration_arn", value=integration_arn, expected_type=type_hints["integration_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "environment_arn": environment_arn,
            "integration_arn": integration_arn,
        }

    @builtins.property
    def environment_arn(self) -> builtins.str:
        '''The ARN of the environment to connect the integration configuration to.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconnection.html#cfn-amplifygen3-integrationconnection-environmentarn
        '''
        result = self._values.get("environment_arn")
        assert result is not None, "Required property 'environment_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def integration_arn(self) -> builtins.str:
        '''The ARN of the integration configuration to connect.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-integrationconnection.html#cfn-amplifygen3-integrationconnection-integrationarn
        '''
        result = self._values.get("integration_arn")
        assert result is not None, "Required property 'integration_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnIntegrationConnectionProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_amplifygen3_79e48b5f.INetworkConnectorRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnNetworkConnector(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnNetworkConnector",
):
    '''Resource Type definition for AWS::AmplifyGen3::NetworkConnector.

    A network connector connects AWS Amplify Gen 3 environments to a VPC in your account.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html
    :cloudformationResource: AWS::AmplifyGen3::NetworkConnector
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_amplifygen3 as amplifygen3
        
        cfn_network_connector = amplifygen3.CfnNetworkConnector(self, "MyCfnNetworkConnector",
            network_connector_name="networkConnectorName",
            network_connector_role_arn="networkConnectorRoleArn",
            security_group_ids=["securityGroupIds"],
            subnet_ids=["subnetIds"],
        
            # the properties below are optional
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
        network_connector_name: builtins.str,
        network_connector_role_arn: builtins.str,
        security_group_ids: typing.Sequence[builtins.str],
        subnet_ids: typing.Sequence[builtins.str],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::AmplifyGen3::NetworkConnector``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param network_connector_name: The name of the network connector. The name must be unique within the account and Region.
        :param network_connector_role_arn: The ARN of the IAM role in your account that grants the service access to your VPC.
        :param security_group_ids: The IDs of the security groups attached to the connector's network interfaces. They must belong to the connector's VPC.
        :param subnet_ids: The IDs of the subnets to place the connector in. The connector uses the VPC that the subnets belong to. Subnets given in an update must belong to that same VPC; to move the connector to another VPC, replace it.
        :param tags: The tags to apply to the network connector.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a5852d8ee4f5ce8031cf487fb2acfdc96422531bdbea8f6cd2e4fd63db31d310)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnNetworkConnectorProps(
            network_connector_name=network_connector_name,
            network_connector_role_arn=network_connector_role_arn,
            security_group_ids=security_group_ids,
            subnet_ids=subnet_ids,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForNetworkConnector")
    @builtins.classmethod
    def arn_for_network_connector(
        cls,
        resource: "_aws_amplifygen3_79e48b5f.INetworkConnectorRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__003af95751e93f0e05ca6138f6362de6d8a0f2834ff4bf430ad9d84fa1dc27a1)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForNetworkConnector", [resource]))

    @jsii.member(jsii_name="isCfnNetworkConnector")
    @builtins.classmethod
    def is_cfn_network_connector(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnNetworkConnector.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ee62f16b65fe8ff3e57a296ad9bcc69874660a3e756eeb293fe597976ed10237)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnNetworkConnector", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cfa5d683c57fc99bedac46d156622109e650a27bb2bc0cdba05bb9334c5db382)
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
            type_hints = cached_type_hints(_typecheckingstub__0a0f23a70c0759f1b5cc3dc296a3bbf6f123802d61d22db2d0fa6eae3cdd2cf4)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the network connector was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrNetworkConnectorArn")
    def attr_network_connector_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the network connector.

        :cloudformationAttribute: NetworkConnectorArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNetworkConnectorArn"))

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
    @jsii.member(jsii_name="networkConnectorRef")
    def network_connector_ref(
        self,
    ) -> "_aws_amplifygen3_79e48b5f.NetworkConnectorReference":
        '''A reference to a NetworkConnector resource.'''
        return typing.cast("_aws_amplifygen3_79e48b5f.NetworkConnectorReference", jsii.get(self, "networkConnectorRef"))

    @builtins.property
    @jsii.member(jsii_name="networkConnectorName")
    def network_connector_name(self) -> builtins.str:
        '''The name of the network connector.'''
        return typing.cast(builtins.str, jsii.get(self, "networkConnectorName"))

    @network_connector_name.setter
    def network_connector_name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__634880a9bd76ac2f07e2f1a7793ac080d5c7bae670a4867b93d390eb6508adc2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "networkConnectorName", value)

    @builtins.property
    @jsii.member(jsii_name="networkConnectorRoleArn")
    def network_connector_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role in your account that grants the service access to your VPC.'''
        return typing.cast(builtins.str, jsii.get(self, "networkConnectorRoleArn"))

    @network_connector_role_arn.setter
    def network_connector_role_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ae3f9b3cdbb43979385074871d8664175c3c3e507c81ec0af2dd7c8e6ceb18e5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "networkConnectorRoleArn", value)

    @builtins.property
    @jsii.member(jsii_name="securityGroupIds")
    def security_group_ids(self) -> typing.List[builtins.str]:
        '''The IDs of the security groups attached to the connector's network interfaces.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "securityGroupIds"))

    @security_group_ids.setter
    def security_group_ids(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9b43e29a5c924e94ae980be44b8e7f631cf06d8f964eadfb5eaef5e21f213556)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "securityGroupIds", value)

    @builtins.property
    @jsii.member(jsii_name="subnetIds")
    def subnet_ids(self) -> typing.List[builtins.str]:
        '''The IDs of the subnets to place the connector in.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "subnetIds"))

    @subnet_ids.setter
    def subnet_ids(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5b6620578d3d0830c63036c9e12e9d7e5f5ad04b824904580087ebc53263d7a5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "subnetIds", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to apply to the network connector.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ac7d9d493328596948ca41545ee932559fa6aa9d7ce1c4821eefd18b51279796)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_amplifygen3.CfnNetworkConnectorProps",
    jsii_struct_bases=[],
    name_mapping={
        "network_connector_name": "networkConnectorName",
        "network_connector_role_arn": "networkConnectorRoleArn",
        "security_group_ids": "securityGroupIds",
        "subnet_ids": "subnetIds",
        "tags": "tags",
    },
)
class CfnNetworkConnectorProps:
    def __init__(
        self,
        *,
        network_connector_name: builtins.str,
        network_connector_role_arn: builtins.str,
        security_group_ids: typing.Sequence[builtins.str],
        subnet_ids: typing.Sequence[builtins.str],
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnNetworkConnector``.

        :param network_connector_name: The name of the network connector. The name must be unique within the account and Region.
        :param network_connector_role_arn: The ARN of the IAM role in your account that grants the service access to your VPC.
        :param security_group_ids: The IDs of the security groups attached to the connector's network interfaces. They must belong to the connector's VPC.
        :param subnet_ids: The IDs of the subnets to place the connector in. The connector uses the VPC that the subnets belong to. Subnets given in an update must belong to that same VPC; to move the connector to another VPC, replace it.
        :param tags: The tags to apply to the network connector.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_amplifygen3 as amplifygen3
            
            cfn_network_connector_props = amplifygen3.CfnNetworkConnectorProps(
                network_connector_name="networkConnectorName",
                network_connector_role_arn="networkConnectorRoleArn",
                security_group_ids=["securityGroupIds"],
                subnet_ids=["subnetIds"],
            
                # the properties below are optional
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e1ff5ee17079cfcf12c8d9a1351d7b97015a430b38560a7e4b61dc6a8b887b70)
            check_type(argname="argument network_connector_name", value=network_connector_name, expected_type=type_hints["network_connector_name"])
            check_type(argname="argument network_connector_role_arn", value=network_connector_role_arn, expected_type=type_hints["network_connector_role_arn"])
            check_type(argname="argument security_group_ids", value=security_group_ids, expected_type=type_hints["security_group_ids"])
            check_type(argname="argument subnet_ids", value=subnet_ids, expected_type=type_hints["subnet_ids"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "network_connector_name": network_connector_name,
            "network_connector_role_arn": network_connector_role_arn,
            "security_group_ids": security_group_ids,
            "subnet_ids": subnet_ids,
        }
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def network_connector_name(self) -> builtins.str:
        '''The name of the network connector.

        The name must be unique within the account and Region.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html#cfn-amplifygen3-networkconnector-networkconnectorname
        '''
        result = self._values.get("network_connector_name")
        assert result is not None, "Required property 'network_connector_name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def network_connector_role_arn(self) -> builtins.str:
        '''The ARN of the IAM role in your account that grants the service access to your VPC.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html#cfn-amplifygen3-networkconnector-networkconnectorrolearn
        '''
        result = self._values.get("network_connector_role_arn")
        assert result is not None, "Required property 'network_connector_role_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def security_group_ids(self) -> typing.List[builtins.str]:
        '''The IDs of the security groups attached to the connector's network interfaces.

        They must belong to the connector's VPC.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html#cfn-amplifygen3-networkconnector-securitygroupids
        '''
        result = self._values.get("security_group_ids")
        assert result is not None, "Required property 'security_group_ids' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def subnet_ids(self) -> typing.List[builtins.str]:
        '''The IDs of the subnets to place the connector in.

        The connector uses the VPC that the subnets belong to. Subnets given in an update must belong to that same VPC; to move the connector to another VPC, replace it.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html#cfn-amplifygen3-networkconnector-subnetids
        '''
        result = self._values.get("subnet_ids")
        assert result is not None, "Required property 'subnet_ids' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags to apply to the network connector.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-amplifygen3-networkconnector.html#cfn-amplifygen3-networkconnector-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnNetworkConnectorProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnApp",
    "CfnAppProps",
    "CfnDomainAssociation",
    "CfnDomainAssociationProps",
    "CfnEnvironment",
    "CfnEnvironmentProps",
    "CfnIntegrationConfiguration",
    "CfnIntegrationConfigurationProps",
    "CfnIntegrationConnection",
    "CfnIntegrationConnectionProps",
    "CfnNetworkConnector",
    "CfnNetworkConnectorProps",
]

publication.publish()

def _typecheckingstub__7e98b4855b9062641e69ca9c2ea4e340a00a9813df2e437a306df8013c62ad97(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    app_name: builtins.str,
    preview_environment: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.PrescribedEnvironmentProperty, typing.Dict[builtins.str, typing.Any]]],
    production_environment: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.PrescribedEnvironmentProperty, typing.Dict[builtins.str, typing.Any]]],
    backend: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppBackendProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    source_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppSourceConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    web: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppWebProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d0c3d135026eff59316543c441782673e4d68cd2b5f945d892ca3b7cf5cca2d4(
    resource: _aws_amplifygen3_79e48b5f.IAppRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8cea12433b4195fa271b2aec67aa169ef07e3ea737e5c936e8deb1c2cfb298f2(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3de6bfd35f3ed00e36260eefedfb2af20b6a33c35643a813db6609f764d54f11(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__60ce6d2fb57518b5e76aa16bb7b2cad0e0b389b0978ec6316387f715e91481a9(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7269772b8e5ae795954f8cea9ee18acb7e220d9513a6b969ee391a0c1e079d7a(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e2854b68f9e7ed7e080e36700fb8075ee0fd062a98849c549e352f97ce85b058(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnApp.PrescribedEnvironmentProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4024ead83d1c3cfb4271a6129e457f48f3da437806de61c4e21697a2722be592(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnApp.PrescribedEnvironmentProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cabbbc7bad0845c90f06eb22af4a83bd188e84b81880dd75824459c7d722fc83(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnApp.AppBackendProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__382e0810b674a736d95d86d1725e6dd3c5ffb1c50224c6822431c45ef5dbbbc5(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnApp.AppSourceConfigProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__299d52880d0f3ea133d4ee42496e3820c7e7c5bf299ca1251b7a9cb5c35602c4(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f6eaf097541a259dd3764428f43881f4fb46ef4132b13e086108919327a392a(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnApp.AppWebProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0101e6258039aa931f4641e649f1cf87340391ceeadb875aba179fcfea8047b6(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__57c7f7269978a8e2ad6e138e5b6f158a679a904bde0631817748a5973a17ea3b(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AccessLogCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AccessLogS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__443b06b72577c1ef3a88469e3aae966b1a5514102d470a1b1c298b491e781013(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__49205f04e8915239a671023f4234c03fb718c301d36ab789b96dd941ec5b6e98(
    *,
    migrations_directory: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b55e121a45ca635bdc5d2277906dd3a60411662aabff1053a0021fd54376a4e3(
    *,
    git_hub_source: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.GitHubSourceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    git_lab_source: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.GitLabSourceProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1f5c25d5caf3f48f7b649ec653647e720dec30bb81405dbb804240ea9c715565(
    *,
    build_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.BuildConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3310072f73cfcbc91eb3b3269cb6651bdb2fbfb6d0e4bf2224bc7c12a9943fda(
    *,
    build_command: builtins.str,
    install_command: builtins.str,
    output_directory: builtins.str,
    root_directory: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4e9d3d23908ec97a411b069ec0b09998a200624476b645be7554c443965f6f80(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9e378501792940ea74fc2e8632d7ae2e1f53543bb5ae2f1084296ddbded9c401(
    *,
    backup_retention_days: typing.Optional[jsii.Number] = None,
    max_backend_capacity_units: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__41d7843b886326387ab11466976d16250ab568c9e48ae0db6792c72f848a5f7b(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.DatabaseCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.DatabaseS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__603c72d04048a6bad6edcd1f3e4ed53a3ef9b48e3a1be2b761e9edfb307c1937(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f5961bb9b32cd461a8b7d93c79f92668d35787dc5be1ad433177f3fd4e69e22e(
    *,
    routing_mode: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db759dd4c60984dd7384634cd0dee1d76533ca73a1a48ab5d5824774147e893d(
    *,
    auth: typing.Any = None,
    database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.DatabaseConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    database_log_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.DatabaseLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fc9510f8c653bcedef57ebaab74f1c73d337159d804d353613c1bc439f849eae(
    *,
    git_source: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.GitSourceProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1008bafd1d18bbfc7ba6d05f69301afb8da6f4d1a633b1026d93eb93b5ea105c(
    *,
    key: builtins.str,
    type: builtins.str,
    comment: typing.Optional[builtins.str] = None,
    scope: typing.Optional[builtins.str] = None,
    value: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__371e38ccb7a6ddad4d208edf073d1391248b06c5a050c189ed408fe460024c69(
    *,
    access_log_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AccessLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    environment_alias_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.EnvironmentAliasConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    skew_protection_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.SkewProtectionConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3f10c55621b1e6cf24aa267391c458f0b450f72d040e5a89354520f616a5ec22(
    *,
    production_branch: builtins.str,
    repository_url: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bb7241d0286562a7e70556b42a097569fa60ce5fd71a05152547e6c2f8972717(
    *,
    owner: builtins.str,
    production_branch: builtins.str,
    repository_url: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__69989aba68d7ee5907963a86526179bd84ff45cd78bf0b235bf2bb5eaf42258b(
    *,
    branch_match_patterns: typing.Sequence[builtins.str],
    deployment_trigger_events: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b8bb8eba9a023843a664eacf475a75f8ae146a8b12665d3953eeba17b252ff36(
    *,
    preset_config: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.PresetConfigProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f56b408760c79971da28d389b42739f5f64400a2c60751e7be212e9a7f31f2a5(
    *,
    build_network_connector_arn: typing.Optional[builtins.str] = None,
    compute_network_connector_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__92c7b106fb5eb19cf0390a4bae306a75d578c3bd86a27bcee2b711cde4ebb6b4(
    *,
    environment_role_arn: builtins.str,
    backend: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.EnvironmentBackendProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    created_at: typing.Optional[builtins.str] = None,
    environment_arn: typing.Optional[builtins.str] = None,
    environment_name: typing.Optional[builtins.str] = None,
    environment_role_permission_mode: typing.Optional[builtins.str] = None,
    environment_variables: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.EnvironmentVariableProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    gradual_rollout_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.GradualRolloutConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    network_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.NetworkConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    source_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.EnvironmentSourceConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    waf_log_configs: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.WafLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    web: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.EnvironmentWebProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0624ca781e35ccd44c4c9e8085594dc84361cf1b54294dacf792432fd0ecad1d(
    *,
    preset: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b0e3eefe7883fb18f84a63be5a283b91ed11e3be8b03b0ef1ce41ac0d835e24e(
    *,
    cookie_max_age_seconds: typing.Optional[jsii.Number] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8bde8d53dad69efbe1f15f343a82f66388c47575af8c288f802f75d897168d89(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
    scope: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e3aa1a7ebea0bec09f0ec59fae152dab8fa0c19cb96830e661d207a15bfcfbf8(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.WafCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.WafS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a8d2492c77a7605e3e53fbc024d8e3da35a5ac159cf517724fec93755a0d2d4(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
    scope: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f47317d45f928e4d9ccd5ee65a2bc0f5af892d77cf5af7fb5686f95a447dde4b(
    *,
    app_name: builtins.str,
    preview_environment: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.PrescribedEnvironmentProperty, typing.Dict[builtins.str, typing.Any]]],
    production_environment: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.PrescribedEnvironmentProperty, typing.Dict[builtins.str, typing.Any]]],
    backend: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppBackendProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    source_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppSourceConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    web: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnApp.AppWebProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__025abfea75b1df0dca22cc1d394c089363c0be62dba9450ba0a592a8e99c5aca(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    app_name: builtins.str,
    dns_management_type: builtins.str,
    domain_name: builtins.str,
    routing: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnDomainAssociation.RoutingProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7ffcd12d3c3675557e3904c971310db857b6a6f97fefdb1d7875cf0ed4e554fa(
    resource: _aws_amplifygen3_79e48b5f.IDomainAssociationRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__834de0bdc553dfe0d9f15e57b94e677608dfac909891b5d0999718b456dce27b(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__176a0743282b3ce14bd88b815852466a01182090657b54149f3444921be45859(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2260d083db7ce68ed8d2e9f7d2f374a8ad9f2d03b7b1e00fa9d942c048ee8d24(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a76bb4afdf9a0f0c464c5952f54d60a63c13f13eeca010653cb03b70009bf32e(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__36e6d9403d04b5d042f3938e0d6b758768cddc4caba2a17640124fa2e7c1a748(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8a7780b4e45a10852194ce61c37f5e73f0164f34ceb05d40701ab34ca9b4a0c3(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__565c45605558d63f24db5558b7ee5b771672d7a78c13d478ec5e62e0904b6e97(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnDomainAssociation.RoutingProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d7360f034af3c72f0e51355e236ac5e8e7ea14d2a10e79d1d3b1d46ceb82df1b(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b3e819b2b9b97581be1e91ad900c780d8175829a8509c7ad34845ab0cf3ae920(
    *,
    alias_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__41ac1adb2c2ea2251d74993db0371b40320a946ad1a154c2b62288fdf345936c(
    *,
    status_code: builtins.str,
    target_url: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3e811c9b9efc2a2b713263c3269369250756e8555979f108363e9fe40d724933(
    *,
    alias: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnDomainAssociation.AliasRoutingProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    redirect: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnDomainAssociation.RedirectRoutingProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__12dd2fe0abe0c8cf7075e805752fb100ad955c1f1fb66b764e5f1bf7b6e1c48d(
    *,
    app_name: builtins.str,
    dns_management_type: builtins.str,
    domain_name: builtins.str,
    routing: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnDomainAssociation.RoutingProperty, typing.Dict[builtins.str, typing.Any]]],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3ae3235908e40e8f92f4ead79737a4777aacc89bd51d767ba439912bb0f963b3(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    app_name: builtins.str,
    environment_name: builtins.str,
    environment_role_arn: builtins.str,
    backend: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentBackendProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    environment_role_permission_mode: typing.Optional[builtins.str] = None,
    environment_variables: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentVariableProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    gradual_rollout_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.GradualRolloutConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    network_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.NetworkConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    source_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentSourceConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    waf_log_configs: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.WafLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    web: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentWebProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__70ab99591f519ac8e50833e8498c8185d2d12b943b5fe8501e66de2c498db860(
    resource: _aws_amplifygen3_79e48b5f.IEnvironmentRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f68d57dddcf5de44a839f9bb7f11ab4dc37840533d2f5ef89c81228b055c3772(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5b6561d8f47e5d88d4bcf3c2285328a62b23bb0faa8bc59f32ea4b4319457815(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d4929974d9a37fcf0cb371d02731ac7d2bb0e26329975334836955b36b53a583(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a654370c0ae764dc282527be4abfbc93ee920d4c7d6f1ac48ef0229777d9944a(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__15199e87101bbd3f543d81adcc210ce5eecc6ce3e88a37b3944c85622d9fc64e(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__18f32c0cf7fc0bf6c3bc1f886c4d160bf1413af125d8eb84915aaf13a04a77ca(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ec73db025437a2049bc4f9f0b0d0e1ed06fe730ff4b509333104b2efc6cbb520(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.EnvironmentBackendProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d92a4be05344bca513e09c23bb8b7f00bd03a15bbdce4de7f29e8b522e1c5363(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e1f6ea4ba8835e3c08a5f886b60f880470f1906c0edb2b7073df694b0bef5c60(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.EnvironmentVariableProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7b78dabe32b6ea1c71647230e0daab32a11257f25291e35073636a8953c84b9b(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.GradualRolloutConfigProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__23c63e7dbee07259e5eac7733bde55a735744b3ead93cdc34ccdf9ccdc93b72e(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.NetworkConfigProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ffe1b34bcd4e63e5045333da8954ce4baa74c3d0787638004fdf7cd057d55ffb(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.EnvironmentSourceConfigProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__143636182275e40a193fb09a7d0a67be5a9b196a449d9e456ed3fd9cba528987(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__132ca9424f24c1da9f7442284a5b3f6e1a5bb20053de7ca6e7957a6b903e2e51(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.WafLogConfigProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8ed47817c6407606f95afab62575c0bbb528cd9ff05b1744b1eb190a357ce903(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnEnvironment.EnvironmentWebProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__73d4b4992bf8888b1ff7274b46fd8b06dce025a930b9ff11cd8db58b4cb680c6(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4c78d1bb29b902987e9559fea97baaabc45a56ddc83b2acbe8ef17a4e1de8ae2(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.AccessLogCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.AccessLogS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__85434a8d79477e992052cb93186fe72d145ac9a0501acd7f9c82be22067c92b5(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7f43816c731c12503ce0ab5f86ccc962176a7f2ebf7c4bcba1b15af36c93148a(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4162c2644dc36b102a32e8c67efb89a7acf5998bcc872342c5743e502004dbdb(
    *,
    backup_retention_days: typing.Optional[jsii.Number] = None,
    max_backend_capacity_units: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__629ad1cfc7748aabfc71de6fc5bf50d4a63179767a0ae7e47b4373137de50f44(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.DatabaseCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.DatabaseS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__abfa1493b4a4aee3c63256e130c64ff20b3848edd9fef5b80fba679fe27291ca(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d5aa28016fd920a0c6f5d41b2131e6a3ed3ec3935f24959b5d46f42540e889f(
    *,
    routing_mode: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c488c15aa32278cad09a03b4c7ad285023bd7da1121ce0d8a13fcc9be98d6cf0(
    *,
    auth: typing.Any = None,
    database: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.DatabaseConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    database_log_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.DatabaseLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f4315699a17cfafb5e0631ddd7a0248cfb72a71cf68afa0ca570da32e9a02da(
    *,
    git_source: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.GitSourceProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__85e82685d0f2061d91dc75ca59e4b5e06d5034276f04b133b37996dbb5bfc65d(
    *,
    key: builtins.str,
    type: builtins.str,
    comment: typing.Optional[builtins.str] = None,
    scope: typing.Optional[builtins.str] = None,
    value: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__266669bf5e8874653fbfcf3c18b5320556b8d1fd8737e10f1fae3c4b8d5faa53(
    *,
    access_log_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.AccessLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    environment_alias_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentAliasConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    skew_protection_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.SkewProtectionConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c441835a8d2726b126cba6b850498c34eb270cbb4dea54d0a4b77d11bc5ec26a(
    *,
    branch_match_patterns: typing.Sequence[builtins.str],
    deployment_trigger_events: typing.Optional[typing.Sequence[builtins.str]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ee91cca38f1dc8e7ce43ddad9723868ab413694429c8889a5aea6d206e77a6fb(
    *,
    preset_config: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.PresetConfigProperty, typing.Dict[builtins.str, typing.Any]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bbd706ed8cb4583f71a4c24ac4d019dc6963fae98c82307e3c95821373732e35(
    *,
    build_network_connector_arn: typing.Optional[builtins.str] = None,
    compute_network_connector_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__34c90eb648fdae41fc7396e629e9585c0d25dfdc1a5dab66c27e121e605dc238(
    *,
    preset: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__31d72a483c53a5b1c151b9ab33ce6e9b5af985b37098d65b5941a1a5979b0109(
    *,
    cookie_max_age_seconds: typing.Optional[jsii.Number] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f35b7b6901c15e9abbe3488d2123f7306a50614d0cb6b4e925769017324915c3(
    *,
    status: builtins.str,
    log_group_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
    scope: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__09607d1e3e2821bc56c7271ba8b51d625c2f0dd9fe3d0a571325e94718acfa3e(
    *,
    cloud_watch_logs_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.WafCloudWatchLogsConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.WafS3ConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6fc0dabaf29bf2747de99ff02da44ff8c3a65a2ce43647a8534fe304cfe4ee99(
    *,
    status: builtins.str,
    bucket_arn: typing.Optional[builtins.str] = None,
    sampling_rate: typing.Optional[jsii.Number] = None,
    scope: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fcfd0c2ec3d1ad1591ea3a11f200fdb21e8e6eb4bec1cedf0fd8509623928006(
    *,
    app_name: builtins.str,
    environment_name: builtins.str,
    environment_role_arn: builtins.str,
    backend: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentBackendProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    environment_role_permission_mode: typing.Optional[builtins.str] = None,
    environment_variables: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentVariableProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    gradual_rollout_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.GradualRolloutConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    network_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.NetworkConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    source_config: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentSourceConfigProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    waf_log_configs: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.WafLogConfigProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    web: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnEnvironment.EnvironmentWebProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b157adbc432f0390e1ec3e772fbc5d5abb1d2b09870fcf9b4c80e7f51807fdd3(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    integration_name: builtins.str,
    integration_type_id: builtins.str,
    environment_variables: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.EnvironmentVariableProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    resource_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.ResourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6de245798b2707d20efd06b3e946489ac797bd2d56cc5c55832d461423e9c11e(
    resource: _aws_amplifygen3_79e48b5f.IIntegrationConfigurationRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8854850bb993d51216cfde6dbe4c9607b9fcea9fbd9ab4514bdea1ee275acdd3(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    integration_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__17fbd308090846e9d9e85b142092f4d7c4160cf488879cc50f244e5c06d12e1e(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f332afc220b104f652a229cf5a8799bc5b56c0b1ca45dba7cad864601c55094e(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__91e371721f62700ef3919de7ca2726df6192605ecb01275f0c1ad8613b1ceed3(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6dff6ff783c94a671422aadcfbde991d93e8d0d5f8baa9f52ba576e238b85391(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cdf236f083fb2bf8d6699fe08ad84720c73ea79d380c443d615616d89f211e50(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7bb0ada613c07faba131eb6622641c95857638a41338e3127a2cc37a88e1b627(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnIntegrationConfiguration.EnvironmentVariableProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1eb9de156a3f9207f82dfe48d0600502012690c850865f3f7ddf44c684ec2682(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnIntegrationConfiguration.ResourceConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a3eac3cd16b5287d79b1e7cb4195b7417d94b2100cf3151ba14fb8112792db15(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__311ab91dfdb568f6c34d4d8d024a7445d1de8ea54aa2d966fc585c33180577d4(
    *,
    region_name: builtins.str,
    model_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__97394ef15bc7e8d7fa8448707d266083e9df12ae37a097202bf7ba5561aa2b38(
    *,
    resource_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9d995140f01933029cd6a4b734520ca11ee756e98d960b8b6f58ae65431008b4(
    *,
    cluster_arn: builtins.str,
    database_user: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d61a0cfbc9c04f731409308c2c1d2f3f8fa46df3fcaccc951c178f2b8d6373cc(
    *,
    key: builtins.str,
    key_override: typing.Optional[builtins.str] = None,
    type: typing.Optional[builtins.str] = None,
    value: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__86fdc3e93370db715fe65bdf9de9238a091cde1ad3c12f93453b872c175ca582(
    *,
    bedrock: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.BedrockConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    custom: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.CustomConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    dsql: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.DsqlConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    s3: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.S3ConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__981f80197e837ec6a5a32ae1055105609db13eca714531bc79ebc66a5782c74a(
    *,
    bucket_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__316ae684e2af06ec1bacc6b9c96b6e8471438587f86a392bfcb5e87927a752ab(
    *,
    integration_name: builtins.str,
    integration_type_id: builtins.str,
    environment_variables: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.EnvironmentVariableProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    resource_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnIntegrationConfiguration.ResourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__76624bfbbb4ac67382155651e67331fcf50344403660309fb442fb954bbddef4(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    environment_arn: builtins.str,
    integration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aac4e023e25c85a39d62cf2702a68e2771a6635ca8da661b8d7601e3f4bd2d12(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5544e1439af787cab8a2e02c8b642efa49244d839555d9a5f2f598d217ba25e8(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2474af155bd12125dd0ccba9ec9c474ee8bf767c61059a01598c2b43a224918f(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__600ab3fc1773e7db9b1ef083eaeab443caa64030366070e6d48e7e364c0ced32(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f3102e9d0ccc14fa9e20cb2d6d4072056d10b873c9d87509f4c5398802014c32(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7a27a18a69d8d81968566cab8886e52cf36c7147ae26b40948a106133b1ec26a(
    *,
    environment_arn: builtins.str,
    integration_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a5852d8ee4f5ce8031cf487fb2acfdc96422531bdbea8f6cd2e4fd63db31d310(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    network_connector_name: builtins.str,
    network_connector_role_arn: builtins.str,
    security_group_ids: typing.Sequence[builtins.str],
    subnet_ids: typing.Sequence[builtins.str],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__003af95751e93f0e05ca6138f6362de6d8a0f2834ff4bf430ad9d84fa1dc27a1(
    resource: _aws_amplifygen3_79e48b5f.INetworkConnectorRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ee62f16b65fe8ff3e57a296ad9bcc69874660a3e756eeb293fe597976ed10237(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cfa5d683c57fc99bedac46d156622109e650a27bb2bc0cdba05bb9334c5db382(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0a0f23a70c0759f1b5cc3dc296a3bbf6f123802d61d22db2d0fa6eae3cdd2cf4(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__634880a9bd76ac2f07e2f1a7793ac080d5c7bae670a4867b93d390eb6508adc2(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ae3f9b3cdbb43979385074871d8664175c3c3e507c81ec0af2dd7c8e6ceb18e5(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9b43e29a5c924e94ae980be44b8e7f631cf06d8f964eadfb5eaef5e21f213556(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5b6620578d3d0830c63036c9e12e9d7e5f5ad04b824904580087ebc53263d7a5(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ac7d9d493328596948ca41545ee932559fa6aa9d7ce1c4821eefd18b51279796(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e1ff5ee17079cfcf12c8d9a1351d7b97015a430b38560a7e4b61dc6a8b887b70(
    *,
    network_connector_name: builtins.str,
    network_connector_role_arn: builtins.str,
    security_group_ids: typing.Sequence[builtins.str],
    subnet_ids: typing.Sequence[builtins.str],
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
