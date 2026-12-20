r'''
# AWS::ODB Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_odb as odb
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for ODB construct libraries](https://constructs.dev/search?q=odb)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::ODB resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_ODB.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::ODB](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_ODB.html).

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
    import aws_cdk.interfaces.aws_odb as _aws_odb_a2fc65b3
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_odb_a2fc65b3 = _LazyImport("aws_cdk.interfaces.aws_odb")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.IAutonomousDatabaseRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnAutonomousDatabase(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase",
):
    '''The AWS::ODB::AutonomousDatabase resource creates an Oracle Database@AWS Autonomous Database.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html
    :cloudformationResource: AWS::ODB::AutonomousDatabase
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_autonomous_database = odb.CfnAutonomousDatabase(self, "MyCfnAutonomousDatabase",
            admin_password_source="adminPasswordSource",
            admin_password_source_configuration=odb.CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty(
                secret_arn="secretArn",
        
                # the properties below are optional
                external_id_type="externalIdType",
                iam_role_arn="iamRoleArn"
            ),
            allowlisted_ips=["allowlistedIps"],
            autonomous_maintenance_schedule_type="autonomousMaintenanceScheduleType",
            backup_retention_period_in_days=123,
            byol_compute_count_limit=123,
            character_set="characterSet",
            compute_count=123,
            cpu_core_count=123,
            customer_contacts_to_send_to_oci=[odb.CfnAutonomousDatabase.CustomerContactProperty(
                email="email"
            )],
            database_edition="databaseEdition",
            data_storage_size_in_g_bs=123,
            data_storage_size_in_t_bs=123,
            db_name="dbName",
            db_tools_details=[odb.CfnAutonomousDatabase.DatabaseToolProperty(
                compute_count=123,
                is_enabled=False,
                max_idle_time_in_minutes=123,
                name="name"
            )],
            db_version="dbVersion",
            db_workload="dbWorkload",
            display_name="displayName",
            encryption_key_configuration=odb.CfnAutonomousDatabase.EncryptionKeyConfigurationProperty(
                aws_encryption_key=odb.CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty(
                    external_id_type="externalIdType",
                    iam_role_arn="iamRoleArn",
                    kms_key_id="kmsKeyId"
                )
            ),
            encryption_key_provider="encryptionKeyProvider",
            is_auto_scaling_enabled=False,
            is_auto_scaling_for_storage_enabled=False,
            is_backup_retention_locked=False,
            is_local_data_guard_enabled=False,
            is_mtls_connection_required=False,
            license_model="licenseModel",
            local_adg_auto_failover_max_data_loss_limit=123,
            long_term_backup_schedule=odb.CfnAutonomousDatabase.LongTermBackupScheduleProperty(
                is_disabled=False,
                repeat_cadence="repeatCadence",
                retention_period_in_days=123,
                time_of_backup="timeOfBackup"
            ),
            ncharacter_set="ncharacterSet",
            odb_network_id="odbNetworkId",
            open_mode="openMode",
            permission_level="permissionLevel",
            private_endpoint_ip="privateEndpointIp",
            private_endpoint_label="privateEndpointLabel",
            resource_pool_leader_id="resourcePoolLeaderId",
            resource_pool_summary=odb.CfnAutonomousDatabase.ResourcePoolSummaryProperty(
                is_disabled=False,
                pool_size=123
            ),
            scheduled_operations=[odb.CfnAutonomousDatabase.ScheduledOperationDetailsProperty(
                day_of_week="dayOfWeek",
        
                # the properties below are optional
                scheduled_start_time="scheduledStartTime",
                scheduled_stop_time="scheduledStopTime"
            )],
            source="source",
            source_configuration=odb.CfnAutonomousDatabase.SourceConfigurationProperty(
                clone_to_refreshable=odb.CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty(
                    source_autonomous_database_id="sourceAutonomousDatabaseId",
        
                    # the properties below are optional
                    auto_refresh_frequency_in_seconds=123,
                    auto_refresh_point_lag_in_seconds=123,
                    clone_type="cloneType",
                    open_mode="openMode",
                    refreshable_mode="refreshableMode",
                    time_of_auto_refresh_start="timeOfAutoRefreshStart"
                ),
                cross_region_data_guard=odb.CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty(
                    source_autonomous_database_arn="sourceAutonomousDatabaseArn"
                ),
                cross_region_disaster_recovery=odb.CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty(
                    remote_disaster_recovery_type="remoteDisasterRecoveryType",
                    source_autonomous_database_arn="sourceAutonomousDatabaseArn",
        
                    # the properties below are optional
                    is_replicate_automatic_backups=False
                ),
                database_clone=odb.CfnAutonomousDatabase.DatabaseCloneConfigurationProperty(
                    clone_type="cloneType",
                    source_autonomous_database_id="sourceAutonomousDatabaseId"
                ),
                point_in_time_restore=odb.CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty(
                    clone_type="cloneType",
                    source_autonomous_database_id="sourceAutonomousDatabaseId",
        
                    # the properties below are optional
                    clone_table_space_list=[123],
                    timestamp="timestamp",
                    use_latest_available_backup_timestamp=False
                ),
                restore_from_backup=odb.CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty(
                    autonomous_database_backup_id="autonomousDatabaseBackupId",
                    clone_type="cloneType",
        
                    # the properties below are optional
                    clone_table_space_list=[123]
                )
            ),
            standby_allowlisted_ips=["standbyAllowlistedIps"],
            standby_allowlisted_ips_source="standbyAllowlistedIpsSource",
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
        admin_password_source: typing.Optional[builtins.str] = None,
        admin_password_source_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
        autonomous_maintenance_schedule_type: typing.Optional[builtins.str] = None,
        backup_retention_period_in_days: typing.Optional[jsii.Number] = None,
        byol_compute_count_limit: typing.Optional[jsii.Number] = None,
        character_set: typing.Optional[builtins.str] = None,
        compute_count: typing.Optional[jsii.Number] = None,
        cpu_core_count: typing.Optional[jsii.Number] = None,
        customer_contacts_to_send_to_oci: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.CustomerContactProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        database_edition: typing.Optional[builtins.str] = None,
        data_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
        data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        db_name: typing.Optional[builtins.str] = None,
        db_tools_details: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.DatabaseToolProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        db_version: typing.Optional[builtins.str] = None,
        db_workload: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        encryption_key_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.EncryptionKeyConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        encryption_key_provider: typing.Optional[builtins.str] = None,
        is_auto_scaling_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_auto_scaling_for_storage_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_backup_retention_locked: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_local_data_guard_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_mtls_connection_required: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        local_adg_auto_failover_max_data_loss_limit: typing.Optional[jsii.Number] = None,
        long_term_backup_schedule: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.LongTermBackupScheduleProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ncharacter_set: typing.Optional[builtins.str] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        open_mode: typing.Optional[builtins.str] = None,
        permission_level: typing.Optional[builtins.str] = None,
        private_endpoint_ip: typing.Optional[builtins.str] = None,
        private_endpoint_label: typing.Optional[builtins.str] = None,
        resource_pool_leader_id: typing.Optional[builtins.str] = None,
        resource_pool_summary: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.ResourcePoolSummaryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        scheduled_operations: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.ScheduledOperationDetailsProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        source: typing.Optional[builtins.str] = None,
        source_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.SourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        standby_allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
        standby_allowlisted_ips_source: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::AutonomousDatabase``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param admin_password_source: The source of the ADMIN password. Only passwords stored in AWS Secrets Manager are supported through CloudFormation.
        :param admin_password_source_configuration: The AWS Secrets Manager configuration for the ADMIN password.
        :param allowlisted_ips: The client IP access control list (ACL).
        :param autonomous_maintenance_schedule_type: The maintenance schedule type.
        :param backup_retention_period_in_days: The retention period for automatic backups, in days.
        :param byol_compute_count_limit: The maximum compute count that can be used with a bring-your-own-license model.
        :param character_set: The character set for the Autonomous Database.
        :param compute_count: The compute amount (ECPUs) available to the database.
        :param cpu_core_count: The number of CPU cores (OCPUs) available to the database.
        :param customer_contacts_to_send_to_oci: The contacts that receive maintenance notifications from Oracle.
        :param database_edition: The Oracle Database edition that applies to the Autonomous Database.
        :param data_storage_size_in_g_bs: The quantity of data in the database, in gigabytes.
        :param data_storage_size_in_t_bs: The quantity of data in the database, in terabytes.
        :param db_name: The database name.
        :param db_tools_details: The database tools configuration.
        :param db_version: A valid Oracle Database version for Autonomous Database.
        :param db_workload: The Autonomous Database workload type.
        :param display_name: The user-friendly name for the Autonomous Database.
        :param encryption_key_configuration: The customer-managed encryption key configuration for the Autonomous Database.
        :param encryption_key_provider: The provider of the encryption key for the Autonomous Database.
        :param is_auto_scaling_enabled: Indicates whether compute auto scaling is enabled.
        :param is_auto_scaling_for_storage_enabled: Indicates whether storage auto scaling is enabled.
        :param is_backup_retention_locked: Indicates whether the backup retention period is locked.
        :param is_local_data_guard_enabled: Indicates whether local Autonomous Data Guard is enabled.
        :param is_mtls_connection_required: Indicates whether the Autonomous Database requires mTLS connections.
        :param license_model: The Oracle license model that applies to the Autonomous Database.
        :param local_adg_auto_failover_max_data_loss_limit: The maximum data loss limit, in seconds, for local Autonomous Data Guard automatic failover.
        :param long_term_backup_schedule: The long-term backup schedule configuration.
        :param ncharacter_set: The national character set for the Autonomous Database.
        :param odb_network_id: The ID or ARN of the ODB network for the Autonomous Database.
        :param open_mode: The open mode of the Autonomous Database.
        :param permission_level: The permission level of the Autonomous Database.
        :param private_endpoint_ip: The private endpoint IP address for the Autonomous Database.
        :param private_endpoint_label: The private endpoint label for the Autonomous Database.
        :param resource_pool_leader_id: The ID or ARN of the elastic resource pool leader.
        :param resource_pool_summary: Summary information about the elastic resource pool.
        :param scheduled_operations: The scheduled start and stop times for the Autonomous Database.
        :param source: The source from which to create the Autonomous Database. NONE creates an empty database.
        :param source_configuration: The source configuration used to create the Autonomous Database from an existing database, a backup, or a cross-Region peer. Specify exactly one member, matching the Source property.
        :param standby_allowlisted_ips: The client IP access control list for the standby database.
        :param standby_allowlisted_ips_source: The source of the standby access control list.
        :param tags: The list of resource tags applied to the Autonomous Database.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bfcf37411efdc98dece67631b15e12c454a4193a026e98e6c527fc9ae8fc312b)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnAutonomousDatabaseProps(
            admin_password_source=admin_password_source,
            admin_password_source_configuration=admin_password_source_configuration,
            allowlisted_ips=allowlisted_ips,
            autonomous_maintenance_schedule_type=autonomous_maintenance_schedule_type,
            backup_retention_period_in_days=backup_retention_period_in_days,
            byol_compute_count_limit=byol_compute_count_limit,
            character_set=character_set,
            compute_count=compute_count,
            cpu_core_count=cpu_core_count,
            customer_contacts_to_send_to_oci=customer_contacts_to_send_to_oci,
            database_edition=database_edition,
            data_storage_size_in_g_bs=data_storage_size_in_g_bs,
            data_storage_size_in_t_bs=data_storage_size_in_t_bs,
            db_name=db_name,
            db_tools_details=db_tools_details,
            db_version=db_version,
            db_workload=db_workload,
            display_name=display_name,
            encryption_key_configuration=encryption_key_configuration,
            encryption_key_provider=encryption_key_provider,
            is_auto_scaling_enabled=is_auto_scaling_enabled,
            is_auto_scaling_for_storage_enabled=is_auto_scaling_for_storage_enabled,
            is_backup_retention_locked=is_backup_retention_locked,
            is_local_data_guard_enabled=is_local_data_guard_enabled,
            is_mtls_connection_required=is_mtls_connection_required,
            license_model=license_model,
            local_adg_auto_failover_max_data_loss_limit=local_adg_auto_failover_max_data_loss_limit,
            long_term_backup_schedule=long_term_backup_schedule,
            ncharacter_set=ncharacter_set,
            odb_network_id=odb_network_id,
            open_mode=open_mode,
            permission_level=permission_level,
            private_endpoint_ip=private_endpoint_ip,
            private_endpoint_label=private_endpoint_label,
            resource_pool_leader_id=resource_pool_leader_id,
            resource_pool_summary=resource_pool_summary,
            scheduled_operations=scheduled_operations,
            source=source,
            source_configuration=source_configuration,
            standby_allowlisted_ips=standby_allowlisted_ips,
            standby_allowlisted_ips_source=standby_allowlisted_ips_source,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForAutonomousDatabase")
    @builtins.classmethod
    def arn_for_autonomous_database(
        cls,
        resource: "_aws_odb_a2fc65b3.IAutonomousDatabaseRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fe75eeeaf2d64425caaaba66857f2fa146576faf58b0f00b28b3b0e6c4500682)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForAutonomousDatabase", [resource]))

    @jsii.member(jsii_name="isCfnAutonomousDatabase")
    @builtins.classmethod
    def is_cfn_autonomous_database(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnAutonomousDatabase.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__954baae5301f1e023214106ee527d2613179a57fc5ed7f66f4f87bf629788d59)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnAutonomousDatabase", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fbdd602a2657fcb7a1cbecc34a5aad236f136b8a961e2f9cdb3ed964bdcad266)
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
            type_hints = cached_type_hints(_typecheckingstub__453df84e44fb5bc8f1a306fdc499c68ee045e972da4b8ea3e0fd424d1e8352d3)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrActualUsedDataStorageSizeInTBs")
    def attr_actual_used_data_storage_size_in_t_bs(
        self,
    ) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The actual amount of storage used, in terabytes.

        :cloudformationAttribute: ActualUsedDataStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrActualUsedDataStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrAllocatedStorageSizeInTBs")
    def attr_allocated_storage_size_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The amount of storage allocated, in terabytes.

        :cloudformationAttribute: AllocatedStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrAllocatedStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrApexDetails")
    def attr_apex_details(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Oracle APEX Application Development details.

        :cloudformationAttribute: ApexDetails
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrApexDetails"))

    @builtins.property
    @jsii.member(jsii_name="attrAutonomousDatabaseArn")
    def attr_autonomous_database_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the Autonomous Database.

        :cloudformationAttribute: AutonomousDatabaseArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAutonomousDatabaseArn"))

    @builtins.property
    @jsii.member(jsii_name="attrAutonomousDatabaseId")
    def attr_autonomous_database_id(self) -> builtins.str:
        '''The unique identifier of the Autonomous Database.

        :cloudformationAttribute: AutonomousDatabaseId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAutonomousDatabaseId"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailabilityZone")
    def attr_availability_zone(self) -> builtins.str:
        '''The Availability Zone of the Autonomous Database.

        :cloudformationAttribute: AvailabilityZone
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAvailabilityZone"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailabilityZoneId")
    def attr_availability_zone_id(self) -> builtins.str:
        '''The Availability Zone ID of the Autonomous Database.

        :cloudformationAttribute: AvailabilityZoneId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAvailabilityZoneId"))

    @builtins.property
    @jsii.member(jsii_name="attrComputeModel")
    def attr_compute_model(self) -> builtins.str:
        '''The compute model of the Autonomous Database.

        :cloudformationAttribute: ComputeModel
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrComputeModel"))

    @builtins.property
    @jsii.member(jsii_name="attrConnectionStringDetails")
    def attr_connection_string_details(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The connection strings for the Autonomous Database.

        :cloudformationAttribute: ConnectionStringDetails
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrConnectionStringDetails"))

    @builtins.property
    @jsii.member(jsii_name="attrConnectionUrls")
    def attr_connection_urls(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The connection URLs for the Autonomous Database.

        :cloudformationAttribute: ConnectionUrls
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrConnectionUrls"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The date and time when the Autonomous Database was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrDatabaseManagementStatus")
    def attr_database_management_status(self) -> builtins.str:
        '''The status of Database Management.

        :cloudformationAttribute: DatabaseManagementStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDatabaseManagementStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrDatabaseType")
    def attr_database_type(self) -> builtins.str:
        '''The type of the Autonomous Database.

        :cloudformationAttribute: DatabaseType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDatabaseType"))

    @builtins.property
    @jsii.member(jsii_name="attrDataSafeStatus")
    def attr_data_safe_status(self) -> builtins.str:
        '''The status of the Data Safe registration.

        :cloudformationAttribute: DataSafeStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDataSafeStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrFailedDataRecoveryInSeconds")
    def attr_failed_data_recovery_in_seconds(self) -> jsii.Number:
        '''The amount of data loss, in seconds, during the last failover.

        :cloudformationAttribute: FailedDataRecoveryInSeconds
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrFailedDataRecoveryInSeconds"))

    @builtins.property
    @jsii.member(jsii_name="attrInMemoryAreaInGBs")
    def attr_in_memory_area_in_g_bs(self) -> jsii.Number:
        '''The size of the in-memory area, in GB.

        :cloudformationAttribute: InMemoryAreaInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrInMemoryAreaInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrIsRefreshableClone")
    def attr_is_refreshable_clone(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Indicates whether the Autonomous Database is a refreshable clone.

        A refreshable clone is created with Source CLONE_TO_REFRESHABLE.

        :cloudformationAttribute: IsRefreshableClone
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrIsRefreshableClone"))

    @builtins.property
    @jsii.member(jsii_name="attrIsRemoteDataGuardEnabled")
    def attr_is_remote_data_guard_enabled(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Indicates whether remote Autonomous Data Guard is enabled.

        :cloudformationAttribute: IsRemoteDataGuardEnabled
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrIsRemoteDataGuardEnabled"))

    @builtins.property
    @jsii.member(jsii_name="attrLocalDisasterRecoveryType")
    def attr_local_disaster_recovery_type(self) -> builtins.str:
        '''The local disaster recovery type.

        :cloudformationAttribute: LocalDisasterRecoveryType
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrLocalDisasterRecoveryType"))

    @builtins.property
    @jsii.member(jsii_name="attrMemoryPerOracleComputeUnitInGBs")
    def attr_memory_per_oracle_compute_unit_in_g_bs(self) -> jsii.Number:
        '''The amount of memory per Oracle Compute Unit, in GB.

        :cloudformationAttribute: MemoryPerOracleComputeUnitInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMemoryPerOracleComputeUnitInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrNetServicesArchitecture")
    def attr_net_services_architecture(self) -> builtins.str:
        '''The net services architecture.

        :cloudformationAttribute: NetServicesArchitecture
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrNetServicesArchitecture"))

    @builtins.property
    @jsii.member(jsii_name="attrOcid")
    def attr_ocid(self) -> builtins.str:
        '''The Oracle Cloud Identifier (OCID) of the Autonomous Database.

        :cloudformationAttribute: Ocid
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOcid"))

    @builtins.property
    @jsii.member(jsii_name="attrOciResourceAnchorName")
    def attr_oci_resource_anchor_name(self) -> builtins.str:
        '''The name of the OCI resource anchor.

        :cloudformationAttribute: OciResourceAnchorName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciResourceAnchorName"))

    @builtins.property
    @jsii.member(jsii_name="attrOciUrl")
    def attr_oci_url(self) -> builtins.str:
        '''The HTTPS link to the Autonomous Database in OCI.

        :cloudformationAttribute: OciUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbNetworkArn")
    def attr_odb_network_arn(self) -> builtins.str:
        '''The ARN of the ODB network.

        :cloudformationAttribute: OdbNetworkArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbNetworkArn"))

    @builtins.property
    @jsii.member(jsii_name="attrOperationsInsightsStatus")
    def attr_operations_insights_status(self) -> builtins.str:
        '''The status of Operations Insights.

        :cloudformationAttribute: OperationsInsightsStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOperationsInsightsStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrPeerDbIds")
    def attr_peer_db_ids(self) -> typing.List[builtins.str]:
        '''The IDs of the peer databases.

        :cloudformationAttribute: PeerDbIds
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrPeerDbIds"))

    @builtins.property
    @jsii.member(jsii_name="attrPercentProgress")
    def attr_percent_progress(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The progress of the current operation, as a percentage.

        :cloudformationAttribute: PercentProgress
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrPercentProgress"))

    @builtins.property
    @jsii.member(jsii_name="attrPrivateEndpoint")
    def attr_private_endpoint(self) -> builtins.str:
        '''The private endpoint of the Autonomous Database.

        :cloudformationAttribute: PrivateEndpoint
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPrivateEndpoint"))

    @builtins.property
    @jsii.member(jsii_name="attrRefreshableMode")
    def attr_refreshable_mode(self) -> builtins.str:
        '''The refresh mode of a refreshable clone, set through SourceConfiguration.CloneToRefreshable.

        :cloudformationAttribute: RefreshableMode
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrRefreshableMode"))

    @builtins.property
    @jsii.member(jsii_name="attrRefreshableStatus")
    def attr_refreshable_status(self) -> builtins.str:
        '''The refresh status of a refreshable clone.

        :cloudformationAttribute: RefreshableStatus
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrRefreshableStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrRemoteDisasterRecoveryConfiguration")
    def attr_remote_disaster_recovery_configuration(
        self,
    ) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The disaster recovery configuration.

        :cloudformationAttribute: RemoteDisasterRecoveryConfiguration
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrRemoteDisasterRecoveryConfiguration"))

    @builtins.property
    @jsii.member(jsii_name="attrRole")
    def attr_role(self) -> builtins.str:
        '''The Data Guard role of the Autonomous Database.

        :cloudformationAttribute: Role
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrRole"))

    @builtins.property
    @jsii.member(jsii_name="attrServiceConsoleUrl")
    def attr_service_console_url(self) -> builtins.str:
        '''The URL of the Service Console for the Autonomous Database.

        :cloudformationAttribute: ServiceConsoleUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrServiceConsoleUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrStandbyDb")
    def attr_standby_db(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Summary information about the standby database.

        :cloudformationAttribute: StandbyDb
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrStandbyDb"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The current status of the Autonomous Database.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrStatusReason")
    def attr_status_reason(self) -> builtins.str:
        '''Additional information about the current status.

        :cloudformationAttribute: StatusReason
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatusReason"))

    @builtins.property
    @jsii.member(jsii_name="attrTotalBackupStorageSizeInGBs")
    def attr_total_backup_storage_size_in_g_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The total backup storage used, in gigabytes.

        :cloudformationAttribute: TotalBackupStorageSizeInGBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrTotalBackupStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrUsedDataStorageSizeInGBs")
    def attr_used_data_storage_size_in_g_bs(self) -> jsii.Number:
        '''The amount of storage used, in gigabytes.

        :cloudformationAttribute: UsedDataStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrUsedDataStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrUsedDataStorageSizeInTBs")
    def attr_used_data_storage_size_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The amount of storage used, in terabytes.

        :cloudformationAttribute: UsedDataStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrUsedDataStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="autonomousDatabaseRef")
    def autonomous_database_ref(
        self,
    ) -> "_aws_odb_a2fc65b3.AutonomousDatabaseReference":
        '''A reference to a AutonomousDatabase resource.'''
        return typing.cast("_aws_odb_a2fc65b3.AutonomousDatabaseReference", jsii.get(self, "autonomousDatabaseRef"))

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
    @jsii.member(jsii_name="adminPasswordSource")
    def admin_password_source(self) -> typing.Optional[builtins.str]:
        '''The source of the ADMIN password.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "adminPasswordSource"))

    @admin_password_source.setter
    def admin_password_source(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__25fa0145e6c9666066b044c9fdbe37b11e28183c64c475ce3d0dec65886ff05c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "adminPasswordSource", value)

    @builtins.property
    @jsii.member(jsii_name="adminPasswordSourceConfiguration")
    def admin_password_source_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty"]]:
        '''The AWS Secrets Manager configuration for the ADMIN password.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty"]], jsii.get(self, "adminPasswordSourceConfiguration"))

    @admin_password_source_configuration.setter
    def admin_password_source_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__96730b326225fc81581b0fbd9f6ca902542ce06c12b5976377aad0cd8fb11931)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "adminPasswordSourceConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="allowlistedIps")
    def allowlisted_ips(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The client IP access control list (ACL).'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "allowlistedIps"))

    @allowlisted_ips.setter
    def allowlisted_ips(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f2645df4f4c94aace8cc506a90e7bb4b19a3bc27034221eb01b64827d367496d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "allowlistedIps", value)

    @builtins.property
    @jsii.member(jsii_name="autonomousMaintenanceScheduleType")
    def autonomous_maintenance_schedule_type(self) -> typing.Optional[builtins.str]:
        '''The maintenance schedule type.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "autonomousMaintenanceScheduleType"))

    @autonomous_maintenance_schedule_type.setter
    def autonomous_maintenance_schedule_type(
        self,
        value: typing.Optional[builtins.str],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__45b0def563972bb8254c6e33d9771b87c52835e7c7137a4e1c61a7f697c6d254)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "autonomousMaintenanceScheduleType", value)

    @builtins.property
    @jsii.member(jsii_name="backupRetentionPeriodInDays")
    def backup_retention_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The retention period for automatic backups, in days.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "backupRetentionPeriodInDays"))

    @backup_retention_period_in_days.setter
    def backup_retention_period_in_days(
        self,
        value: typing.Optional[jsii.Number],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a05e14a6792fea462a5cfae89ae6587af9de5fffb81f86dd0b55ca4fb467332e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "backupRetentionPeriodInDays", value)

    @builtins.property
    @jsii.member(jsii_name="byolComputeCountLimit")
    def byol_compute_count_limit(self) -> typing.Optional[jsii.Number]:
        '''The maximum compute count that can be used with a bring-your-own-license model.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "byolComputeCountLimit"))

    @byol_compute_count_limit.setter
    def byol_compute_count_limit(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9fed3b714d5f88b1df6e8d53818598e609f7e377fd836fdc7c658f9763baa0b3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "byolComputeCountLimit", value)

    @builtins.property
    @jsii.member(jsii_name="characterSet")
    def character_set(self) -> typing.Optional[builtins.str]:
        '''The character set for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "characterSet"))

    @character_set.setter
    def character_set(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__66764396b9f4b117a0555f0ef8ea6797f620df2a754d6897e5ae7dfdfe9b67d3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "characterSet", value)

    @builtins.property
    @jsii.member(jsii_name="computeCount")
    def compute_count(self) -> typing.Optional[jsii.Number]:
        '''The compute amount (ECPUs) available to the database.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "computeCount"))

    @compute_count.setter
    def compute_count(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__85732235363d01f7fb34c5129f331b8a42a2c89e549fe9a0e099bf39215e285f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "computeCount", value)

    @builtins.property
    @jsii.member(jsii_name="cpuCoreCount")
    def cpu_core_count(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores (OCPUs) available to the database.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "cpuCoreCount"))

    @cpu_core_count.setter
    def cpu_core_count(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__00be6497fc98cb7feb11721379106d57981c1ae1a1deb9f1f78fe7003255a439)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "cpuCoreCount", value)

    @builtins.property
    @jsii.member(jsii_name="customerContactsToSendToOci")
    def customer_contacts_to_send_to_oci(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CustomerContactProperty"]]]]:
        '''The contacts that receive maintenance notifications from Oracle.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CustomerContactProperty"]]]], jsii.get(self, "customerContactsToSendToOci"))

    @customer_contacts_to_send_to_oci.setter
    def customer_contacts_to_send_to_oci(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CustomerContactProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b2067860c9d2212746eaf411cfc66eeb1789bc5d9bac5d708d4c90f59f25be7e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "customerContactsToSendToOci", value)

    @builtins.property
    @jsii.member(jsii_name="databaseEdition")
    def database_edition(self) -> typing.Optional[builtins.str]:
        '''The Oracle Database edition that applies to the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "databaseEdition"))

    @database_edition.setter
    def database_edition(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1aea1efc775656b4e2a0d9e686e9ca61a8e0a87052db966036aed0d49561bc78)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "databaseEdition", value)

    @builtins.property
    @jsii.member(jsii_name="dataStorageSizeInGBs")
    def data_storage_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The quantity of data in the database, in gigabytes.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "dataStorageSizeInGBs"))

    @data_storage_size_in_g_bs.setter
    def data_storage_size_in_g_bs(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9d4bac442f9b78e00691fc6843b09510aaee9c28a53c767a88d7e1b13dee4d40)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dataStorageSizeInGBs", value)

    @builtins.property
    @jsii.member(jsii_name="dataStorageSizeInTBs")
    def data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The quantity of data in the database, in terabytes.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "dataStorageSizeInTBs"))

    @data_storage_size_in_t_bs.setter
    def data_storage_size_in_t_bs(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__95fe8310765eb2c86d37302925194fb6f25f082e617b82bd1dea750e44a52641)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dataStorageSizeInTBs", value)

    @builtins.property
    @jsii.member(jsii_name="dbName")
    def db_name(self) -> typing.Optional[builtins.str]:
        '''The database name.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "dbName"))

    @db_name.setter
    def db_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f2879a294913fac44c6d454fed736ba25ae28863b8005f5adb45a2fcffa8fbc5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbName", value)

    @builtins.property
    @jsii.member(jsii_name="dbToolsDetails")
    def db_tools_details(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseToolProperty"]]]]:
        '''The database tools configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseToolProperty"]]]], jsii.get(self, "dbToolsDetails"))

    @db_tools_details.setter
    def db_tools_details(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseToolProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ba4f5762691548bf0fb26d4f6d71d3606b1efe2b1b83565a54e980c3da57b1ee)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbToolsDetails", value)

    @builtins.property
    @jsii.member(jsii_name="dbVersion")
    def db_version(self) -> typing.Optional[builtins.str]:
        '''A valid Oracle Database version for Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "dbVersion"))

    @db_version.setter
    def db_version(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__17e510fc1fbf06f76077a99e4db19ae1e65af79fe552cf8019e91df5742c5521)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbVersion", value)

    @builtins.property
    @jsii.member(jsii_name="dbWorkload")
    def db_workload(self) -> typing.Optional[builtins.str]:
        '''The Autonomous Database workload type.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "dbWorkload"))

    @db_workload.setter
    def db_workload(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fde57eaa27ad861b5542dc425e1c4e54c94e39842b12043130f3a318f1d8c385)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbWorkload", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7d32820d974d75bc902a67c6eb6b1578b6ca1f5fa13653e3ac533fcfde6e9550)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="encryptionKeyConfiguration")
    def encryption_key_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.EncryptionKeyConfigurationProperty"]]:
        '''The customer-managed encryption key configuration for the Autonomous Database.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.EncryptionKeyConfigurationProperty"]], jsii.get(self, "encryptionKeyConfiguration"))

    @encryption_key_configuration.setter
    def encryption_key_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.EncryptionKeyConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4e93630a7866052ba898d3a330a2b9705808877d2e69585929c4ad60a3699665)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "encryptionKeyConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="encryptionKeyProvider")
    def encryption_key_provider(self) -> typing.Optional[builtins.str]:
        '''The provider of the encryption key for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "encryptionKeyProvider"))

    @encryption_key_provider.setter
    def encryption_key_provider(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4525043c64fe0df38454c06c9408c87baa61567972d8544246ffac5d823c3861)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "encryptionKeyProvider", value)

    @builtins.property
    @jsii.member(jsii_name="isAutoScalingEnabled")
    def is_auto_scaling_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether compute auto scaling is enabled.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isAutoScalingEnabled"))

    @is_auto_scaling_enabled.setter
    def is_auto_scaling_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c2c5fe0b6cd0a773165d4e567884ea1846119a14c0207f6f4bd93da84d28a09e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isAutoScalingEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="isAutoScalingForStorageEnabled")
    def is_auto_scaling_for_storage_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether storage auto scaling is enabled.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isAutoScalingForStorageEnabled"))

    @is_auto_scaling_for_storage_enabled.setter
    def is_auto_scaling_for_storage_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c577d5f1368d5c81d805c0258cbe68c06fddeb6c5cb2d360473d474d9426f86e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isAutoScalingForStorageEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="isBackupRetentionLocked")
    def is_backup_retention_locked(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether the backup retention period is locked.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isBackupRetentionLocked"))

    @is_backup_retention_locked.setter
    def is_backup_retention_locked(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__206dda12538f26370ea74d4d933a7e141f52ee1338e254c23782263f2e36fcc6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isBackupRetentionLocked", value)

    @builtins.property
    @jsii.member(jsii_name="isLocalDataGuardEnabled")
    def is_local_data_guard_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether local Autonomous Data Guard is enabled.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isLocalDataGuardEnabled"))

    @is_local_data_guard_enabled.setter
    def is_local_data_guard_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__798bfb9d04c1d37a793dd7aebcc4b83ea5b69ca90ab9129920121856e24e301f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isLocalDataGuardEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="isMtlsConnectionRequired")
    def is_mtls_connection_required(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether the Autonomous Database requires mTLS connections.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isMtlsConnectionRequired"))

    @is_mtls_connection_required.setter
    def is_mtls_connection_required(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8bb5097206e833bcd8742cf5479fbdd95d01a82a29e4f5b53895297a8c7b0612)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isMtlsConnectionRequired", value)

    @builtins.property
    @jsii.member(jsii_name="licenseModel")
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model that applies to the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "licenseModel"))

    @license_model.setter
    def license_model(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5120afe7ab461e648154cb72d8bb6f3ef5ca21dcdb691d4b1629e744d040407a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "licenseModel", value)

    @builtins.property
    @jsii.member(jsii_name="localAdgAutoFailoverMaxDataLossLimit")
    def local_adg_auto_failover_max_data_loss_limit(
        self,
    ) -> typing.Optional[jsii.Number]:
        '''The maximum data loss limit, in seconds, for local Autonomous Data Guard automatic failover.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "localAdgAutoFailoverMaxDataLossLimit"))

    @local_adg_auto_failover_max_data_loss_limit.setter
    def local_adg_auto_failover_max_data_loss_limit(
        self,
        value: typing.Optional[jsii.Number],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7c600a46f838a4347d166195d2178e6c471661819bb7d2003f03e8faab811473)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "localAdgAutoFailoverMaxDataLossLimit", value)

    @builtins.property
    @jsii.member(jsii_name="longTermBackupSchedule")
    def long_term_backup_schedule(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.LongTermBackupScheduleProperty"]]:
        '''The long-term backup schedule configuration.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.LongTermBackupScheduleProperty"]], jsii.get(self, "longTermBackupSchedule"))

    @long_term_backup_schedule.setter
    def long_term_backup_schedule(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.LongTermBackupScheduleProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fb57ede24efe1d0c10d7436244de7e7a5dcdfb003d0399e7852f563a34701ed5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "longTermBackupSchedule", value)

    @builtins.property
    @jsii.member(jsii_name="ncharacterSet")
    def ncharacter_set(self) -> typing.Optional[builtins.str]:
        '''The national character set for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "ncharacterSet"))

    @ncharacter_set.setter
    def ncharacter_set(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d6304c37562ee9aad1fc6700e35ee0eaa53e10a3ca3ef2821a4291072c928c44)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "ncharacterSet", value)

    @builtins.property
    @jsii.member(jsii_name="odbNetworkId")
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The ID or ARN of the ODB network for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "odbNetworkId"))

    @odb_network_id.setter
    def odb_network_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2e790c11788ee79baa3f1d7eb6c0391786368953303e2c489d192cadee8ce18e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "odbNetworkId", value)

    @builtins.property
    @jsii.member(jsii_name="openMode")
    def open_mode(self) -> typing.Optional[builtins.str]:
        '''The open mode of the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "openMode"))

    @open_mode.setter
    def open_mode(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__554037423303c26d40f63db8aa3ff5bc36ff430b1c81476c1db4ae5c0ea2aaab)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "openMode", value)

    @builtins.property
    @jsii.member(jsii_name="permissionLevel")
    def permission_level(self) -> typing.Optional[builtins.str]:
        '''The permission level of the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "permissionLevel"))

    @permission_level.setter
    def permission_level(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1e3170035eea5d1b6fd605f48e3c20f0e9c169ed68a07c8375f2e71db2b4d5fe)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "permissionLevel", value)

    @builtins.property
    @jsii.member(jsii_name="privateEndpointIp")
    def private_endpoint_ip(self) -> typing.Optional[builtins.str]:
        '''The private endpoint IP address for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "privateEndpointIp"))

    @private_endpoint_ip.setter
    def private_endpoint_ip(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__843be9d8306f74653d2d9187d408e318de7ed54f94d4499c6fdc50b37caec37e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "privateEndpointIp", value)

    @builtins.property
    @jsii.member(jsii_name="privateEndpointLabel")
    def private_endpoint_label(self) -> typing.Optional[builtins.str]:
        '''The private endpoint label for the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "privateEndpointLabel"))

    @private_endpoint_label.setter
    def private_endpoint_label(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c58e0ed3e40f38ad1737b8bded99fea849db0382908a5e66f526be07e380ee3b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "privateEndpointLabel", value)

    @builtins.property
    @jsii.member(jsii_name="resourcePoolLeaderId")
    def resource_pool_leader_id(self) -> typing.Optional[builtins.str]:
        '''The ID or ARN of the elastic resource pool leader.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "resourcePoolLeaderId"))

    @resource_pool_leader_id.setter
    def resource_pool_leader_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cccdf1f0f62e2f338b3a5e80c30cbe9993bcbe69fd1398178d07fc6f5ed53abe)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "resourcePoolLeaderId", value)

    @builtins.property
    @jsii.member(jsii_name="resourcePoolSummary")
    def resource_pool_summary(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ResourcePoolSummaryProperty"]]:
        '''Summary information about the elastic resource pool.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ResourcePoolSummaryProperty"]], jsii.get(self, "resourcePoolSummary"))

    @resource_pool_summary.setter
    def resource_pool_summary(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ResourcePoolSummaryProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c8447a08f83b0840b9ae7cfd2cf9f3d38f10be5279f6299c75ae5925f363102c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "resourcePoolSummary", value)

    @builtins.property
    @jsii.member(jsii_name="scheduledOperations")
    def scheduled_operations(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ScheduledOperationDetailsProperty"]]]]:
        '''The scheduled start and stop times for the Autonomous Database.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ScheduledOperationDetailsProperty"]]]], jsii.get(self, "scheduledOperations"))

    @scheduled_operations.setter
    def scheduled_operations(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ScheduledOperationDetailsProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0135d36a74bf80ced751b9c4e7c4911ff52eb0f0b2f412432ba6de53a9058c42)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "scheduledOperations", value)

    @builtins.property
    @jsii.member(jsii_name="source")
    def source(self) -> typing.Optional[builtins.str]:
        '''The source from which to create the Autonomous Database.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "source"))

    @source.setter
    def source(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b854f3b60cb40a3060d25b5385efb67a8158401a5f0e02434f6d594b241a4e97)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "source", value)

    @builtins.property
    @jsii.member(jsii_name="sourceConfiguration")
    def source_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.SourceConfigurationProperty"]]:
        '''The source configuration used to create the Autonomous Database from an existing database, a backup, or a cross-Region peer.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.SourceConfigurationProperty"]], jsii.get(self, "sourceConfiguration"))

    @source_configuration.setter
    def source_configuration(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.SourceConfigurationProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0a543bf30486887e8629fb2f37a61a4feeb14e8c9c27d8d86f23c585fb85d068)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "sourceConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="standbyAllowlistedIps")
    def standby_allowlisted_ips(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The client IP access control list for the standby database.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "standbyAllowlistedIps"))

    @standby_allowlisted_ips.setter
    def standby_allowlisted_ips(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a69b107ddcd5c7009fbdf123e2993c0013c366d01b53c6f13fd4c40647e18ff6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "standbyAllowlistedIps", value)

    @builtins.property
    @jsii.member(jsii_name="standbyAllowlistedIpsSource")
    def standby_allowlisted_ips_source(self) -> typing.Optional[builtins.str]:
        '''The source of the standby access control list.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "standbyAllowlistedIpsSource"))

    @standby_allowlisted_ips_source.setter
    def standby_allowlisted_ips_source(
        self,
        value: typing.Optional[builtins.str],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b86d07212dd85c77b8f0230b1381d14939051b122b3b7606edad5b98e3c890ee)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "standbyAllowlistedIpsSource", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The list of resource tags applied to the Autonomous Database.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__67c51cffb5590644b1e00fec2c19bff2866462f1afe972c80da061032c770e3c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "secret_arn": "secretArn",
            "external_id_type": "externalIdType",
            "iam_role_arn": "iamRoleArn",
        },
    )
    class AdminPasswordSourceConfigurationProperty:
        def __init__(
            self,
            *,
            secret_arn: builtins.str,
            external_id_type: typing.Optional[builtins.str] = None,
            iam_role_arn: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The AWS Secrets Manager configuration for the ADMIN password.

            :param secret_arn: The ARN of the AWS Secrets Manager secret that contains the ADMIN password.
            :param external_id_type: The type of external ID used for the role assumption.
            :param iam_role_arn: The ARN of the IAM role that grants access to the secret.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                admin_password_source_configuration_property = odb.CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty(
                    secret_arn="secretArn",
                
                    # the properties below are optional
                    external_id_type="externalIdType",
                    iam_role_arn="iamRoleArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__68be300f258d53bb774aeb1c62377cecf37500178ca8543e7b731ef359776dd2)
                check_type(argname="argument secret_arn", value=secret_arn, expected_type=type_hints["secret_arn"])
                check_type(argname="argument external_id_type", value=external_id_type, expected_type=type_hints["external_id_type"])
                check_type(argname="argument iam_role_arn", value=iam_role_arn, expected_type=type_hints["iam_role_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "secret_arn": secret_arn,
            }
            if external_id_type is not None:
                self._values["external_id_type"] = external_id_type
            if iam_role_arn is not None:
                self._values["iam_role_arn"] = iam_role_arn

        @builtins.property
        def secret_arn(self) -> builtins.str:
            '''The ARN of the AWS Secrets Manager secret that contains the ADMIN password.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.html#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-secretarn
            '''
            result = self._values.get("secret_arn")
            assert result is not None, "Required property 'secret_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def external_id_type(self) -> typing.Optional[builtins.str]:
            '''The type of external ID used for the role assumption.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.html#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-externalidtype
            '''
            result = self._values.get("external_id_type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def iam_role_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the IAM role that grants access to the secret.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.html#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-iamrolearn
            '''
            result = self._values.get("iam_role_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AdminPasswordSourceConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.AutonomousDatabaseApexProperty",
        jsii_struct_bases=[],
        name_mapping={"apex_version": "apexVersion", "ords_version": "ordsVersion"},
    )
    class AutonomousDatabaseApexProperty:
        def __init__(
            self,
            *,
            apex_version: typing.Optional[builtins.str] = None,
            ords_version: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Oracle APEX Application Development details.

            :param apex_version: The Oracle APEX version.
            :param ords_version: The Oracle REST Data Services (ORDS) version.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseapex.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                autonomous_database_apex_property = odb.CfnAutonomousDatabase.AutonomousDatabaseApexProperty(
                    apex_version="apexVersion",
                    ords_version="ordsVersion"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8f6d946e0678c915c9eeb448bb6f46f7edf895f754f2c4dc706c26f396628fb2)
                check_type(argname="argument apex_version", value=apex_version, expected_type=type_hints["apex_version"])
                check_type(argname="argument ords_version", value=ords_version, expected_type=type_hints["ords_version"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if apex_version is not None:
                self._values["apex_version"] = apex_version
            if ords_version is not None:
                self._values["ords_version"] = ords_version

        @builtins.property
        def apex_version(self) -> typing.Optional[builtins.str]:
            '''The Oracle APEX version.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseapex.html#cfn-odb-autonomousdatabase-autonomousdatabaseapex-apexversion
            '''
            result = self._values.get("apex_version")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ords_version(self) -> typing.Optional[builtins.str]:
            '''The Oracle REST Data Services (ORDS) version.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseapex.html#cfn-odb-autonomousdatabase-autonomousdatabaseapex-ordsversion
            '''
            result = self._values.get("ords_version")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AutonomousDatabaseApexProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.AutonomousDatabaseConnectionStringsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "dedicated": "dedicated",
            "high": "high",
            "low": "low",
            "medium": "medium",
        },
    )
    class AutonomousDatabaseConnectionStringsProperty:
        def __init__(
            self,
            *,
            dedicated: typing.Optional[builtins.str] = None,
            high: typing.Optional[builtins.str] = None,
            low: typing.Optional[builtins.str] = None,
            medium: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The connection strings for the Autonomous Database.

            :param dedicated: The dedicated connection string.
            :param high: The high connection string.
            :param low: The low connection string.
            :param medium: The medium connection string.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                autonomous_database_connection_strings_property = odb.CfnAutonomousDatabase.AutonomousDatabaseConnectionStringsProperty(
                    dedicated="dedicated",
                    high="high",
                    low="low",
                    medium="medium"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__01577fb6e8db6343b94ab0c0baa66bd6f6bd29a3dbcb7b74ec49090fdab9c7ff)
                check_type(argname="argument dedicated", value=dedicated, expected_type=type_hints["dedicated"])
                check_type(argname="argument high", value=high, expected_type=type_hints["high"])
                check_type(argname="argument low", value=low, expected_type=type_hints["low"])
                check_type(argname="argument medium", value=medium, expected_type=type_hints["medium"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if dedicated is not None:
                self._values["dedicated"] = dedicated
            if high is not None:
                self._values["high"] = high
            if low is not None:
                self._values["low"] = low
            if medium is not None:
                self._values["medium"] = medium

        @builtins.property
        def dedicated(self) -> typing.Optional[builtins.str]:
            '''The dedicated connection string.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-dedicated
            '''
            result = self._values.get("dedicated")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def high(self) -> typing.Optional[builtins.str]:
            '''The high connection string.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-high
            '''
            result = self._values.get("high")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def low(self) -> typing.Optional[builtins.str]:
            '''The low connection string.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-low
            '''
            result = self._values.get("low")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def medium(self) -> typing.Optional[builtins.str]:
            '''The medium connection string.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-medium
            '''
            result = self._values.get("medium")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AutonomousDatabaseConnectionStringsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.AutonomousDatabaseConnectionUrlsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "apex_url": "apexUrl",
            "graph_studio_url": "graphStudioUrl",
            "machine_learning_notebook_url": "machineLearningNotebookUrl",
            "mongo_db_url": "mongoDbUrl",
            "ords_url": "ordsUrl",
            "sql_dev_web_url": "sqlDevWebUrl",
        },
    )
    class AutonomousDatabaseConnectionUrlsProperty:
        def __init__(
            self,
            *,
            apex_url: typing.Optional[builtins.str] = None,
            graph_studio_url: typing.Optional[builtins.str] = None,
            machine_learning_notebook_url: typing.Optional[builtins.str] = None,
            mongo_db_url: typing.Optional[builtins.str] = None,
            ords_url: typing.Optional[builtins.str] = None,
            sql_dev_web_url: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The connection URLs for the Autonomous Database.

            :param apex_url: The Oracle Application Express (APEX) URL.
            :param graph_studio_url: The Graph Studio URL.
            :param machine_learning_notebook_url: The Machine Learning Notebook URL.
            :param mongo_db_url: The MongoDB API URL.
            :param ords_url: The Oracle REST Data Services (ORDS) URL.
            :param sql_dev_web_url: The SQL Developer Web URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                autonomous_database_connection_urls_property = odb.CfnAutonomousDatabase.AutonomousDatabaseConnectionUrlsProperty(
                    apex_url="apexUrl",
                    graph_studio_url="graphStudioUrl",
                    machine_learning_notebook_url="machineLearningNotebookUrl",
                    mongo_db_url="mongoDbUrl",
                    ords_url="ordsUrl",
                    sql_dev_web_url="sqlDevWebUrl"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a0814937d59c18c9de22efe71c17323e190eea6af8ee8bb37c7755f5ac79a183)
                check_type(argname="argument apex_url", value=apex_url, expected_type=type_hints["apex_url"])
                check_type(argname="argument graph_studio_url", value=graph_studio_url, expected_type=type_hints["graph_studio_url"])
                check_type(argname="argument machine_learning_notebook_url", value=machine_learning_notebook_url, expected_type=type_hints["machine_learning_notebook_url"])
                check_type(argname="argument mongo_db_url", value=mongo_db_url, expected_type=type_hints["mongo_db_url"])
                check_type(argname="argument ords_url", value=ords_url, expected_type=type_hints["ords_url"])
                check_type(argname="argument sql_dev_web_url", value=sql_dev_web_url, expected_type=type_hints["sql_dev_web_url"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if apex_url is not None:
                self._values["apex_url"] = apex_url
            if graph_studio_url is not None:
                self._values["graph_studio_url"] = graph_studio_url
            if machine_learning_notebook_url is not None:
                self._values["machine_learning_notebook_url"] = machine_learning_notebook_url
            if mongo_db_url is not None:
                self._values["mongo_db_url"] = mongo_db_url
            if ords_url is not None:
                self._values["ords_url"] = ords_url
            if sql_dev_web_url is not None:
                self._values["sql_dev_web_url"] = sql_dev_web_url

        @builtins.property
        def apex_url(self) -> typing.Optional[builtins.str]:
            '''The Oracle Application Express (APEX) URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-apexurl
            '''
            result = self._values.get("apex_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def graph_studio_url(self) -> typing.Optional[builtins.str]:
            '''The Graph Studio URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-graphstudiourl
            '''
            result = self._values.get("graph_studio_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def machine_learning_notebook_url(self) -> typing.Optional[builtins.str]:
            '''The Machine Learning Notebook URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-machinelearningnotebookurl
            '''
            result = self._values.get("machine_learning_notebook_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def mongo_db_url(self) -> typing.Optional[builtins.str]:
            '''The MongoDB API URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-mongodburl
            '''
            result = self._values.get("mongo_db_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ords_url(self) -> typing.Optional[builtins.str]:
            '''The Oracle REST Data Services (ORDS) URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-ordsurl
            '''
            result = self._values.get("ords_url")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sql_dev_web_url(self) -> typing.Optional[builtins.str]:
            '''The SQL Developer Web URL.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionurls.html#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionurls-sqldevweburl
            '''
            result = self._values.get("sql_dev_web_url")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AutonomousDatabaseConnectionUrlsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "external_id_type": "externalIdType",
            "iam_role_arn": "iamRoleArn",
            "kms_key_id": "kmsKeyId",
        },
    )
    class AwsEncryptionKeyConfigurationProperty:
        def __init__(
            self,
            *,
            external_id_type: typing.Optional[builtins.str] = None,
            iam_role_arn: typing.Optional[builtins.str] = None,
            kms_key_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The AWS KMS encryption key configuration for the Autonomous Database.

            :param external_id_type: The type of external ID used for the role assumption.
            :param iam_role_arn: The ARN of the IAM role that grants access to the AWS KMS key.
            :param kms_key_id: The ID or ARN of the AWS KMS key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                aws_encryption_key_configuration_property = odb.CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty(
                    external_id_type="externalIdType",
                    iam_role_arn="iamRoleArn",
                    kms_key_id="kmsKeyId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f01316b31d2651819e5df6b7c86d6f87eb92cf104800d9c1f95564c51c29e985)
                check_type(argname="argument external_id_type", value=external_id_type, expected_type=type_hints["external_id_type"])
                check_type(argname="argument iam_role_arn", value=iam_role_arn, expected_type=type_hints["iam_role_arn"])
                check_type(argname="argument kms_key_id", value=kms_key_id, expected_type=type_hints["kms_key_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if external_id_type is not None:
                self._values["external_id_type"] = external_id_type
            if iam_role_arn is not None:
                self._values["iam_role_arn"] = iam_role_arn
            if kms_key_id is not None:
                self._values["kms_key_id"] = kms_key_id

        @builtins.property
        def external_id_type(self) -> typing.Optional[builtins.str]:
            '''The type of external ID used for the role assumption.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.html#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-externalidtype
            '''
            result = self._values.get("external_id_type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def iam_role_arn(self) -> typing.Optional[builtins.str]:
            '''The ARN of the IAM role that grants access to the AWS KMS key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.html#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-iamrolearn
            '''
            result = self._values.get("iam_role_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def kms_key_id(self) -> typing.Optional[builtins.str]:
            '''The ID or ARN of the AWS KMS key.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.html#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-kmskeyid
            '''
            result = self._values.get("kms_key_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AwsEncryptionKeyConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "source_autonomous_database_id": "sourceAutonomousDatabaseId",
            "auto_refresh_frequency_in_seconds": "autoRefreshFrequencyInSeconds",
            "auto_refresh_point_lag_in_seconds": "autoRefreshPointLagInSeconds",
            "clone_type": "cloneType",
            "open_mode": "openMode",
            "refreshable_mode": "refreshableMode",
            "time_of_auto_refresh_start": "timeOfAutoRefreshStart",
        },
    )
    class CloneToRefreshableConfigurationProperty:
        def __init__(
            self,
            *,
            source_autonomous_database_id: builtins.str,
            auto_refresh_frequency_in_seconds: typing.Optional[jsii.Number] = None,
            auto_refresh_point_lag_in_seconds: typing.Optional[jsii.Number] = None,
            clone_type: typing.Optional[builtins.str] = None,
            open_mode: typing.Optional[builtins.str] = None,
            refreshable_mode: typing.Optional[builtins.str] = None,
            time_of_auto_refresh_start: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Configuration for creating a refreshable clone.

            :param source_autonomous_database_id: The ID or ARN of the source Autonomous Database.
            :param auto_refresh_frequency_in_seconds: The frequency of automatic refresh, in seconds.
            :param auto_refresh_point_lag_in_seconds: The maximum lag for automatic refresh, in seconds.
            :param clone_type: The type of clone to create.
            :param open_mode: The open mode of the clone.
            :param refreshable_mode: The refresh mode of the clone.
            :param time_of_auto_refresh_start: The time at which automatic refresh starts.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                clone_to_refreshable_configuration_property = odb.CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty(
                    source_autonomous_database_id="sourceAutonomousDatabaseId",
                
                    # the properties below are optional
                    auto_refresh_frequency_in_seconds=123,
                    auto_refresh_point_lag_in_seconds=123,
                    clone_type="cloneType",
                    open_mode="openMode",
                    refreshable_mode="refreshableMode",
                    time_of_auto_refresh_start="timeOfAutoRefreshStart"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__a42eecb2a5a4a96c3ac7ce938f91565fd418e620cbc7cd796158c03774958cde)
                check_type(argname="argument source_autonomous_database_id", value=source_autonomous_database_id, expected_type=type_hints["source_autonomous_database_id"])
                check_type(argname="argument auto_refresh_frequency_in_seconds", value=auto_refresh_frequency_in_seconds, expected_type=type_hints["auto_refresh_frequency_in_seconds"])
                check_type(argname="argument auto_refresh_point_lag_in_seconds", value=auto_refresh_point_lag_in_seconds, expected_type=type_hints["auto_refresh_point_lag_in_seconds"])
                check_type(argname="argument clone_type", value=clone_type, expected_type=type_hints["clone_type"])
                check_type(argname="argument open_mode", value=open_mode, expected_type=type_hints["open_mode"])
                check_type(argname="argument refreshable_mode", value=refreshable_mode, expected_type=type_hints["refreshable_mode"])
                check_type(argname="argument time_of_auto_refresh_start", value=time_of_auto_refresh_start, expected_type=type_hints["time_of_auto_refresh_start"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "source_autonomous_database_id": source_autonomous_database_id,
            }
            if auto_refresh_frequency_in_seconds is not None:
                self._values["auto_refresh_frequency_in_seconds"] = auto_refresh_frequency_in_seconds
            if auto_refresh_point_lag_in_seconds is not None:
                self._values["auto_refresh_point_lag_in_seconds"] = auto_refresh_point_lag_in_seconds
            if clone_type is not None:
                self._values["clone_type"] = clone_type
            if open_mode is not None:
                self._values["open_mode"] = open_mode
            if refreshable_mode is not None:
                self._values["refreshable_mode"] = refreshable_mode
            if time_of_auto_refresh_start is not None:
                self._values["time_of_auto_refresh_start"] = time_of_auto_refresh_start

        @builtins.property
        def source_autonomous_database_id(self) -> builtins.str:
            '''The ID or ARN of the source Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-sourceautonomousdatabaseid
            '''
            result = self._values.get("source_autonomous_database_id")
            assert result is not None, "Required property 'source_autonomous_database_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def auto_refresh_frequency_in_seconds(self) -> typing.Optional[jsii.Number]:
            '''The frequency of automatic refresh, in seconds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshfrequencyinseconds
            '''
            result = self._values.get("auto_refresh_frequency_in_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def auto_refresh_point_lag_in_seconds(self) -> typing.Optional[jsii.Number]:
            '''The maximum lag for automatic refresh, in seconds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-autorefreshpointlaginseconds
            '''
            result = self._values.get("auto_refresh_point_lag_in_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def clone_type(self) -> typing.Optional[builtins.str]:
            '''The type of clone to create.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-clonetype
            '''
            result = self._values.get("clone_type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def open_mode(self) -> typing.Optional[builtins.str]:
            '''The open mode of the clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-openmode
            '''
            result = self._values.get("open_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def refreshable_mode(self) -> typing.Optional[builtins.str]:
            '''The refresh mode of the clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-refreshablemode
            '''
            result = self._values.get("refreshable_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def time_of_auto_refresh_start(self) -> typing.Optional[builtins.str]:
            '''The time at which automatic refresh starts.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.html#cfn-odb-autonomousdatabase-clonetorefreshableconfiguration-timeofautorefreshstart
            '''
            result = self._values.get("time_of_auto_refresh_start")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CloneToRefreshableConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"source_autonomous_database_arn": "sourceAutonomousDatabaseArn"},
    )
    class CrossRegionDataGuardConfigurationProperty:
        def __init__(self, *, source_autonomous_database_arn: builtins.str) -> None:
            '''Configuration for creating a cross-Region Autonomous Data Guard standby.

            :param source_autonomous_database_arn: The ARN of the source Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                cross_region_data_guard_configuration_property = odb.CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty(
                    source_autonomous_database_arn="sourceAutonomousDatabaseArn"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__732aa04c897d84e783a53ff01bcff073169dfbdc479731e92baa3ec428b00d28)
                check_type(argname="argument source_autonomous_database_arn", value=source_autonomous_database_arn, expected_type=type_hints["source_autonomous_database_arn"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "source_autonomous_database_arn": source_autonomous_database_arn,
            }

        @builtins.property
        def source_autonomous_database_arn(self) -> builtins.str:
            '''The ARN of the source Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration.html#cfn-odb-autonomousdatabase-crossregiondataguardconfiguration-sourceautonomousdatabasearn
            '''
            result = self._values.get("source_autonomous_database_arn")
            assert result is not None, "Required property 'source_autonomous_database_arn' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CrossRegionDataGuardConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "remote_disaster_recovery_type": "remoteDisasterRecoveryType",
            "source_autonomous_database_arn": "sourceAutonomousDatabaseArn",
            "is_replicate_automatic_backups": "isReplicateAutomaticBackups",
        },
    )
    class CrossRegionDisasterRecoveryConfigurationProperty:
        def __init__(
            self,
            *,
            remote_disaster_recovery_type: builtins.str,
            source_autonomous_database_arn: builtins.str,
            is_replicate_automatic_backups: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        ) -> None:
            '''Configuration for creating a cross-Region disaster recovery peer.

            :param remote_disaster_recovery_type: The type of disaster recovery.
            :param source_autonomous_database_arn: The ARN of the source Autonomous Database.
            :param is_replicate_automatic_backups: Indicates whether automatic backups are replicated to the peer.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                cross_region_disaster_recovery_configuration_property = odb.CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty(
                    remote_disaster_recovery_type="remoteDisasterRecoveryType",
                    source_autonomous_database_arn="sourceAutonomousDatabaseArn",
                
                    # the properties below are optional
                    is_replicate_automatic_backups=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__efda20261e9bbbfe9a16bf6b060d1101ed2fdaa4e882cfd0058ec4271880d8cd)
                check_type(argname="argument remote_disaster_recovery_type", value=remote_disaster_recovery_type, expected_type=type_hints["remote_disaster_recovery_type"])
                check_type(argname="argument source_autonomous_database_arn", value=source_autonomous_database_arn, expected_type=type_hints["source_autonomous_database_arn"])
                check_type(argname="argument is_replicate_automatic_backups", value=is_replicate_automatic_backups, expected_type=type_hints["is_replicate_automatic_backups"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "remote_disaster_recovery_type": remote_disaster_recovery_type,
                "source_autonomous_database_arn": source_autonomous_database_arn,
            }
            if is_replicate_automatic_backups is not None:
                self._values["is_replicate_automatic_backups"] = is_replicate_automatic_backups

        @builtins.property
        def remote_disaster_recovery_type(self) -> builtins.str:
            '''The type of disaster recovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-remotedisasterrecoverytype
            '''
            result = self._values.get("remote_disaster_recovery_type")
            assert result is not None, "Required property 'remote_disaster_recovery_type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def source_autonomous_database_arn(self) -> builtins.str:
            '''The ARN of the source Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-sourceautonomousdatabasearn
            '''
            result = self._values.get("source_autonomous_database_arn")
            assert result is not None, "Required property 'source_autonomous_database_arn' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def is_replicate_automatic_backups(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether automatic backups are replicated to the peer.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-isreplicateautomaticbackups
            '''
            result = self._values.get("is_replicate_automatic_backups")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CrossRegionDisasterRecoveryConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.CustomerContactProperty",
        jsii_struct_bases=[],
        name_mapping={"email": "email"},
    )
    class CustomerContactProperty:
        def __init__(self, *, email: typing.Optional[builtins.str] = None) -> None:
            '''A contact to receive notification from Oracle about maintenance updates.

            :param email: The email address of the contact.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-customercontact.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                customer_contact_property = odb.CfnAutonomousDatabase.CustomerContactProperty(
                    email="email"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__744d88d9ab3e8093ae6ce85cec2471dc879e030799d7fe426fcf713b0ee429cf)
                check_type(argname="argument email", value=email, expected_type=type_hints["email"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if email is not None:
                self._values["email"] = email

        @builtins.property
        def email(self) -> typing.Optional[builtins.str]:
            '''The email address of the contact.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-customercontact.html#cfn-odb-autonomousdatabase-customercontact-email
            '''
            result = self._values.get("email")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomerContactProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.DatabaseCloneConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "clone_type": "cloneType",
            "source_autonomous_database_id": "sourceAutonomousDatabaseId",
        },
    )
    class DatabaseCloneConfigurationProperty:
        def __init__(
            self,
            *,
            clone_type: builtins.str,
            source_autonomous_database_id: builtins.str,
        ) -> None:
            '''Configuration for cloning an existing Autonomous Database.

            :param clone_type: The type of clone to create.
            :param source_autonomous_database_id: The ID or ARN of the source Autonomous Database to clone from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasecloneconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                database_clone_configuration_property = odb.CfnAutonomousDatabase.DatabaseCloneConfigurationProperty(
                    clone_type="cloneType",
                    source_autonomous_database_id="sourceAutonomousDatabaseId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__062a6cb1443bd1eaf8faeaa3dc93f668f4a91ad42451899601fd80b42f8e1a9b)
                check_type(argname="argument clone_type", value=clone_type, expected_type=type_hints["clone_type"])
                check_type(argname="argument source_autonomous_database_id", value=source_autonomous_database_id, expected_type=type_hints["source_autonomous_database_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "clone_type": clone_type,
                "source_autonomous_database_id": source_autonomous_database_id,
            }

        @builtins.property
        def clone_type(self) -> builtins.str:
            '''The type of clone to create.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasecloneconfiguration.html#cfn-odb-autonomousdatabase-databasecloneconfiguration-clonetype
            '''
            result = self._values.get("clone_type")
            assert result is not None, "Required property 'clone_type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def source_autonomous_database_id(self) -> builtins.str:
            '''The ID or ARN of the source Autonomous Database to clone from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasecloneconfiguration.html#cfn-odb-autonomousdatabase-databasecloneconfiguration-sourceautonomousdatabaseid
            '''
            result = self._values.get("source_autonomous_database_id")
            assert result is not None, "Required property 'source_autonomous_database_id' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseCloneConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.DatabaseStandbySummaryProperty",
        jsii_struct_bases=[],
        name_mapping={
            "lag_time_in_seconds": "lagTimeInSeconds",
            "status": "status",
            "status_reason": "statusReason",
        },
    )
    class DatabaseStandbySummaryProperty:
        def __init__(
            self,
            *,
            lag_time_in_seconds: typing.Optional[jsii.Number] = None,
            status: typing.Optional[builtins.str] = None,
            status_reason: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Summary information about the standby database.

            :param lag_time_in_seconds: The lag time, in seconds.
            :param status: The current status of the standby database.
            :param status_reason: Additional information about the status.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasestandbysummary.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                database_standby_summary_property = odb.CfnAutonomousDatabase.DatabaseStandbySummaryProperty(
                    lag_time_in_seconds=123,
                    status="status",
                    status_reason="statusReason"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__accf17674391956b07f53ef85e10f580b07654713035e27a5750ec51453424bc)
                check_type(argname="argument lag_time_in_seconds", value=lag_time_in_seconds, expected_type=type_hints["lag_time_in_seconds"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument status_reason", value=status_reason, expected_type=type_hints["status_reason"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if lag_time_in_seconds is not None:
                self._values["lag_time_in_seconds"] = lag_time_in_seconds
            if status is not None:
                self._values["status"] = status
            if status_reason is not None:
                self._values["status_reason"] = status_reason

        @builtins.property
        def lag_time_in_seconds(self) -> typing.Optional[jsii.Number]:
            '''The lag time, in seconds.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasestandbysummary.html#cfn-odb-autonomousdatabase-databasestandbysummary-lagtimeinseconds
            '''
            result = self._values.get("lag_time_in_seconds")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The current status of the standby database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasestandbysummary.html#cfn-odb-autonomousdatabase-databasestandbysummary-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status_reason(self) -> typing.Optional[builtins.str]:
            '''Additional information about the status.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasestandbysummary.html#cfn-odb-autonomousdatabase-databasestandbysummary-statusreason
            '''
            result = self._values.get("status_reason")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseStandbySummaryProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.DatabaseToolProperty",
        jsii_struct_bases=[],
        name_mapping={
            "compute_count": "computeCount",
            "is_enabled": "isEnabled",
            "max_idle_time_in_minutes": "maxIdleTimeInMinutes",
            "name": "name",
        },
    )
    class DatabaseToolProperty:
        def __init__(
            self,
            *,
            compute_count: typing.Optional[jsii.Number] = None,
            is_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            max_idle_time_in_minutes: typing.Optional[jsii.Number] = None,
            name: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Information about a database tool.

            :param compute_count: The compute count for the tool.
            :param is_enabled: Indicates whether the tool is enabled.
            :param max_idle_time_in_minutes: The maximum idle time, in minutes.
            :param name: The name of the database tool.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasetool.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                database_tool_property = odb.CfnAutonomousDatabase.DatabaseToolProperty(
                    compute_count=123,
                    is_enabled=False,
                    max_idle_time_in_minutes=123,
                    name="name"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__7aab5ac27f6a469944c5cbdfeb20abf0cc7f75990cfda9588a95b98c0fe01e36)
                check_type(argname="argument compute_count", value=compute_count, expected_type=type_hints["compute_count"])
                check_type(argname="argument is_enabled", value=is_enabled, expected_type=type_hints["is_enabled"])
                check_type(argname="argument max_idle_time_in_minutes", value=max_idle_time_in_minutes, expected_type=type_hints["max_idle_time_in_minutes"])
                check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if compute_count is not None:
                self._values["compute_count"] = compute_count
            if is_enabled is not None:
                self._values["is_enabled"] = is_enabled
            if max_idle_time_in_minutes is not None:
                self._values["max_idle_time_in_minutes"] = max_idle_time_in_minutes
            if name is not None:
                self._values["name"] = name

        @builtins.property
        def compute_count(self) -> typing.Optional[jsii.Number]:
            '''The compute count for the tool.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasetool.html#cfn-odb-autonomousdatabase-databasetool-computecount
            '''
            result = self._values.get("compute_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def is_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether the tool is enabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasetool.html#cfn-odb-autonomousdatabase-databasetool-isenabled
            '''
            result = self._values.get("is_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def max_idle_time_in_minutes(self) -> typing.Optional[jsii.Number]:
            '''The maximum idle time, in minutes.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasetool.html#cfn-odb-autonomousdatabase-databasetool-maxidletimeinminutes
            '''
            result = self._values.get("max_idle_time_in_minutes")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def name(self) -> typing.Optional[builtins.str]:
            '''The name of the database tool.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-databasetool.html#cfn-odb-autonomousdatabase-databasetool-name
            '''
            result = self._values.get("name")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DatabaseToolProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.DisasterRecoveryConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "disaster_recovery_type": "disasterRecoveryType",
            "is_replicate_automatic_backups": "isReplicateAutomaticBackups",
            "is_snapshot_standby": "isSnapshotStandby",
        },
    )
    class DisasterRecoveryConfigurationProperty:
        def __init__(
            self,
            *,
            disaster_recovery_type: typing.Optional[builtins.str] = None,
            is_replicate_automatic_backups: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            is_snapshot_standby: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        ) -> None:
            '''The disaster recovery configuration.

            :param disaster_recovery_type: The type of disaster recovery.
            :param is_replicate_automatic_backups: Indicates whether automatic backups are replicated.
            :param is_snapshot_standby: Indicates whether the standby is a snapshot standby.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                disaster_recovery_configuration_property = odb.CfnAutonomousDatabase.DisasterRecoveryConfigurationProperty(
                    disaster_recovery_type="disasterRecoveryType",
                    is_replicate_automatic_backups=False,
                    is_snapshot_standby=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e083ea6bb6543526c7acdcc42147b4351b8f6c6f143fed191d9998afdd35d432)
                check_type(argname="argument disaster_recovery_type", value=disaster_recovery_type, expected_type=type_hints["disaster_recovery_type"])
                check_type(argname="argument is_replicate_automatic_backups", value=is_replicate_automatic_backups, expected_type=type_hints["is_replicate_automatic_backups"])
                check_type(argname="argument is_snapshot_standby", value=is_snapshot_standby, expected_type=type_hints["is_snapshot_standby"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if disaster_recovery_type is not None:
                self._values["disaster_recovery_type"] = disaster_recovery_type
            if is_replicate_automatic_backups is not None:
                self._values["is_replicate_automatic_backups"] = is_replicate_automatic_backups
            if is_snapshot_standby is not None:
                self._values["is_snapshot_standby"] = is_snapshot_standby

        @builtins.property
        def disaster_recovery_type(self) -> typing.Optional[builtins.str]:
            '''The type of disaster recovery.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-disasterrecoverytype
            '''
            result = self._values.get("disaster_recovery_type")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def is_replicate_automatic_backups(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether automatic backups are replicated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-isreplicateautomaticbackups
            '''
            result = self._values.get("is_replicate_automatic_backups")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def is_snapshot_standby(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether the standby is a snapshot standby.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration.html#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-issnapshotstandby
            '''
            result = self._values.get("is_snapshot_standby")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DisasterRecoveryConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.EncryptionKeyConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={"aws_encryption_key": "awsEncryptionKey"},
    )
    class EncryptionKeyConfigurationProperty:
        def __init__(
            self,
            *,
            aws_encryption_key: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The customer-managed encryption key configuration for the Autonomous Database.

            :param aws_encryption_key: The AWS KMS encryption key configuration for the Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                encryption_key_configuration_property = odb.CfnAutonomousDatabase.EncryptionKeyConfigurationProperty(
                    aws_encryption_key=odb.CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty(
                        external_id_type="externalIdType",
                        iam_role_arn="iamRoleArn",
                        kms_key_id="kmsKeyId"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__fe520ffb7516f16b0d31af5ea471ac8b173f3ec6d2725ca678e50696d11ea992)
                check_type(argname="argument aws_encryption_key", value=aws_encryption_key, expected_type=type_hints["aws_encryption_key"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if aws_encryption_key is not None:
                self._values["aws_encryption_key"] = aws_encryption_key

        @builtins.property
        def aws_encryption_key(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty"]]:
            '''The AWS KMS encryption key configuration for the Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration.html#cfn-odb-autonomousdatabase-encryptionkeyconfiguration-awsencryptionkey
            '''
            result = self._values.get("aws_encryption_key")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "EncryptionKeyConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.LongTermBackupScheduleProperty",
        jsii_struct_bases=[],
        name_mapping={
            "is_disabled": "isDisabled",
            "repeat_cadence": "repeatCadence",
            "retention_period_in_days": "retentionPeriodInDays",
            "time_of_backup": "timeOfBackup",
        },
    )
    class LongTermBackupScheduleProperty:
        def __init__(
            self,
            *,
            is_disabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            repeat_cadence: typing.Optional[builtins.str] = None,
            retention_period_in_days: typing.Optional[jsii.Number] = None,
            time_of_backup: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The long-term backup schedule configuration.

            :param is_disabled: Indicates whether the long-term backup schedule is disabled.
            :param repeat_cadence: The repeat cadence of the long-term backup schedule.
            :param retention_period_in_days: The retention period, in days, for long-term backups.
            :param time_of_backup: The time of the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                long_term_backup_schedule_property = odb.CfnAutonomousDatabase.LongTermBackupScheduleProperty(
                    is_disabled=False,
                    repeat_cadence="repeatCadence",
                    retention_period_in_days=123,
                    time_of_backup="timeOfBackup"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__6da174344e6e49654e8086ef337a031b161bef767690e096a9c4029253832398)
                check_type(argname="argument is_disabled", value=is_disabled, expected_type=type_hints["is_disabled"])
                check_type(argname="argument repeat_cadence", value=repeat_cadence, expected_type=type_hints["repeat_cadence"])
                check_type(argname="argument retention_period_in_days", value=retention_period_in_days, expected_type=type_hints["retention_period_in_days"])
                check_type(argname="argument time_of_backup", value=time_of_backup, expected_type=type_hints["time_of_backup"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if is_disabled is not None:
                self._values["is_disabled"] = is_disabled
            if repeat_cadence is not None:
                self._values["repeat_cadence"] = repeat_cadence
            if retention_period_in_days is not None:
                self._values["retention_period_in_days"] = retention_period_in_days
            if time_of_backup is not None:
                self._values["time_of_backup"] = time_of_backup

        @builtins.property
        def is_disabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether the long-term backup schedule is disabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html#cfn-odb-autonomousdatabase-longtermbackupschedule-isdisabled
            '''
            result = self._values.get("is_disabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def repeat_cadence(self) -> typing.Optional[builtins.str]:
            '''The repeat cadence of the long-term backup schedule.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html#cfn-odb-autonomousdatabase-longtermbackupschedule-repeatcadence
            '''
            result = self._values.get("repeat_cadence")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def retention_period_in_days(self) -> typing.Optional[jsii.Number]:
            '''The retention period, in days, for long-term backups.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html#cfn-odb-autonomousdatabase-longtermbackupschedule-retentionperiodindays
            '''
            result = self._values.get("retention_period_in_days")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def time_of_backup(self) -> typing.Optional[builtins.str]:
            '''The time of the backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html#cfn-odb-autonomousdatabase-longtermbackupschedule-timeofbackup
            '''
            result = self._values.get("time_of_backup")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "LongTermBackupScheduleProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "clone_type": "cloneType",
            "source_autonomous_database_id": "sourceAutonomousDatabaseId",
            "clone_table_space_list": "cloneTableSpaceList",
            "timestamp": "timestamp",
            "use_latest_available_backup_timestamp": "useLatestAvailableBackupTimestamp",
        },
    )
    class PointInTimeRestoreConfigurationProperty:
        def __init__(
            self,
            *,
            clone_type: builtins.str,
            source_autonomous_database_id: builtins.str,
            clone_table_space_list: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
            timestamp: typing.Optional[builtins.str] = None,
            use_latest_available_backup_timestamp: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        ) -> None:
            '''Configuration for creating an Autonomous Database from a point in time.

            :param clone_type: The type of clone to create.
            :param source_autonomous_database_id: The ID or ARN of the source Autonomous Database.
            :param clone_table_space_list: The list of tablespace numbers to clone.
            :param timestamp: The point in time to which the Autonomous Database is restored.
            :param use_latest_available_backup_timestamp: Indicates whether to restore to the latest available backup timestamp.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                point_in_time_restore_configuration_property = odb.CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty(
                    clone_type="cloneType",
                    source_autonomous_database_id="sourceAutonomousDatabaseId",
                
                    # the properties below are optional
                    clone_table_space_list=[123],
                    timestamp="timestamp",
                    use_latest_available_backup_timestamp=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__17fb2a69950dd925f3839ebe1511b99df0941398916c752eda5cf5ce94d96607)
                check_type(argname="argument clone_type", value=clone_type, expected_type=type_hints["clone_type"])
                check_type(argname="argument source_autonomous_database_id", value=source_autonomous_database_id, expected_type=type_hints["source_autonomous_database_id"])
                check_type(argname="argument clone_table_space_list", value=clone_table_space_list, expected_type=type_hints["clone_table_space_list"])
                check_type(argname="argument timestamp", value=timestamp, expected_type=type_hints["timestamp"])
                check_type(argname="argument use_latest_available_backup_timestamp", value=use_latest_available_backup_timestamp, expected_type=type_hints["use_latest_available_backup_timestamp"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "clone_type": clone_type,
                "source_autonomous_database_id": source_autonomous_database_id,
            }
            if clone_table_space_list is not None:
                self._values["clone_table_space_list"] = clone_table_space_list
            if timestamp is not None:
                self._values["timestamp"] = timestamp
            if use_latest_available_backup_timestamp is not None:
                self._values["use_latest_available_backup_timestamp"] = use_latest_available_backup_timestamp

        @builtins.property
        def clone_type(self) -> builtins.str:
            '''The type of clone to create.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetype
            '''
            result = self._values.get("clone_type")
            assert result is not None, "Required property 'clone_type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def source_autonomous_database_id(self) -> builtins.str:
            '''The ID or ARN of the source Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-sourceautonomousdatabaseid
            '''
            result = self._values.get("source_autonomous_database_id")
            assert result is not None, "Required property 'source_autonomous_database_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def clone_table_space_list(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The list of tablespace numbers to clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetablespacelist
            '''
            result = self._values.get("clone_table_space_list")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        @builtins.property
        def timestamp(self) -> typing.Optional[builtins.str]:
            '''The point in time to which the Autonomous Database is restored.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-timestamp
            '''
            result = self._values.get("timestamp")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def use_latest_available_backup_timestamp(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether to restore to the latest available backup timestamp.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-uselatestavailablebackuptimestamp
            '''
            result = self._values.get("use_latest_available_backup_timestamp")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "PointInTimeRestoreConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.ResourcePoolSummaryProperty",
        jsii_struct_bases=[],
        name_mapping={"is_disabled": "isDisabled", "pool_size": "poolSize"},
    )
    class ResourcePoolSummaryProperty:
        def __init__(
            self,
            *,
            is_disabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            pool_size: typing.Optional[jsii.Number] = None,
        ) -> None:
            '''Summary information about the elastic resource pool.

            :param is_disabled: Indicates whether the resource pool is disabled.
            :param pool_size: The size of the resource pool.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-resourcepoolsummary.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                resource_pool_summary_property = odb.CfnAutonomousDatabase.ResourcePoolSummaryProperty(
                    is_disabled=False,
                    pool_size=123
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8a8d0a79e4352e5d49588d7856573731c939565b6f4b41431b7fb03fb5ded0a4)
                check_type(argname="argument is_disabled", value=is_disabled, expected_type=type_hints["is_disabled"])
                check_type(argname="argument pool_size", value=pool_size, expected_type=type_hints["pool_size"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if is_disabled is not None:
                self._values["is_disabled"] = is_disabled
            if pool_size is not None:
                self._values["pool_size"] = pool_size

        @builtins.property
        def is_disabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether the resource pool is disabled.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-resourcepoolsummary.html#cfn-odb-autonomousdatabase-resourcepoolsummary-isdisabled
            '''
            result = self._values.get("is_disabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def pool_size(self) -> typing.Optional[jsii.Number]:
            '''The size of the resource pool.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-resourcepoolsummary.html#cfn-odb-autonomousdatabase-resourcepoolsummary-poolsize
            '''
            result = self._values.get("pool_size")
            return typing.cast(typing.Optional[jsii.Number], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ResourcePoolSummaryProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "autonomous_database_backup_id": "autonomousDatabaseBackupId",
            "clone_type": "cloneType",
            "clone_table_space_list": "cloneTableSpaceList",
        },
    )
    class RestoreFromBackupConfigurationProperty:
        def __init__(
            self,
            *,
            autonomous_database_backup_id: builtins.str,
            clone_type: builtins.str,
            clone_table_space_list: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
        ) -> None:
            '''Configuration for creating an Autonomous Database from a backup.

            :param autonomous_database_backup_id: The ID or ARN of the Autonomous Database backup to restore from.
            :param clone_type: The type of clone to create.
            :param clone_table_space_list: The list of tablespace numbers to clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                restore_from_backup_configuration_property = odb.CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty(
                    autonomous_database_backup_id="autonomousDatabaseBackupId",
                    clone_type="cloneType",
                
                    # the properties below are optional
                    clone_table_space_list=[123]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__e6f09a0bc25f21e9789e4daef6c34969ab88de894e57df94868afa9151e6e69d)
                check_type(argname="argument autonomous_database_backup_id", value=autonomous_database_backup_id, expected_type=type_hints["autonomous_database_backup_id"])
                check_type(argname="argument clone_type", value=clone_type, expected_type=type_hints["clone_type"])
                check_type(argname="argument clone_table_space_list", value=clone_table_space_list, expected_type=type_hints["clone_table_space_list"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "autonomous_database_backup_id": autonomous_database_backup_id,
                "clone_type": clone_type,
            }
            if clone_table_space_list is not None:
                self._values["clone_table_space_list"] = clone_table_space_list

        @builtins.property
        def autonomous_database_backup_id(self) -> builtins.str:
            '''The ID or ARN of the Autonomous Database backup to restore from.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.html#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-autonomousdatabasebackupid
            '''
            result = self._values.get("autonomous_database_backup_id")
            assert result is not None, "Required property 'autonomous_database_backup_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def clone_type(self) -> builtins.str:
            '''The type of clone to create.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.html#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetype
            '''
            result = self._values.get("clone_type")
            assert result is not None, "Required property 'clone_type' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def clone_table_space_list(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The list of tablespace numbers to clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.html#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetablespacelist
            '''
            result = self._values.get("clone_table_space_list")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "RestoreFromBackupConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.ScheduledOperationDetailsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "day_of_week": "dayOfWeek",
            "scheduled_start_time": "scheduledStartTime",
            "scheduled_stop_time": "scheduledStopTime",
        },
    )
    class ScheduledOperationDetailsProperty:
        def __init__(
            self,
            *,
            day_of_week: builtins.str,
            scheduled_start_time: typing.Optional[builtins.str] = None,
            scheduled_stop_time: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The scheduling details for a scheduled start or stop of the Autonomous Database.

            :param day_of_week: The day of the week for the scheduled operation.
            :param scheduled_start_time: The scheduled start time, in hh:mm format.
            :param scheduled_stop_time: The scheduled stop time, in hh:mm format.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-scheduledoperationdetails.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                scheduled_operation_details_property = odb.CfnAutonomousDatabase.ScheduledOperationDetailsProperty(
                    day_of_week="dayOfWeek",
                
                    # the properties below are optional
                    scheduled_start_time="scheduledStartTime",
                    scheduled_stop_time="scheduledStopTime"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__d923f1838e670a207f98b44b976ac6e72a47d2dc8eb76e5bf25317d3d206185c)
                check_type(argname="argument day_of_week", value=day_of_week, expected_type=type_hints["day_of_week"])
                check_type(argname="argument scheduled_start_time", value=scheduled_start_time, expected_type=type_hints["scheduled_start_time"])
                check_type(argname="argument scheduled_stop_time", value=scheduled_stop_time, expected_type=type_hints["scheduled_stop_time"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "day_of_week": day_of_week,
            }
            if scheduled_start_time is not None:
                self._values["scheduled_start_time"] = scheduled_start_time
            if scheduled_stop_time is not None:
                self._values["scheduled_stop_time"] = scheduled_stop_time

        @builtins.property
        def day_of_week(self) -> builtins.str:
            '''The day of the week for the scheduled operation.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-scheduledoperationdetails.html#cfn-odb-autonomousdatabase-scheduledoperationdetails-dayofweek
            '''
            result = self._values.get("day_of_week")
            assert result is not None, "Required property 'day_of_week' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def scheduled_start_time(self) -> typing.Optional[builtins.str]:
            '''The scheduled start time, in hh:mm format.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-scheduledoperationdetails.html#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstarttime
            '''
            result = self._values.get("scheduled_start_time")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def scheduled_stop_time(self) -> typing.Optional[builtins.str]:
            '''The scheduled stop time, in hh:mm format.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-scheduledoperationdetails.html#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstoptime
            '''
            result = self._values.get("scheduled_stop_time")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ScheduledOperationDetailsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabase.SourceConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "clone_to_refreshable": "cloneToRefreshable",
            "cross_region_data_guard": "crossRegionDataGuard",
            "cross_region_disaster_recovery": "crossRegionDisasterRecovery",
            "database_clone": "databaseClone",
            "point_in_time_restore": "pointInTimeRestore",
            "restore_from_backup": "restoreFromBackup",
        },
    )
    class SourceConfigurationProperty:
        def __init__(
            self,
            *,
            clone_to_refreshable: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            cross_region_data_guard: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            cross_region_disaster_recovery: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            database_clone: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.DatabaseCloneConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            point_in_time_restore: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            restore_from_backup: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The source configuration used to create the Autonomous Database from an existing database, a backup, or a cross-Region peer.

            Specify exactly one member, matching the Source property.

            :param clone_to_refreshable: Configuration for creating a refreshable clone.
            :param cross_region_data_guard: Configuration for creating a cross-Region Autonomous Data Guard standby.
            :param cross_region_disaster_recovery: Configuration for creating a cross-Region disaster recovery peer.
            :param database_clone: Configuration for cloning an existing Autonomous Database.
            :param point_in_time_restore: Configuration for creating an Autonomous Database from a point in time.
            :param restore_from_backup: Configuration for creating an Autonomous Database from a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                source_configuration_property = odb.CfnAutonomousDatabase.SourceConfigurationProperty(
                    clone_to_refreshable=odb.CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty(
                        source_autonomous_database_id="sourceAutonomousDatabaseId",
                
                        # the properties below are optional
                        auto_refresh_frequency_in_seconds=123,
                        auto_refresh_point_lag_in_seconds=123,
                        clone_type="cloneType",
                        open_mode="openMode",
                        refreshable_mode="refreshableMode",
                        time_of_auto_refresh_start="timeOfAutoRefreshStart"
                    ),
                    cross_region_data_guard=odb.CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty(
                        source_autonomous_database_arn="sourceAutonomousDatabaseArn"
                    ),
                    cross_region_disaster_recovery=odb.CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty(
                        remote_disaster_recovery_type="remoteDisasterRecoveryType",
                        source_autonomous_database_arn="sourceAutonomousDatabaseArn",
                
                        # the properties below are optional
                        is_replicate_automatic_backups=False
                    ),
                    database_clone=odb.CfnAutonomousDatabase.DatabaseCloneConfigurationProperty(
                        clone_type="cloneType",
                        source_autonomous_database_id="sourceAutonomousDatabaseId"
                    ),
                    point_in_time_restore=odb.CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty(
                        clone_type="cloneType",
                        source_autonomous_database_id="sourceAutonomousDatabaseId",
                
                        # the properties below are optional
                        clone_table_space_list=[123],
                        timestamp="timestamp",
                        use_latest_available_backup_timestamp=False
                    ),
                    restore_from_backup=odb.CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty(
                        autonomous_database_backup_id="autonomousDatabaseBackupId",
                        clone_type="cloneType",
                
                        # the properties below are optional
                        clone_table_space_list=[123]
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__33b907860872cc1d364326756214a08fc310bb9016a1712a1177890aebddbff5)
                check_type(argname="argument clone_to_refreshable", value=clone_to_refreshable, expected_type=type_hints["clone_to_refreshable"])
                check_type(argname="argument cross_region_data_guard", value=cross_region_data_guard, expected_type=type_hints["cross_region_data_guard"])
                check_type(argname="argument cross_region_disaster_recovery", value=cross_region_disaster_recovery, expected_type=type_hints["cross_region_disaster_recovery"])
                check_type(argname="argument database_clone", value=database_clone, expected_type=type_hints["database_clone"])
                check_type(argname="argument point_in_time_restore", value=point_in_time_restore, expected_type=type_hints["point_in_time_restore"])
                check_type(argname="argument restore_from_backup", value=restore_from_backup, expected_type=type_hints["restore_from_backup"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if clone_to_refreshable is not None:
                self._values["clone_to_refreshable"] = clone_to_refreshable
            if cross_region_data_guard is not None:
                self._values["cross_region_data_guard"] = cross_region_data_guard
            if cross_region_disaster_recovery is not None:
                self._values["cross_region_disaster_recovery"] = cross_region_disaster_recovery
            if database_clone is not None:
                self._values["database_clone"] = database_clone
            if point_in_time_restore is not None:
                self._values["point_in_time_restore"] = point_in_time_restore
            if restore_from_backup is not None:
                self._values["restore_from_backup"] = restore_from_backup

        @builtins.property
        def clone_to_refreshable(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty"]]:
            '''Configuration for creating a refreshable clone.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-clonetorefreshable
            '''
            result = self._values.get("clone_to_refreshable")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty"]], result)

        @builtins.property
        def cross_region_data_guard(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty"]]:
            '''Configuration for creating a cross-Region Autonomous Data Guard standby.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondataguard
            '''
            result = self._values.get("cross_region_data_guard")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty"]], result)

        @builtins.property
        def cross_region_disaster_recovery(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty"]]:
            '''Configuration for creating a cross-Region disaster recovery peer.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondisasterrecovery
            '''
            result = self._values.get("cross_region_disaster_recovery")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty"]], result)

        @builtins.property
        def database_clone(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseCloneConfigurationProperty"]]:
            '''Configuration for cloning an existing Autonomous Database.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-databaseclone
            '''
            result = self._values.get("database_clone")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseCloneConfigurationProperty"]], result)

        @builtins.property
        def point_in_time_restore(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty"]]:
            '''Configuration for creating an Autonomous Database from a point in time.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-pointintimerestore
            '''
            result = self._values.get("point_in_time_restore")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty"]], result)

        @builtins.property
        def restore_from_backup(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty"]]:
            '''Configuration for creating an Autonomous Database from a backup.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-autonomousdatabase-sourceconfiguration.html#cfn-odb-autonomousdatabase-sourceconfiguration-restorefrombackup
            '''
            result = self._values.get("restore_from_backup")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SourceConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.IAutonomousDatabaseBackupRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnAutonomousDatabaseBackup(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabaseBackup",
):
    '''A backup of an Oracle Database@AWS Autonomous Database.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html
    :cloudformationResource: AWS::ODB::AutonomousDatabaseBackup
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_autonomous_database_backup = odb.CfnAutonomousDatabaseBackup(self, "MyCfnAutonomousDatabaseBackup",
            autonomous_database_id="autonomousDatabaseId",
        
            # the properties below are optional
            display_name="displayName",
            retention_period_in_days=123,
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
        autonomous_database_id: builtins.str,
        display_name: typing.Optional[builtins.str] = None,
        retention_period_in_days: typing.Optional[jsii.Number] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::AutonomousDatabaseBackup``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param autonomous_database_id: The unique identifier of the Autonomous Database that the backup was created from.
        :param display_name: The user-friendly name of the Autonomous Database backup.
        :param retention_period_in_days: The retention period, in days, for the Autonomous Database backup.
        :param tags: The list of resource tags applied to the Autonomous Database backup.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b8a78e81d33acc82bf828223b9c3725ab899b52fbadce7fb4111a2cab4aee8dd)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnAutonomousDatabaseBackupProps(
            autonomous_database_id=autonomous_database_id,
            display_name=display_name,
            retention_period_in_days=retention_period_in_days,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForAutonomousDatabaseBackup")
    @builtins.classmethod
    def arn_for_autonomous_database_backup(
        cls,
        resource: "_aws_odb_a2fc65b3.IAutonomousDatabaseBackupRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9a6fd090df4223a944a5976c7e2e894dc7a7a4332dfd601b8a4ca0621f63c44a)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForAutonomousDatabaseBackup", [resource]))

    @jsii.member(jsii_name="isCfnAutonomousDatabaseBackup")
    @builtins.classmethod
    def is_cfn_autonomous_database_backup(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnAutonomousDatabaseBackup.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aaa805035a2d0c7786faa9bbca9b39c9c837f58f9d92800b9008e2360ce60f85)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnAutonomousDatabaseBackup", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4246a606c562ee1ebe5e5411fec703d2ec3cff280fe28da15d2a60f358096fea)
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
            type_hints = cached_type_hints(_typecheckingstub__975e1d150ce57863a6887ab9ec54eb0d1a97d1cd7f0bcebf9ad51627193ebd76)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrAutonomousDatabaseBackupArn")
    def attr_autonomous_database_backup_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the Autonomous Database backup.

        :cloudformationAttribute: AutonomousDatabaseBackupArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAutonomousDatabaseBackupArn"))

    @builtins.property
    @jsii.member(jsii_name="attrAutonomousDatabaseBackupId")
    def attr_autonomous_database_backup_id(self) -> builtins.str:
        '''The unique identifier of the Autonomous Database backup.

        :cloudformationAttribute: AutonomousDatabaseBackupId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrAutonomousDatabaseBackupId"))

    @builtins.property
    @jsii.member(jsii_name="attrDbVersion")
    def attr_db_version(self) -> builtins.str:
        '''The Oracle Database software version of the Autonomous Database backup.

        :cloudformationAttribute: DbVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDbVersion"))

    @builtins.property
    @jsii.member(jsii_name="attrIsAutomatic")
    def attr_is_automatic(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Indicates whether the backup was created automatically.

        :cloudformationAttribute: IsAutomatic
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrIsAutomatic"))

    @builtins.property
    @jsii.member(jsii_name="attrOcid")
    def attr_ocid(self) -> builtins.str:
        '''The Oracle Cloud Identifier (OCID) of the Autonomous Database backup.

        :cloudformationAttribute: Ocid
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOcid"))

    @builtins.property
    @jsii.member(jsii_name="attrSizeInTBs")
    def attr_size_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The size of the Autonomous Database backup, in terabytes (TB).

        :cloudformationAttribute: SizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The current status of the Autonomous Database backup.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrTimeAvailableTill")
    def attr_time_available_till(self) -> builtins.str:
        '''The date and time until which the Autonomous Database backup is available for restore.

        :cloudformationAttribute: TimeAvailableTill
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTimeAvailableTill"))

    @builtins.property
    @jsii.member(jsii_name="attrTimeEnded")
    def attr_time_ended(self) -> builtins.str:
        '''The date and time when the Autonomous Database backup ended.

        :cloudformationAttribute: TimeEnded
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTimeEnded"))

    @builtins.property
    @jsii.member(jsii_name="attrTimeStarted")
    def attr_time_started(self) -> builtins.str:
        '''The date and time when the Autonomous Database backup started.

        :cloudformationAttribute: TimeStarted
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrTimeStarted"))

    @builtins.property
    @jsii.member(jsii_name="attrType")
    def attr_type(self) -> builtins.str:
        '''The type of the Autonomous Database backup.

        :cloudformationAttribute: Type
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrType"))

    @builtins.property
    @jsii.member(jsii_name="autonomousDatabaseBackupRef")
    def autonomous_database_backup_ref(
        self,
    ) -> "_aws_odb_a2fc65b3.AutonomousDatabaseBackupReference":
        '''A reference to a AutonomousDatabaseBackup resource.'''
        return typing.cast("_aws_odb_a2fc65b3.AutonomousDatabaseBackupReference", jsii.get(self, "autonomousDatabaseBackupRef"))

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
    @jsii.member(jsii_name="autonomousDatabaseId")
    def autonomous_database_id(self) -> builtins.str:
        '''The unique identifier of the Autonomous Database that the backup was created from.'''
        return typing.cast(builtins.str, jsii.get(self, "autonomousDatabaseId"))

    @autonomous_database_id.setter
    def autonomous_database_id(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__25513fadbfa7a5d3fc176ab8d8ea70bb77ac6cba08a77ae67c1706f76d1f1b98)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "autonomousDatabaseId", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name of the Autonomous Database backup.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b99508ce1ffaf7c549b7c31ecc1b9ecc213e4846c69c50593f4c07dc946b4ff9)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="retentionPeriodInDays")
    def retention_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The retention period, in days, for the Autonomous Database backup.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "retentionPeriodInDays"))

    @retention_period_in_days.setter
    def retention_period_in_days(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cf3d7169332348213e15b12a82e76e394e1b114082acf7be9743dee6b63f6bc8)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "retentionPeriodInDays", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The list of resource tags applied to the Autonomous Database backup.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2ab93399a40092cef60a1120f0ca7e7243252655f2ce2a29a4f9fac7ff9979d5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabaseBackupProps",
    jsii_struct_bases=[],
    name_mapping={
        "autonomous_database_id": "autonomousDatabaseId",
        "display_name": "displayName",
        "retention_period_in_days": "retentionPeriodInDays",
        "tags": "tags",
    },
)
class CfnAutonomousDatabaseBackupProps:
    def __init__(
        self,
        *,
        autonomous_database_id: builtins.str,
        display_name: typing.Optional[builtins.str] = None,
        retention_period_in_days: typing.Optional[jsii.Number] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnAutonomousDatabaseBackup``.

        :param autonomous_database_id: The unique identifier of the Autonomous Database that the backup was created from.
        :param display_name: The user-friendly name of the Autonomous Database backup.
        :param retention_period_in_days: The retention period, in days, for the Autonomous Database backup.
        :param tags: The list of resource tags applied to the Autonomous Database backup.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_autonomous_database_backup_props = odb.CfnAutonomousDatabaseBackupProps(
                autonomous_database_id="autonomousDatabaseId",
            
                # the properties below are optional
                display_name="displayName",
                retention_period_in_days=123,
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a6115657fe497c5cbaccb49ce539f149d509f9ed6643e0f98870cd7b881615c1)
            check_type(argname="argument autonomous_database_id", value=autonomous_database_id, expected_type=type_hints["autonomous_database_id"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument retention_period_in_days", value=retention_period_in_days, expected_type=type_hints["retention_period_in_days"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "autonomous_database_id": autonomous_database_id,
        }
        if display_name is not None:
            self._values["display_name"] = display_name
        if retention_period_in_days is not None:
            self._values["retention_period_in_days"] = retention_period_in_days
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def autonomous_database_id(self) -> builtins.str:
        '''The unique identifier of the Autonomous Database that the backup was created from.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html#cfn-odb-autonomousdatabasebackup-autonomousdatabaseid
        '''
        result = self._values.get("autonomous_database_id")
        assert result is not None, "Required property 'autonomous_database_id' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name of the Autonomous Database backup.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html#cfn-odb-autonomousdatabasebackup-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def retention_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The retention period, in days, for the Autonomous Database backup.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html#cfn-odb-autonomousdatabasebackup-retentionperiodindays
        '''
        result = self._values.get("retention_period_in_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The list of resource tags applied to the Autonomous Database backup.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabasebackup.html#cfn-odb-autonomousdatabasebackup-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnAutonomousDatabaseBackupProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnAutonomousDatabaseProps",
    jsii_struct_bases=[],
    name_mapping={
        "admin_password_source": "adminPasswordSource",
        "admin_password_source_configuration": "adminPasswordSourceConfiguration",
        "allowlisted_ips": "allowlistedIps",
        "autonomous_maintenance_schedule_type": "autonomousMaintenanceScheduleType",
        "backup_retention_period_in_days": "backupRetentionPeriodInDays",
        "byol_compute_count_limit": "byolComputeCountLimit",
        "character_set": "characterSet",
        "compute_count": "computeCount",
        "cpu_core_count": "cpuCoreCount",
        "customer_contacts_to_send_to_oci": "customerContactsToSendToOci",
        "database_edition": "databaseEdition",
        "data_storage_size_in_g_bs": "dataStorageSizeInGBs",
        "data_storage_size_in_t_bs": "dataStorageSizeInTBs",
        "db_name": "dbName",
        "db_tools_details": "dbToolsDetails",
        "db_version": "dbVersion",
        "db_workload": "dbWorkload",
        "display_name": "displayName",
        "encryption_key_configuration": "encryptionKeyConfiguration",
        "encryption_key_provider": "encryptionKeyProvider",
        "is_auto_scaling_enabled": "isAutoScalingEnabled",
        "is_auto_scaling_for_storage_enabled": "isAutoScalingForStorageEnabled",
        "is_backup_retention_locked": "isBackupRetentionLocked",
        "is_local_data_guard_enabled": "isLocalDataGuardEnabled",
        "is_mtls_connection_required": "isMtlsConnectionRequired",
        "license_model": "licenseModel",
        "local_adg_auto_failover_max_data_loss_limit": "localAdgAutoFailoverMaxDataLossLimit",
        "long_term_backup_schedule": "longTermBackupSchedule",
        "ncharacter_set": "ncharacterSet",
        "odb_network_id": "odbNetworkId",
        "open_mode": "openMode",
        "permission_level": "permissionLevel",
        "private_endpoint_ip": "privateEndpointIp",
        "private_endpoint_label": "privateEndpointLabel",
        "resource_pool_leader_id": "resourcePoolLeaderId",
        "resource_pool_summary": "resourcePoolSummary",
        "scheduled_operations": "scheduledOperations",
        "source": "source",
        "source_configuration": "sourceConfiguration",
        "standby_allowlisted_ips": "standbyAllowlistedIps",
        "standby_allowlisted_ips_source": "standbyAllowlistedIpsSource",
        "tags": "tags",
    },
)
class CfnAutonomousDatabaseProps:
    def __init__(
        self,
        *,
        admin_password_source: typing.Optional[builtins.str] = None,
        admin_password_source_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
        autonomous_maintenance_schedule_type: typing.Optional[builtins.str] = None,
        backup_retention_period_in_days: typing.Optional[jsii.Number] = None,
        byol_compute_count_limit: typing.Optional[jsii.Number] = None,
        character_set: typing.Optional[builtins.str] = None,
        compute_count: typing.Optional[jsii.Number] = None,
        cpu_core_count: typing.Optional[jsii.Number] = None,
        customer_contacts_to_send_to_oci: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.CustomerContactProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        database_edition: typing.Optional[builtins.str] = None,
        data_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
        data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        db_name: typing.Optional[builtins.str] = None,
        db_tools_details: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.DatabaseToolProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        db_version: typing.Optional[builtins.str] = None,
        db_workload: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        encryption_key_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.EncryptionKeyConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        encryption_key_provider: typing.Optional[builtins.str] = None,
        is_auto_scaling_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_auto_scaling_for_storage_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_backup_retention_locked: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_local_data_guard_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_mtls_connection_required: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        local_adg_auto_failover_max_data_loss_limit: typing.Optional[jsii.Number] = None,
        long_term_backup_schedule: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.LongTermBackupScheduleProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ncharacter_set: typing.Optional[builtins.str] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        open_mode: typing.Optional[builtins.str] = None,
        permission_level: typing.Optional[builtins.str] = None,
        private_endpoint_ip: typing.Optional[builtins.str] = None,
        private_endpoint_label: typing.Optional[builtins.str] = None,
        resource_pool_leader_id: typing.Optional[builtins.str] = None,
        resource_pool_summary: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.ResourcePoolSummaryProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        scheduled_operations: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.ScheduledOperationDetailsProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        source: typing.Optional[builtins.str] = None,
        source_configuration: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnAutonomousDatabase.SourceConfigurationProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        standby_allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
        standby_allowlisted_ips_source: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnAutonomousDatabase``.

        :param admin_password_source: The source of the ADMIN password. Only passwords stored in AWS Secrets Manager are supported through CloudFormation.
        :param admin_password_source_configuration: The AWS Secrets Manager configuration for the ADMIN password.
        :param allowlisted_ips: The client IP access control list (ACL).
        :param autonomous_maintenance_schedule_type: The maintenance schedule type.
        :param backup_retention_period_in_days: The retention period for automatic backups, in days.
        :param byol_compute_count_limit: The maximum compute count that can be used with a bring-your-own-license model.
        :param character_set: The character set for the Autonomous Database.
        :param compute_count: The compute amount (ECPUs) available to the database.
        :param cpu_core_count: The number of CPU cores (OCPUs) available to the database.
        :param customer_contacts_to_send_to_oci: The contacts that receive maintenance notifications from Oracle.
        :param database_edition: The Oracle Database edition that applies to the Autonomous Database.
        :param data_storage_size_in_g_bs: The quantity of data in the database, in gigabytes.
        :param data_storage_size_in_t_bs: The quantity of data in the database, in terabytes.
        :param db_name: The database name.
        :param db_tools_details: The database tools configuration.
        :param db_version: A valid Oracle Database version for Autonomous Database.
        :param db_workload: The Autonomous Database workload type.
        :param display_name: The user-friendly name for the Autonomous Database.
        :param encryption_key_configuration: The customer-managed encryption key configuration for the Autonomous Database.
        :param encryption_key_provider: The provider of the encryption key for the Autonomous Database.
        :param is_auto_scaling_enabled: Indicates whether compute auto scaling is enabled.
        :param is_auto_scaling_for_storage_enabled: Indicates whether storage auto scaling is enabled.
        :param is_backup_retention_locked: Indicates whether the backup retention period is locked.
        :param is_local_data_guard_enabled: Indicates whether local Autonomous Data Guard is enabled.
        :param is_mtls_connection_required: Indicates whether the Autonomous Database requires mTLS connections.
        :param license_model: The Oracle license model that applies to the Autonomous Database.
        :param local_adg_auto_failover_max_data_loss_limit: The maximum data loss limit, in seconds, for local Autonomous Data Guard automatic failover.
        :param long_term_backup_schedule: The long-term backup schedule configuration.
        :param ncharacter_set: The national character set for the Autonomous Database.
        :param odb_network_id: The ID or ARN of the ODB network for the Autonomous Database.
        :param open_mode: The open mode of the Autonomous Database.
        :param permission_level: The permission level of the Autonomous Database.
        :param private_endpoint_ip: The private endpoint IP address for the Autonomous Database.
        :param private_endpoint_label: The private endpoint label for the Autonomous Database.
        :param resource_pool_leader_id: The ID or ARN of the elastic resource pool leader.
        :param resource_pool_summary: Summary information about the elastic resource pool.
        :param scheduled_operations: The scheduled start and stop times for the Autonomous Database.
        :param source: The source from which to create the Autonomous Database. NONE creates an empty database.
        :param source_configuration: The source configuration used to create the Autonomous Database from an existing database, a backup, or a cross-Region peer. Specify exactly one member, matching the Source property.
        :param standby_allowlisted_ips: The client IP access control list for the standby database.
        :param standby_allowlisted_ips_source: The source of the standby access control list.
        :param tags: The list of resource tags applied to the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_autonomous_database_props = odb.CfnAutonomousDatabaseProps(
                admin_password_source="adminPasswordSource",
                admin_password_source_configuration=odb.CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty(
                    secret_arn="secretArn",
            
                    # the properties below are optional
                    external_id_type="externalIdType",
                    iam_role_arn="iamRoleArn"
                ),
                allowlisted_ips=["allowlistedIps"],
                autonomous_maintenance_schedule_type="autonomousMaintenanceScheduleType",
                backup_retention_period_in_days=123,
                byol_compute_count_limit=123,
                character_set="characterSet",
                compute_count=123,
                cpu_core_count=123,
                customer_contacts_to_send_to_oci=[odb.CfnAutonomousDatabase.CustomerContactProperty(
                    email="email"
                )],
                database_edition="databaseEdition",
                data_storage_size_in_g_bs=123,
                data_storage_size_in_t_bs=123,
                db_name="dbName",
                db_tools_details=[odb.CfnAutonomousDatabase.DatabaseToolProperty(
                    compute_count=123,
                    is_enabled=False,
                    max_idle_time_in_minutes=123,
                    name="name"
                )],
                db_version="dbVersion",
                db_workload="dbWorkload",
                display_name="displayName",
                encryption_key_configuration=odb.CfnAutonomousDatabase.EncryptionKeyConfigurationProperty(
                    aws_encryption_key=odb.CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty(
                        external_id_type="externalIdType",
                        iam_role_arn="iamRoleArn",
                        kms_key_id="kmsKeyId"
                    )
                ),
                encryption_key_provider="encryptionKeyProvider",
                is_auto_scaling_enabled=False,
                is_auto_scaling_for_storage_enabled=False,
                is_backup_retention_locked=False,
                is_local_data_guard_enabled=False,
                is_mtls_connection_required=False,
                license_model="licenseModel",
                local_adg_auto_failover_max_data_loss_limit=123,
                long_term_backup_schedule=odb.CfnAutonomousDatabase.LongTermBackupScheduleProperty(
                    is_disabled=False,
                    repeat_cadence="repeatCadence",
                    retention_period_in_days=123,
                    time_of_backup="timeOfBackup"
                ),
                ncharacter_set="ncharacterSet",
                odb_network_id="odbNetworkId",
                open_mode="openMode",
                permission_level="permissionLevel",
                private_endpoint_ip="privateEndpointIp",
                private_endpoint_label="privateEndpointLabel",
                resource_pool_leader_id="resourcePoolLeaderId",
                resource_pool_summary=odb.CfnAutonomousDatabase.ResourcePoolSummaryProperty(
                    is_disabled=False,
                    pool_size=123
                ),
                scheduled_operations=[odb.CfnAutonomousDatabase.ScheduledOperationDetailsProperty(
                    day_of_week="dayOfWeek",
            
                    # the properties below are optional
                    scheduled_start_time="scheduledStartTime",
                    scheduled_stop_time="scheduledStopTime"
                )],
                source="source",
                source_configuration=odb.CfnAutonomousDatabase.SourceConfigurationProperty(
                    clone_to_refreshable=odb.CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty(
                        source_autonomous_database_id="sourceAutonomousDatabaseId",
            
                        # the properties below are optional
                        auto_refresh_frequency_in_seconds=123,
                        auto_refresh_point_lag_in_seconds=123,
                        clone_type="cloneType",
                        open_mode="openMode",
                        refreshable_mode="refreshableMode",
                        time_of_auto_refresh_start="timeOfAutoRefreshStart"
                    ),
                    cross_region_data_guard=odb.CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty(
                        source_autonomous_database_arn="sourceAutonomousDatabaseArn"
                    ),
                    cross_region_disaster_recovery=odb.CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty(
                        remote_disaster_recovery_type="remoteDisasterRecoveryType",
                        source_autonomous_database_arn="sourceAutonomousDatabaseArn",
            
                        # the properties below are optional
                        is_replicate_automatic_backups=False
                    ),
                    database_clone=odb.CfnAutonomousDatabase.DatabaseCloneConfigurationProperty(
                        clone_type="cloneType",
                        source_autonomous_database_id="sourceAutonomousDatabaseId"
                    ),
                    point_in_time_restore=odb.CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty(
                        clone_type="cloneType",
                        source_autonomous_database_id="sourceAutonomousDatabaseId",
            
                        # the properties below are optional
                        clone_table_space_list=[123],
                        timestamp="timestamp",
                        use_latest_available_backup_timestamp=False
                    ),
                    restore_from_backup=odb.CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty(
                        autonomous_database_backup_id="autonomousDatabaseBackupId",
                        clone_type="cloneType",
            
                        # the properties below are optional
                        clone_table_space_list=[123]
                    )
                ),
                standby_allowlisted_ips=["standbyAllowlistedIps"],
                standby_allowlisted_ips_source="standbyAllowlistedIpsSource",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1a92696c42f9d4f2eed8f1d8b43be7e2265a67f9db4739f38c58d7585ee314c3)
            check_type(argname="argument admin_password_source", value=admin_password_source, expected_type=type_hints["admin_password_source"])
            check_type(argname="argument admin_password_source_configuration", value=admin_password_source_configuration, expected_type=type_hints["admin_password_source_configuration"])
            check_type(argname="argument allowlisted_ips", value=allowlisted_ips, expected_type=type_hints["allowlisted_ips"])
            check_type(argname="argument autonomous_maintenance_schedule_type", value=autonomous_maintenance_schedule_type, expected_type=type_hints["autonomous_maintenance_schedule_type"])
            check_type(argname="argument backup_retention_period_in_days", value=backup_retention_period_in_days, expected_type=type_hints["backup_retention_period_in_days"])
            check_type(argname="argument byol_compute_count_limit", value=byol_compute_count_limit, expected_type=type_hints["byol_compute_count_limit"])
            check_type(argname="argument character_set", value=character_set, expected_type=type_hints["character_set"])
            check_type(argname="argument compute_count", value=compute_count, expected_type=type_hints["compute_count"])
            check_type(argname="argument cpu_core_count", value=cpu_core_count, expected_type=type_hints["cpu_core_count"])
            check_type(argname="argument customer_contacts_to_send_to_oci", value=customer_contacts_to_send_to_oci, expected_type=type_hints["customer_contacts_to_send_to_oci"])
            check_type(argname="argument database_edition", value=database_edition, expected_type=type_hints["database_edition"])
            check_type(argname="argument data_storage_size_in_g_bs", value=data_storage_size_in_g_bs, expected_type=type_hints["data_storage_size_in_g_bs"])
            check_type(argname="argument data_storage_size_in_t_bs", value=data_storage_size_in_t_bs, expected_type=type_hints["data_storage_size_in_t_bs"])
            check_type(argname="argument db_name", value=db_name, expected_type=type_hints["db_name"])
            check_type(argname="argument db_tools_details", value=db_tools_details, expected_type=type_hints["db_tools_details"])
            check_type(argname="argument db_version", value=db_version, expected_type=type_hints["db_version"])
            check_type(argname="argument db_workload", value=db_workload, expected_type=type_hints["db_workload"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument encryption_key_configuration", value=encryption_key_configuration, expected_type=type_hints["encryption_key_configuration"])
            check_type(argname="argument encryption_key_provider", value=encryption_key_provider, expected_type=type_hints["encryption_key_provider"])
            check_type(argname="argument is_auto_scaling_enabled", value=is_auto_scaling_enabled, expected_type=type_hints["is_auto_scaling_enabled"])
            check_type(argname="argument is_auto_scaling_for_storage_enabled", value=is_auto_scaling_for_storage_enabled, expected_type=type_hints["is_auto_scaling_for_storage_enabled"])
            check_type(argname="argument is_backup_retention_locked", value=is_backup_retention_locked, expected_type=type_hints["is_backup_retention_locked"])
            check_type(argname="argument is_local_data_guard_enabled", value=is_local_data_guard_enabled, expected_type=type_hints["is_local_data_guard_enabled"])
            check_type(argname="argument is_mtls_connection_required", value=is_mtls_connection_required, expected_type=type_hints["is_mtls_connection_required"])
            check_type(argname="argument license_model", value=license_model, expected_type=type_hints["license_model"])
            check_type(argname="argument local_adg_auto_failover_max_data_loss_limit", value=local_adg_auto_failover_max_data_loss_limit, expected_type=type_hints["local_adg_auto_failover_max_data_loss_limit"])
            check_type(argname="argument long_term_backup_schedule", value=long_term_backup_schedule, expected_type=type_hints["long_term_backup_schedule"])
            check_type(argname="argument ncharacter_set", value=ncharacter_set, expected_type=type_hints["ncharacter_set"])
            check_type(argname="argument odb_network_id", value=odb_network_id, expected_type=type_hints["odb_network_id"])
            check_type(argname="argument open_mode", value=open_mode, expected_type=type_hints["open_mode"])
            check_type(argname="argument permission_level", value=permission_level, expected_type=type_hints["permission_level"])
            check_type(argname="argument private_endpoint_ip", value=private_endpoint_ip, expected_type=type_hints["private_endpoint_ip"])
            check_type(argname="argument private_endpoint_label", value=private_endpoint_label, expected_type=type_hints["private_endpoint_label"])
            check_type(argname="argument resource_pool_leader_id", value=resource_pool_leader_id, expected_type=type_hints["resource_pool_leader_id"])
            check_type(argname="argument resource_pool_summary", value=resource_pool_summary, expected_type=type_hints["resource_pool_summary"])
            check_type(argname="argument scheduled_operations", value=scheduled_operations, expected_type=type_hints["scheduled_operations"])
            check_type(argname="argument source", value=source, expected_type=type_hints["source"])
            check_type(argname="argument source_configuration", value=source_configuration, expected_type=type_hints["source_configuration"])
            check_type(argname="argument standby_allowlisted_ips", value=standby_allowlisted_ips, expected_type=type_hints["standby_allowlisted_ips"])
            check_type(argname="argument standby_allowlisted_ips_source", value=standby_allowlisted_ips_source, expected_type=type_hints["standby_allowlisted_ips_source"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if admin_password_source is not None:
            self._values["admin_password_source"] = admin_password_source
        if admin_password_source_configuration is not None:
            self._values["admin_password_source_configuration"] = admin_password_source_configuration
        if allowlisted_ips is not None:
            self._values["allowlisted_ips"] = allowlisted_ips
        if autonomous_maintenance_schedule_type is not None:
            self._values["autonomous_maintenance_schedule_type"] = autonomous_maintenance_schedule_type
        if backup_retention_period_in_days is not None:
            self._values["backup_retention_period_in_days"] = backup_retention_period_in_days
        if byol_compute_count_limit is not None:
            self._values["byol_compute_count_limit"] = byol_compute_count_limit
        if character_set is not None:
            self._values["character_set"] = character_set
        if compute_count is not None:
            self._values["compute_count"] = compute_count
        if cpu_core_count is not None:
            self._values["cpu_core_count"] = cpu_core_count
        if customer_contacts_to_send_to_oci is not None:
            self._values["customer_contacts_to_send_to_oci"] = customer_contacts_to_send_to_oci
        if database_edition is not None:
            self._values["database_edition"] = database_edition
        if data_storage_size_in_g_bs is not None:
            self._values["data_storage_size_in_g_bs"] = data_storage_size_in_g_bs
        if data_storage_size_in_t_bs is not None:
            self._values["data_storage_size_in_t_bs"] = data_storage_size_in_t_bs
        if db_name is not None:
            self._values["db_name"] = db_name
        if db_tools_details is not None:
            self._values["db_tools_details"] = db_tools_details
        if db_version is not None:
            self._values["db_version"] = db_version
        if db_workload is not None:
            self._values["db_workload"] = db_workload
        if display_name is not None:
            self._values["display_name"] = display_name
        if encryption_key_configuration is not None:
            self._values["encryption_key_configuration"] = encryption_key_configuration
        if encryption_key_provider is not None:
            self._values["encryption_key_provider"] = encryption_key_provider
        if is_auto_scaling_enabled is not None:
            self._values["is_auto_scaling_enabled"] = is_auto_scaling_enabled
        if is_auto_scaling_for_storage_enabled is not None:
            self._values["is_auto_scaling_for_storage_enabled"] = is_auto_scaling_for_storage_enabled
        if is_backup_retention_locked is not None:
            self._values["is_backup_retention_locked"] = is_backup_retention_locked
        if is_local_data_guard_enabled is not None:
            self._values["is_local_data_guard_enabled"] = is_local_data_guard_enabled
        if is_mtls_connection_required is not None:
            self._values["is_mtls_connection_required"] = is_mtls_connection_required
        if license_model is not None:
            self._values["license_model"] = license_model
        if local_adg_auto_failover_max_data_loss_limit is not None:
            self._values["local_adg_auto_failover_max_data_loss_limit"] = local_adg_auto_failover_max_data_loss_limit
        if long_term_backup_schedule is not None:
            self._values["long_term_backup_schedule"] = long_term_backup_schedule
        if ncharacter_set is not None:
            self._values["ncharacter_set"] = ncharacter_set
        if odb_network_id is not None:
            self._values["odb_network_id"] = odb_network_id
        if open_mode is not None:
            self._values["open_mode"] = open_mode
        if permission_level is not None:
            self._values["permission_level"] = permission_level
        if private_endpoint_ip is not None:
            self._values["private_endpoint_ip"] = private_endpoint_ip
        if private_endpoint_label is not None:
            self._values["private_endpoint_label"] = private_endpoint_label
        if resource_pool_leader_id is not None:
            self._values["resource_pool_leader_id"] = resource_pool_leader_id
        if resource_pool_summary is not None:
            self._values["resource_pool_summary"] = resource_pool_summary
        if scheduled_operations is not None:
            self._values["scheduled_operations"] = scheduled_operations
        if source is not None:
            self._values["source"] = source
        if source_configuration is not None:
            self._values["source_configuration"] = source_configuration
        if standby_allowlisted_ips is not None:
            self._values["standby_allowlisted_ips"] = standby_allowlisted_ips
        if standby_allowlisted_ips_source is not None:
            self._values["standby_allowlisted_ips_source"] = standby_allowlisted_ips_source
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def admin_password_source(self) -> typing.Optional[builtins.str]:
        '''The source of the ADMIN password.

        Only passwords stored in AWS Secrets Manager are supported through CloudFormation.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-adminpasswordsource
        '''
        result = self._values.get("admin_password_source")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def admin_password_source_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty"]]:
        '''The AWS Secrets Manager configuration for the ADMIN password.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration
        '''
        result = self._values.get("admin_password_source_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty"]], result)

    @builtins.property
    def allowlisted_ips(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The client IP access control list (ACL).

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-allowlistedips
        '''
        result = self._values.get("allowlisted_ips")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def autonomous_maintenance_schedule_type(self) -> typing.Optional[builtins.str]:
        '''The maintenance schedule type.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-autonomousmaintenancescheduletype
        '''
        result = self._values.get("autonomous_maintenance_schedule_type")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def backup_retention_period_in_days(self) -> typing.Optional[jsii.Number]:
        '''The retention period for automatic backups, in days.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-backupretentionperiodindays
        '''
        result = self._values.get("backup_retention_period_in_days")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def byol_compute_count_limit(self) -> typing.Optional[jsii.Number]:
        '''The maximum compute count that can be used with a bring-your-own-license model.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-byolcomputecountlimit
        '''
        result = self._values.get("byol_compute_count_limit")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def character_set(self) -> typing.Optional[builtins.str]:
        '''The character set for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-characterset
        '''
        result = self._values.get("character_set")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def compute_count(self) -> typing.Optional[jsii.Number]:
        '''The compute amount (ECPUs) available to the database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-computecount
        '''
        result = self._values.get("compute_count")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def cpu_core_count(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores (OCPUs) available to the database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-cpucorecount
        '''
        result = self._values.get("cpu_core_count")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def customer_contacts_to_send_to_oci(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CustomerContactProperty"]]]]:
        '''The contacts that receive maintenance notifications from Oracle.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-customercontactstosendtooci
        '''
        result = self._values.get("customer_contacts_to_send_to_oci")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.CustomerContactProperty"]]]], result)

    @builtins.property
    def database_edition(self) -> typing.Optional[builtins.str]:
        '''The Oracle Database edition that applies to the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-databaseedition
        '''
        result = self._values.get("database_edition")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def data_storage_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The quantity of data in the database, in gigabytes.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-datastoragesizeingbs
        '''
        result = self._values.get("data_storage_size_in_g_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The quantity of data in the database, in terabytes.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-datastoragesizeintbs
        '''
        result = self._values.get("data_storage_size_in_t_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def db_name(self) -> typing.Optional[builtins.str]:
        '''The database name.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-dbname
        '''
        result = self._values.get("db_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def db_tools_details(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseToolProperty"]]]]:
        '''The database tools configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-dbtoolsdetails
        '''
        result = self._values.get("db_tools_details")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.DatabaseToolProperty"]]]], result)

    @builtins.property
    def db_version(self) -> typing.Optional[builtins.str]:
        '''A valid Oracle Database version for Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-dbversion
        '''
        result = self._values.get("db_version")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def db_workload(self) -> typing.Optional[builtins.str]:
        '''The Autonomous Database workload type.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-dbworkload
        '''
        result = self._values.get("db_workload")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def encryption_key_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.EncryptionKeyConfigurationProperty"]]:
        '''The customer-managed encryption key configuration for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-encryptionkeyconfiguration
        '''
        result = self._values.get("encryption_key_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.EncryptionKeyConfigurationProperty"]], result)

    @builtins.property
    def encryption_key_provider(self) -> typing.Optional[builtins.str]:
        '''The provider of the encryption key for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-encryptionkeyprovider
        '''
        result = self._values.get("encryption_key_provider")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def is_auto_scaling_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether compute auto scaling is enabled.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-isautoscalingenabled
        '''
        result = self._values.get("is_auto_scaling_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def is_auto_scaling_for_storage_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether storage auto scaling is enabled.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-isautoscalingforstorageenabled
        '''
        result = self._values.get("is_auto_scaling_for_storage_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def is_backup_retention_locked(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether the backup retention period is locked.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-isbackupretentionlocked
        '''
        result = self._values.get("is_backup_retention_locked")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def is_local_data_guard_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether local Autonomous Data Guard is enabled.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-islocaldataguardenabled
        '''
        result = self._values.get("is_local_data_guard_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def is_mtls_connection_required(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Indicates whether the Autonomous Database requires mTLS connections.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-ismtlsconnectionrequired
        '''
        result = self._values.get("is_mtls_connection_required")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model that applies to the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-licensemodel
        '''
        result = self._values.get("license_model")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def local_adg_auto_failover_max_data_loss_limit(
        self,
    ) -> typing.Optional[jsii.Number]:
        '''The maximum data loss limit, in seconds, for local Autonomous Data Guard automatic failover.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-localadgautofailovermaxdatalosslimit
        '''
        result = self._values.get("local_adg_auto_failover_max_data_loss_limit")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def long_term_backup_schedule(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.LongTermBackupScheduleProperty"]]:
        '''The long-term backup schedule configuration.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-longtermbackupschedule
        '''
        result = self._values.get("long_term_backup_schedule")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.LongTermBackupScheduleProperty"]], result)

    @builtins.property
    def ncharacter_set(self) -> typing.Optional[builtins.str]:
        '''The national character set for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-ncharacterset
        '''
        result = self._values.get("ncharacter_set")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The ID or ARN of the ODB network for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-odbnetworkid
        '''
        result = self._values.get("odb_network_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def open_mode(self) -> typing.Optional[builtins.str]:
        '''The open mode of the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-openmode
        '''
        result = self._values.get("open_mode")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def permission_level(self) -> typing.Optional[builtins.str]:
        '''The permission level of the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-permissionlevel
        '''
        result = self._values.get("permission_level")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def private_endpoint_ip(self) -> typing.Optional[builtins.str]:
        '''The private endpoint IP address for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-privateendpointip
        '''
        result = self._values.get("private_endpoint_ip")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def private_endpoint_label(self) -> typing.Optional[builtins.str]:
        '''The private endpoint label for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-privateendpointlabel
        '''
        result = self._values.get("private_endpoint_label")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def resource_pool_leader_id(self) -> typing.Optional[builtins.str]:
        '''The ID or ARN of the elastic resource pool leader.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-resourcepoolleaderid
        '''
        result = self._values.get("resource_pool_leader_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def resource_pool_summary(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ResourcePoolSummaryProperty"]]:
        '''Summary information about the elastic resource pool.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-resourcepoolsummary
        '''
        result = self._values.get("resource_pool_summary")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ResourcePoolSummaryProperty"]], result)

    @builtins.property
    def scheduled_operations(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ScheduledOperationDetailsProperty"]]]]:
        '''The scheduled start and stop times for the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-scheduledoperations
        '''
        result = self._values.get("scheduled_operations")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.ScheduledOperationDetailsProperty"]]]], result)

    @builtins.property
    def source(self) -> typing.Optional[builtins.str]:
        '''The source from which to create the Autonomous Database.

        NONE creates an empty database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-source
        '''
        result = self._values.get("source")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def source_configuration(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.SourceConfigurationProperty"]]:
        '''The source configuration used to create the Autonomous Database from an existing database, a backup, or a cross-Region peer.

        Specify exactly one member, matching the Source property.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-sourceconfiguration
        '''
        result = self._values.get("source_configuration")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnAutonomousDatabase.SourceConfigurationProperty"]], result)

    @builtins.property
    def standby_allowlisted_ips(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The client IP access control list for the standby database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-standbyallowlistedips
        '''
        result = self._values.get("standby_allowlisted_ips")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def standby_allowlisted_ips_source(self) -> typing.Optional[builtins.str]:
        '''The source of the standby access control list.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-standbyallowlistedipssource
        '''
        result = self._values.get("standby_allowlisted_ips_source")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The list of resource tags applied to the Autonomous Database.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-autonomousdatabase.html#cfn-odb-autonomousdatabase-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnAutonomousDatabaseProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.ICloudAutonomousVmClusterRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCloudAutonomousVmCluster(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudAutonomousVmCluster",
):
    '''The ``AWS::ODB::CloudAutonomousVmCluster`` resource creates an Autonomous VM cluster.

    An Autonomous VM cluster provides the infrastructure for running Autonomous Databases.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html
    :cloudformationResource: AWS::ODB::CloudAutonomousVmCluster
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_cloud_autonomous_vm_cluster = odb.CfnCloudAutonomousVmCluster(self, "MyCfnCloudAutonomousVmCluster",
            autonomous_data_storage_size_in_t_bs=123,
            cloud_exadata_infrastructure_id="cloudExadataInfrastructureId",
            cpu_core_count_per_node=123,
            db_servers=["dbServers"],
            description="description",
            display_name="displayName",
            iam_roles=[odb.CfnCloudAutonomousVmCluster.IamRoleProperty(
                aws_integration="awsIntegration",
                iam_role_arn="iamRoleArn",
                status="status"
            )],
            is_mtls_enabled_vm_cluster=False,
            license_model="licenseModel",
            maintenance_window=odb.CfnCloudAutonomousVmCluster.MaintenanceWindowProperty(
                days_of_week=["daysOfWeek"],
                hours_of_day=[123],
                lead_time_in_weeks=123,
                months=["months"],
                preference="preference",
                weeks_of_month=[123]
            ),
            memory_per_oracle_compute_unit_in_g_bs=123,
            odb_network_id="odbNetworkId",
            scan_listener_port_non_tls=123,
            scan_listener_port_tls=123,
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            time_zone="timeZone",
            total_container_databases=123
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        autonomous_data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
        cpu_core_count_per_node: typing.Optional[jsii.Number] = None,
        db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
        description: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        iam_roles: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudAutonomousVmCluster.IamRoleProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        is_mtls_enabled_vm_cluster: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        maintenance_window: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudAutonomousVmCluster.MaintenanceWindowProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        memory_per_oracle_compute_unit_in_g_bs: typing.Optional[jsii.Number] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        scan_listener_port_non_tls: typing.Optional[jsii.Number] = None,
        scan_listener_port_tls: typing.Optional[jsii.Number] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        time_zone: typing.Optional[builtins.str] = None,
        total_container_databases: typing.Optional[jsii.Number] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::CloudAutonomousVmCluster``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param autonomous_data_storage_size_in_t_bs: The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB. Required when creating an Autonomous VM cluster.
        :param cloud_exadata_infrastructure_id: The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param cpu_core_count_per_node: The number of CPU cores enabled per node in the Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param db_servers: The list of database servers associated with the Autonomous VM cluster.
        :param description: The user-provided description of the Autonomous VM cluster.
        :param display_name: The display name of the Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param iam_roles: The AWS Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster.
        :param is_mtls_enabled_vm_cluster: Specifies whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster.
        :param license_model: The Oracle license model that applies to the Autonomous VM cluster. Valid values are ``LICENSE_INCLUDED`` or ``BRING_YOUR_OWN_LICENSE`` .
        :param maintenance_window: The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.
        :param memory_per_oracle_compute_unit_in_g_bs: The amount of memory allocated per Oracle Compute Unit, in GB. Required when creating an Autonomous VM cluster.
        :param odb_network_id: The unique identifier of the ODB network associated with this Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param scan_listener_port_non_tls: The SCAN listener port for non-TLS (TCP) protocol. The default is 1521.
        :param scan_listener_port_tls: The SCAN listener port for TLS (TCP) protocol. The default is 2484.
        :param tags: Tags to assign to the Autonomous Vm Cluster.
        :param time_zone: The time zone of the Autonomous VM cluster.
        :param total_container_databases: The total number of Autonomous Container Databases that can be created with the allocated local storage. Required when creating an Autonomous VM cluster.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d5f3b11bad526801ca3c7c4e0e6c7dadf7c59ded4c26290e2160449d622fe4b7)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCloudAutonomousVmClusterProps(
            autonomous_data_storage_size_in_t_bs=autonomous_data_storage_size_in_t_bs,
            cloud_exadata_infrastructure_id=cloud_exadata_infrastructure_id,
            cpu_core_count_per_node=cpu_core_count_per_node,
            db_servers=db_servers,
            description=description,
            display_name=display_name,
            iam_roles=iam_roles,
            is_mtls_enabled_vm_cluster=is_mtls_enabled_vm_cluster,
            license_model=license_model,
            maintenance_window=maintenance_window,
            memory_per_oracle_compute_unit_in_g_bs=memory_per_oracle_compute_unit_in_g_bs,
            odb_network_id=odb_network_id,
            scan_listener_port_non_tls=scan_listener_port_non_tls,
            scan_listener_port_tls=scan_listener_port_tls,
            tags=tags,
            time_zone=time_zone,
            total_container_databases=total_container_databases,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCloudAutonomousVmCluster")
    @builtins.classmethod
    def arn_for_cloud_autonomous_vm_cluster(
        cls,
        resource: "_aws_odb_a2fc65b3.ICloudAutonomousVmClusterRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__86063b64a76451e09f7cc3c098d3a20d6095c5fd75becc743f4fb325ff458295)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCloudAutonomousVmCluster", [resource]))

    @jsii.member(jsii_name="isCfnCloudAutonomousVmCluster")
    @builtins.classmethod
    def is_cfn_cloud_autonomous_vm_cluster(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCloudAutonomousVmCluster.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6ce337b4462c2a2db2945b875b9f04881a80baf036e635c50ef2333cb3a45472)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCloudAutonomousVmCluster", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__84a4f6b25bd9fc71f4af4608dc8d871a48a14e3aa106d9234cbf4fe28cb2b58f)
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
            type_hints = cached_type_hints(_typecheckingstub__1e2eb3cdd94f355c2d04e4e4acfc5c7ab515c2cf6e1291a5cd397e7293bef9dc)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrAutonomousDataStoragePercentage")
    def attr_autonomous_data_storage_percentage(
        self,
    ) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The percentage of data storage currently in use for Autonomous Databases in the Autonomous VM cluster.

        :cloudformationAttribute: AutonomousDataStoragePercentage
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrAutonomousDataStoragePercentage"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailableAutonomousDataStorageSizeInTBs")
    def attr_available_autonomous_data_storage_size_in_t_bs(
        self,
    ) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The available data storage space for Autonomous Databases in the Autonomous VM cluster, in TB.

        :cloudformationAttribute: AvailableAutonomousDataStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrAvailableAutonomousDataStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailableContainerDatabases")
    def attr_available_container_databases(self) -> jsii.Number:
        '''The number of Autonomous CDBs that you can create with the currently available storage.

        :cloudformationAttribute: AvailableContainerDatabases
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrAvailableContainerDatabases"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailableCpus")
    def attr_available_cpus(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The number of CPU cores available for allocation to Autonomous Databases.

        :cloudformationAttribute: AvailableCpus
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrAvailableCpus"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudAutonomousVmClusterArn")
    def attr_cloud_autonomous_vm_cluster_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) for the Autonomous VM cluster.

        :cloudformationAttribute: CloudAutonomousVmClusterArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudAutonomousVmClusterArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudAutonomousVmClusterId")
    def attr_cloud_autonomous_vm_cluster_id(self) -> builtins.str:
        '''The unique identifier of the Autonomous VM cluster.

        :cloudformationAttribute: CloudAutonomousVmClusterId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudAutonomousVmClusterId"))

    @builtins.property
    @jsii.member(jsii_name="attrComputeModel")
    def attr_compute_model(self) -> builtins.str:
        '''The compute model of the Autonomous VM cluster: ECPU or OCPU.

        :cloudformationAttribute: ComputeModel
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrComputeModel"))

    @builtins.property
    @jsii.member(jsii_name="attrCpuCoreCount")
    def attr_cpu_core_count(self) -> jsii.Number:
        '''The total number of CPU cores in the Autonomous VM cluster.

        :cloudformationAttribute: CpuCoreCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrCpuCoreCount"))

    @builtins.property
    @jsii.member(jsii_name="attrCpuPercentage")
    def attr_cpu_percentage(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The percentage of total CPU cores currently in use in the Autonomous VM cluster.

        :cloudformationAttribute: CpuPercentage
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrCpuPercentage"))

    @builtins.property
    @jsii.member(jsii_name="attrDataStorageSizeInGBs")
    def attr_data_storage_size_in_g_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The total data storage allocated to the Autonomous VM cluster, in GB.

        :cloudformationAttribute: DataStorageSizeInGBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrDataStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrDataStorageSizeInTBs")
    def attr_data_storage_size_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The total data storage allocated to the Autonomous VM cluster, in TB.

        :cloudformationAttribute: DataStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrDataStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrDbNodeStorageSizeInGBs")
    def attr_db_node_storage_size_in_g_bs(self) -> jsii.Number:
        '''The local node storage allocated to the Autonomous VM cluster, in gigabytes (GB).

        :cloudformationAttribute: DbNodeStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrDbNodeStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrDomain")
    def attr_domain(self) -> builtins.str:
        '''The domain name for the Autonomous VM cluster.

        :cloudformationAttribute: Domain
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDomain"))

    @builtins.property
    @jsii.member(jsii_name="attrExadataStorageInTBsLowestScaledValue")
    def attr_exadata_storage_in_t_bs_lowest_scaled_value(
        self,
    ) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The minimum value to which you can scale down the Exadata storage, in TB.

        :cloudformationAttribute: ExadataStorageInTBsLowestScaledValue
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrExadataStorageInTBsLowestScaledValue"))

    @builtins.property
    @jsii.member(jsii_name="attrHostname")
    def attr_hostname(self) -> builtins.str:
        '''The hostname for the Autonomous VM cluster.

        :cloudformationAttribute: Hostname
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrHostname"))

    @builtins.property
    @jsii.member(jsii_name="attrMaxAcdsLowestScaledValue")
    def attr_max_acds_lowest_scaled_value(self) -> jsii.Number:
        '''The minimum value to which you can scale down the maximum number of Autonomous CDBs.

        :cloudformationAttribute: MaxAcdsLowestScaledValue
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMaxAcdsLowestScaledValue"))

    @builtins.property
    @jsii.member(jsii_name="attrMemorySizeInGBs")
    def attr_memory_size_in_g_bs(self) -> jsii.Number:
        '''The total amount of memory allocated to the Autonomous VM cluster, in gigabytes (GB).

        :cloudformationAttribute: MemorySizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMemorySizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrNodeCount")
    def attr_node_count(self) -> jsii.Number:
        '''The number of database server nodes in the Autonomous VM cluster.

        :cloudformationAttribute: NodeCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrNodeCount"))

    @builtins.property
    @jsii.member(jsii_name="attrNonProvisionableAutonomousContainerDatabases")
    def attr_non_provisionable_autonomous_container_databases(self) -> jsii.Number:
        '''The number of Autonomous CDBs that can't be provisioned because of resource constraints.

        :cloudformationAttribute: NonProvisionableAutonomousContainerDatabases
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrNonProvisionableAutonomousContainerDatabases"))

    @builtins.property
    @jsii.member(jsii_name="attrOcid")
    def attr_ocid(self) -> builtins.str:
        '''The Oracle Cloud Identifier (OCID) of the Autonomous VM cluster.

        :cloudformationAttribute: Ocid
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOcid"))

    @builtins.property
    @jsii.member(jsii_name="attrOciResourceAnchorName")
    def attr_oci_resource_anchor_name(self) -> builtins.str:
        '''The name of the OCI resource anchor associated with this Autonomous VM cluster.

        :cloudformationAttribute: OciResourceAnchorName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciResourceAnchorName"))

    @builtins.property
    @jsii.member(jsii_name="attrOciUrl")
    def attr_oci_url(self) -> builtins.str:
        '''The URL for accessing the OCI console page for this Autonomous VM cluster.

        :cloudformationAttribute: OciUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrProvisionableAutonomousContainerDatabases")
    def attr_provisionable_autonomous_container_databases(self) -> jsii.Number:
        '''The number of Autonomous CDBs that can be provisioned in the Autonomous VM cluster.

        :cloudformationAttribute: ProvisionableAutonomousContainerDatabases
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrProvisionableAutonomousContainerDatabases"))

    @builtins.property
    @jsii.member(jsii_name="attrProvisionedAutonomousContainerDatabases")
    def attr_provisioned_autonomous_container_databases(self) -> jsii.Number:
        '''The number of Autonomous CDBs currently provisioned in the Autonomous VM cluster.

        :cloudformationAttribute: ProvisionedAutonomousContainerDatabases
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrProvisionedAutonomousContainerDatabases"))

    @builtins.property
    @jsii.member(jsii_name="attrProvisionedCpus")
    def attr_provisioned_cpus(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The number of CPU cores currently provisioned in the Autonomous VM cluster.

        :cloudformationAttribute: ProvisionedCpus
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrProvisionedCpus"))

    @builtins.property
    @jsii.member(jsii_name="attrReclaimableCpus")
    def attr_reclaimable_cpus(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The number of CPU cores that can be reclaimed from terminated or scaled-down Autonomous Databases.

        :cloudformationAttribute: ReclaimableCpus
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrReclaimableCpus"))

    @builtins.property
    @jsii.member(jsii_name="attrReservedCpus")
    def attr_reserved_cpus(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The number of CPU cores reserved for system operations and redundancy.

        :cloudformationAttribute: ReservedCpus
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrReservedCpus"))

    @builtins.property
    @jsii.member(jsii_name="attrShape")
    def attr_shape(self) -> builtins.str:
        '''The shape of the Exadata infrastructure for the Autonomous VM cluster.

        :cloudformationAttribute: Shape
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrShape"))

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
    @jsii.member(jsii_name="cloudAutonomousVmClusterRef")
    def cloud_autonomous_vm_cluster_ref(
        self,
    ) -> "_aws_odb_a2fc65b3.CloudAutonomousVmClusterReference":
        '''A reference to a CloudAutonomousVmCluster resource.'''
        return typing.cast("_aws_odb_a2fc65b3.CloudAutonomousVmClusterReference", jsii.get(self, "cloudAutonomousVmClusterRef"))

    @builtins.property
    @jsii.member(jsii_name="autonomousDataStorageSizeInTBs")
    def autonomous_data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "autonomousDataStorageSizeInTBs"))

    @autonomous_data_storage_size_in_t_bs.setter
    def autonomous_data_storage_size_in_t_bs(
        self,
        value: typing.Optional[jsii.Number],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__40074e4af0815e5d10dc283d57884238e94d4495641eabd516fb0756ea7c3470)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "autonomousDataStorageSizeInTBs", value)

    @builtins.property
    @jsii.member(jsii_name="cloudExadataInfrastructureId")
    def cloud_exadata_infrastructure_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "cloudExadataInfrastructureId"))

    @cloud_exadata_infrastructure_id.setter
    def cloud_exadata_infrastructure_id(
        self,
        value: typing.Optional[builtins.str],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f5301a4ddecbbb56f2a61e1dc19ab1b23bbb1871188111de8c469ba85ec8831c)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "cloudExadataInfrastructureId", value)

    @builtins.property
    @jsii.member(jsii_name="cpuCoreCountPerNode")
    def cpu_core_count_per_node(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores enabled per node in the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "cpuCoreCountPerNode"))

    @cpu_core_count_per_node.setter
    def cpu_core_count_per_node(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5d5db84de12cdb3e5fabc3ed93ef628c9b5d3c1442b857b2ed5613f1ae8ee8d8)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "cpuCoreCountPerNode", value)

    @builtins.property
    @jsii.member(jsii_name="dbServers")
    def db_servers(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The list of database servers associated with the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "dbServers"))

    @db_servers.setter
    def db_servers(self, value: typing.Optional[typing.List[builtins.str]]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3920feef52a9977e900bf54bab82c28ef41365e37516fc5e8e6a08317645e7bb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbServers", value)

    @builtins.property
    @jsii.member(jsii_name="description")
    def description(self) -> typing.Optional[builtins.str]:
        '''The user-provided description of the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "description"))

    @description.setter
    def description(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__376a9ebe12aa174628e81620a3eb8d3f7a5903598d84242a38a6521b11c10c8d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "description", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The display name of the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__75d262c2ba8661c4d2d20abe159b3efce30fa2a6854ff6d4d27b98c116630ce7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="iamRoles")
    def iam_roles(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.IamRoleProperty"]]]]:
        '''The AWS Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.IamRoleProperty"]]]], jsii.get(self, "iamRoles"))

    @iam_roles.setter
    def iam_roles(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.IamRoleProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__105257ef44474dd5c7bb2e24057c1aa2109abc7bcfe92a2155def87abce5a367)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "iamRoles", value)

    @builtins.property
    @jsii.member(jsii_name="isMtlsEnabledVmCluster")
    def is_mtls_enabled_vm_cluster(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isMtlsEnabledVmCluster"))

    @is_mtls_enabled_vm_cluster.setter
    def is_mtls_enabled_vm_cluster(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b71c28f08596e3a8e06bf9ac61f202a72d06b5f6a93ae96a6cd988fa2c8b3457)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isMtlsEnabledVmCluster", value)

    @builtins.property
    @jsii.member(jsii_name="licenseModel")
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model that applies to the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "licenseModel"))

    @license_model.setter
    def license_model(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__429e238c2071c653da37b075f2da161573e5972cfc94448900389409da574e63)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "licenseModel", value)

    @builtins.property
    @jsii.member(jsii_name="maintenanceWindow")
    def maintenance_window(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.MaintenanceWindowProperty"]]:
        '''The scheduling details for the maintenance window.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.MaintenanceWindowProperty"]], jsii.get(self, "maintenanceWindow"))

    @maintenance_window.setter
    def maintenance_window(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.MaintenanceWindowProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9893af2fa0c239ed09a25053b836f4c53aa964e484761b3656bf3f69ee2f20aa)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "maintenanceWindow", value)

    @builtins.property
    @jsii.member(jsii_name="memoryPerOracleComputeUnitInGBs")
    def memory_per_oracle_compute_unit_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of memory allocated per Oracle Compute Unit, in GB.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "memoryPerOracleComputeUnitInGBs"))

    @memory_per_oracle_compute_unit_in_g_bs.setter
    def memory_per_oracle_compute_unit_in_g_bs(
        self,
        value: typing.Optional[jsii.Number],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bd777a3c3d03d11ff6d441f65051a7d1dcba1c191c5da7776d901c5b9765eb42)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "memoryPerOracleComputeUnitInGBs", value)

    @builtins.property
    @jsii.member(jsii_name="odbNetworkId")
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network associated with this Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "odbNetworkId"))

    @odb_network_id.setter
    def odb_network_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d834f35ba34f357c207777de5cc71d5a4ff7f1fc34d7d2258c384cf3f2fe69ea)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "odbNetworkId", value)

    @builtins.property
    @jsii.member(jsii_name="scanListenerPortNonTls")
    def scan_listener_port_non_tls(self) -> typing.Optional[jsii.Number]:
        '''The SCAN listener port for non-TLS (TCP) protocol.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "scanListenerPortNonTls"))

    @scan_listener_port_non_tls.setter
    def scan_listener_port_non_tls(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__dd9cf4eca6ac7c9c9481d6618538bfd5cfd343c9c4dee27e927e579919f0ee93)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "scanListenerPortNonTls", value)

    @builtins.property
    @jsii.member(jsii_name="scanListenerPortTls")
    def scan_listener_port_tls(self) -> typing.Optional[jsii.Number]:
        '''The SCAN listener port for TLS (TCP) protocol.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "scanListenerPortTls"))

    @scan_listener_port_tls.setter
    def scan_listener_port_tls(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6a7c3ab9bede20a7946889e0e134a092708444b390ea3a2deaafb7e86de212cb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "scanListenerPortTls", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Autonomous Vm Cluster.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4c0f9eb455c371aedd7a5d89d20d74ae053b5c2fbe1fd8e6614a484ac7e8c9a1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="timeZone")
    def time_zone(self) -> typing.Optional[builtins.str]:
        '''The time zone of the Autonomous VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "timeZone"))

    @time_zone.setter
    def time_zone(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8343f27429e0f5eae088fa7811047979c32cb60a08a24cfaa30bd3ccb47ed883)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "timeZone", value)

    @builtins.property
    @jsii.member(jsii_name="totalContainerDatabases")
    def total_container_databases(self) -> typing.Optional[jsii.Number]:
        '''The total number of Autonomous Container Databases that can be created with the allocated local storage.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "totalContainerDatabases"))

    @total_container_databases.setter
    def total_container_databases(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7f4f14ad61521ea763f91422ba382ad5682e9530d8b2883c57ade0003139ff56)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "totalContainerDatabases", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudAutonomousVmCluster.IamRoleProperty",
        jsii_struct_bases=[],
        name_mapping={
            "aws_integration": "awsIntegration",
            "iam_role_arn": "iamRoleArn",
            "status": "status",
        },
    )
    class IamRoleProperty:
        def __init__(
            self,
            *,
            aws_integration: typing.Optional[builtins.str] = None,
            iam_role_arn: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An AWS Identity and Access Management (IAM) service role associated with the Autonomous VM cluster.

            :param aws_integration: The AWS integration configuration settings for the AWS Identity and Access Management (IAM) service role.
            :param iam_role_arn: The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) service role.
            :param status: The current status of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-iamrole.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                iam_role_property = odb.CfnCloudAutonomousVmCluster.IamRoleProperty(
                    aws_integration="awsIntegration",
                    iam_role_arn="iamRoleArn",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__886b68400d89131ff223d65666709636b3deb438b3925bc4e692acc8123b05f8)
                check_type(argname="argument aws_integration", value=aws_integration, expected_type=type_hints["aws_integration"])
                check_type(argname="argument iam_role_arn", value=iam_role_arn, expected_type=type_hints["iam_role_arn"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if aws_integration is not None:
                self._values["aws_integration"] = aws_integration
            if iam_role_arn is not None:
                self._values["iam_role_arn"] = iam_role_arn
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def aws_integration(self) -> typing.Optional[builtins.str]:
            '''The AWS integration configuration settings for the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-iamrole.html#cfn-odb-cloudautonomousvmcluster-iamrole-awsintegration
            '''
            result = self._values.get("aws_integration")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def iam_role_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-iamrole.html#cfn-odb-cloudautonomousvmcluster-iamrole-iamrolearn
            '''
            result = self._values.get("iam_role_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The current status of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-iamrole.html#cfn-odb-cloudautonomousvmcluster-iamrole-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IamRoleProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudAutonomousVmCluster.MaintenanceWindowProperty",
        jsii_struct_bases=[],
        name_mapping={
            "days_of_week": "daysOfWeek",
            "hours_of_day": "hoursOfDay",
            "lead_time_in_weeks": "leadTimeInWeeks",
            "months": "months",
            "preference": "preference",
            "weeks_of_month": "weeksOfMonth",
        },
    )
    class MaintenanceWindowProperty:
        def __init__(
            self,
            *,
            days_of_week: typing.Optional[typing.Sequence[builtins.str]] = None,
            hours_of_day: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
            lead_time_in_weeks: typing.Optional[jsii.Number] = None,
            months: typing.Optional[typing.Sequence[builtins.str]] = None,
            preference: typing.Optional[builtins.str] = None,
            weeks_of_month: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
        ) -> None:
            '''The scheduling details for the maintenance window.

            Patching and system updates take place during the maintenance window.

            :param days_of_week: The days of the week when maintenance can be performed.
            :param hours_of_day: The hours of the day when maintenance can be performed.
            :param lead_time_in_weeks: The lead time in weeks before the maintenance window.
            :param months: The months when maintenance can be performed.
            :param preference: The preference for the maintenance window scheduling.
            :param weeks_of_month: The weeks of the month when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                maintenance_window_property = odb.CfnCloudAutonomousVmCluster.MaintenanceWindowProperty(
                    days_of_week=["daysOfWeek"],
                    hours_of_day=[123],
                    lead_time_in_weeks=123,
                    months=["months"],
                    preference="preference",
                    weeks_of_month=[123]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__bec420fa64b103170ca1fde88b7f5526381889811659e8a32ae9356eed292838)
                check_type(argname="argument days_of_week", value=days_of_week, expected_type=type_hints["days_of_week"])
                check_type(argname="argument hours_of_day", value=hours_of_day, expected_type=type_hints["hours_of_day"])
                check_type(argname="argument lead_time_in_weeks", value=lead_time_in_weeks, expected_type=type_hints["lead_time_in_weeks"])
                check_type(argname="argument months", value=months, expected_type=type_hints["months"])
                check_type(argname="argument preference", value=preference, expected_type=type_hints["preference"])
                check_type(argname="argument weeks_of_month", value=weeks_of_month, expected_type=type_hints["weeks_of_month"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if days_of_week is not None:
                self._values["days_of_week"] = days_of_week
            if hours_of_day is not None:
                self._values["hours_of_day"] = hours_of_day
            if lead_time_in_weeks is not None:
                self._values["lead_time_in_weeks"] = lead_time_in_weeks
            if months is not None:
                self._values["months"] = months
            if preference is not None:
                self._values["preference"] = preference
            if weeks_of_month is not None:
                self._values["weeks_of_month"] = weeks_of_month

        @builtins.property
        def days_of_week(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The days of the week when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-daysofweek
            '''
            result = self._values.get("days_of_week")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def hours_of_day(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The hours of the day when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-hoursofday
            '''
            result = self._values.get("hours_of_day")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        @builtins.property
        def lead_time_in_weeks(self) -> typing.Optional[jsii.Number]:
            '''The lead time in weeks before the maintenance window.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-leadtimeinweeks
            '''
            result = self._values.get("lead_time_in_weeks")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def months(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The months when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-months
            '''
            result = self._values.get("months")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def preference(self) -> typing.Optional[builtins.str]:
            '''The preference for the maintenance window scheduling.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-preference
            '''
            result = self._values.get("preference")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def weeks_of_month(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The weeks of the month when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudautonomousvmcluster-maintenancewindow.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow-weeksofmonth
            '''
            result = self._values.get("weeks_of_month")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MaintenanceWindowProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudAutonomousVmClusterProps",
    jsii_struct_bases=[],
    name_mapping={
        "autonomous_data_storage_size_in_t_bs": "autonomousDataStorageSizeInTBs",
        "cloud_exadata_infrastructure_id": "cloudExadataInfrastructureId",
        "cpu_core_count_per_node": "cpuCoreCountPerNode",
        "db_servers": "dbServers",
        "description": "description",
        "display_name": "displayName",
        "iam_roles": "iamRoles",
        "is_mtls_enabled_vm_cluster": "isMtlsEnabledVmCluster",
        "license_model": "licenseModel",
        "maintenance_window": "maintenanceWindow",
        "memory_per_oracle_compute_unit_in_g_bs": "memoryPerOracleComputeUnitInGBs",
        "odb_network_id": "odbNetworkId",
        "scan_listener_port_non_tls": "scanListenerPortNonTls",
        "scan_listener_port_tls": "scanListenerPortTls",
        "tags": "tags",
        "time_zone": "timeZone",
        "total_container_databases": "totalContainerDatabases",
    },
)
class CfnCloudAutonomousVmClusterProps:
    def __init__(
        self,
        *,
        autonomous_data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
        cpu_core_count_per_node: typing.Optional[jsii.Number] = None,
        db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
        description: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        iam_roles: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudAutonomousVmCluster.IamRoleProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        is_mtls_enabled_vm_cluster: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        maintenance_window: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudAutonomousVmCluster.MaintenanceWindowProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        memory_per_oracle_compute_unit_in_g_bs: typing.Optional[jsii.Number] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        scan_listener_port_non_tls: typing.Optional[jsii.Number] = None,
        scan_listener_port_tls: typing.Optional[jsii.Number] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        time_zone: typing.Optional[builtins.str] = None,
        total_container_databases: typing.Optional[jsii.Number] = None,
    ) -> None:
        '''Properties for defining a ``CfnCloudAutonomousVmCluster``.

        :param autonomous_data_storage_size_in_t_bs: The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB. Required when creating an Autonomous VM cluster.
        :param cloud_exadata_infrastructure_id: The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param cpu_core_count_per_node: The number of CPU cores enabled per node in the Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param db_servers: The list of database servers associated with the Autonomous VM cluster.
        :param description: The user-provided description of the Autonomous VM cluster.
        :param display_name: The display name of the Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param iam_roles: The AWS Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster.
        :param is_mtls_enabled_vm_cluster: Specifies whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster.
        :param license_model: The Oracle license model that applies to the Autonomous VM cluster. Valid values are ``LICENSE_INCLUDED`` or ``BRING_YOUR_OWN_LICENSE`` .
        :param maintenance_window: The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.
        :param memory_per_oracle_compute_unit_in_g_bs: The amount of memory allocated per Oracle Compute Unit, in GB. Required when creating an Autonomous VM cluster.
        :param odb_network_id: The unique identifier of the ODB network associated with this Autonomous VM cluster. Required when creating an Autonomous VM cluster.
        :param scan_listener_port_non_tls: The SCAN listener port for non-TLS (TCP) protocol. The default is 1521.
        :param scan_listener_port_tls: The SCAN listener port for TLS (TCP) protocol. The default is 2484.
        :param tags: Tags to assign to the Autonomous Vm Cluster.
        :param time_zone: The time zone of the Autonomous VM cluster.
        :param total_container_databases: The total number of Autonomous Container Databases that can be created with the allocated local storage. Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_cloud_autonomous_vm_cluster_props = odb.CfnCloudAutonomousVmClusterProps(
                autonomous_data_storage_size_in_t_bs=123,
                cloud_exadata_infrastructure_id="cloudExadataInfrastructureId",
                cpu_core_count_per_node=123,
                db_servers=["dbServers"],
                description="description",
                display_name="displayName",
                iam_roles=[odb.CfnCloudAutonomousVmCluster.IamRoleProperty(
                    aws_integration="awsIntegration",
                    iam_role_arn="iamRoleArn",
                    status="status"
                )],
                is_mtls_enabled_vm_cluster=False,
                license_model="licenseModel",
                maintenance_window=odb.CfnCloudAutonomousVmCluster.MaintenanceWindowProperty(
                    days_of_week=["daysOfWeek"],
                    hours_of_day=[123],
                    lead_time_in_weeks=123,
                    months=["months"],
                    preference="preference",
                    weeks_of_month=[123]
                ),
                memory_per_oracle_compute_unit_in_g_bs=123,
                odb_network_id="odbNetworkId",
                scan_listener_port_non_tls=123,
                scan_listener_port_tls=123,
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                time_zone="timeZone",
                total_container_databases=123
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__221a7c6782ef0d7603f8cd9a8a17d1bbaad9d65511e49e607ac274b8a007d48b)
            check_type(argname="argument autonomous_data_storage_size_in_t_bs", value=autonomous_data_storage_size_in_t_bs, expected_type=type_hints["autonomous_data_storage_size_in_t_bs"])
            check_type(argname="argument cloud_exadata_infrastructure_id", value=cloud_exadata_infrastructure_id, expected_type=type_hints["cloud_exadata_infrastructure_id"])
            check_type(argname="argument cpu_core_count_per_node", value=cpu_core_count_per_node, expected_type=type_hints["cpu_core_count_per_node"])
            check_type(argname="argument db_servers", value=db_servers, expected_type=type_hints["db_servers"])
            check_type(argname="argument description", value=description, expected_type=type_hints["description"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument iam_roles", value=iam_roles, expected_type=type_hints["iam_roles"])
            check_type(argname="argument is_mtls_enabled_vm_cluster", value=is_mtls_enabled_vm_cluster, expected_type=type_hints["is_mtls_enabled_vm_cluster"])
            check_type(argname="argument license_model", value=license_model, expected_type=type_hints["license_model"])
            check_type(argname="argument maintenance_window", value=maintenance_window, expected_type=type_hints["maintenance_window"])
            check_type(argname="argument memory_per_oracle_compute_unit_in_g_bs", value=memory_per_oracle_compute_unit_in_g_bs, expected_type=type_hints["memory_per_oracle_compute_unit_in_g_bs"])
            check_type(argname="argument odb_network_id", value=odb_network_id, expected_type=type_hints["odb_network_id"])
            check_type(argname="argument scan_listener_port_non_tls", value=scan_listener_port_non_tls, expected_type=type_hints["scan_listener_port_non_tls"])
            check_type(argname="argument scan_listener_port_tls", value=scan_listener_port_tls, expected_type=type_hints["scan_listener_port_tls"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument time_zone", value=time_zone, expected_type=type_hints["time_zone"])
            check_type(argname="argument total_container_databases", value=total_container_databases, expected_type=type_hints["total_container_databases"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if autonomous_data_storage_size_in_t_bs is not None:
            self._values["autonomous_data_storage_size_in_t_bs"] = autonomous_data_storage_size_in_t_bs
        if cloud_exadata_infrastructure_id is not None:
            self._values["cloud_exadata_infrastructure_id"] = cloud_exadata_infrastructure_id
        if cpu_core_count_per_node is not None:
            self._values["cpu_core_count_per_node"] = cpu_core_count_per_node
        if db_servers is not None:
            self._values["db_servers"] = db_servers
        if description is not None:
            self._values["description"] = description
        if display_name is not None:
            self._values["display_name"] = display_name
        if iam_roles is not None:
            self._values["iam_roles"] = iam_roles
        if is_mtls_enabled_vm_cluster is not None:
            self._values["is_mtls_enabled_vm_cluster"] = is_mtls_enabled_vm_cluster
        if license_model is not None:
            self._values["license_model"] = license_model
        if maintenance_window is not None:
            self._values["maintenance_window"] = maintenance_window
        if memory_per_oracle_compute_unit_in_g_bs is not None:
            self._values["memory_per_oracle_compute_unit_in_g_bs"] = memory_per_oracle_compute_unit_in_g_bs
        if odb_network_id is not None:
            self._values["odb_network_id"] = odb_network_id
        if scan_listener_port_non_tls is not None:
            self._values["scan_listener_port_non_tls"] = scan_listener_port_non_tls
        if scan_listener_port_tls is not None:
            self._values["scan_listener_port_tls"] = scan_listener_port_tls
        if tags is not None:
            self._values["tags"] = tags
        if time_zone is not None:
            self._values["time_zone"] = time_zone
        if total_container_databases is not None:
            self._values["total_container_databases"] = total_container_databases

    @builtins.property
    def autonomous_data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-autonomousdatastoragesizeintbs
        '''
        result = self._values.get("autonomous_data_storage_size_in_t_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def cloud_exadata_infrastructure_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-cloudexadatainfrastructureid
        '''
        result = self._values.get("cloud_exadata_infrastructure_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def cpu_core_count_per_node(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores enabled per node in the Autonomous VM cluster.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-cpucorecountpernode
        '''
        result = self._values.get("cpu_core_count_per_node")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def db_servers(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The list of database servers associated with the Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-dbservers
        '''
        result = self._values.get("db_servers")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def description(self) -> typing.Optional[builtins.str]:
        '''The user-provided description of the Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-description
        '''
        result = self._values.get("description")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The display name of the Autonomous VM cluster.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def iam_roles(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.IamRoleProperty"]]]]:
        '''The AWS Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-iamroles
        '''
        result = self._values.get("iam_roles")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.IamRoleProperty"]]]], result)

    @builtins.property
    def is_mtls_enabled_vm_cluster(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-ismtlsenabledvmcluster
        '''
        result = self._values.get("is_mtls_enabled_vm_cluster")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model that applies to the Autonomous VM cluster.

        Valid values are ``LICENSE_INCLUDED`` or ``BRING_YOUR_OWN_LICENSE`` .

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-licensemodel
        '''
        result = self._values.get("license_model")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def maintenance_window(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.MaintenanceWindowProperty"]]:
        '''The scheduling details for the maintenance window.

        Patching and system updates take place during the maintenance window.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-maintenancewindow
        '''
        result = self._values.get("maintenance_window")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudAutonomousVmCluster.MaintenanceWindowProperty"]], result)

    @builtins.property
    def memory_per_oracle_compute_unit_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of memory allocated per Oracle Compute Unit, in GB.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-memoryperoraclecomputeunitingbs
        '''
        result = self._values.get("memory_per_oracle_compute_unit_in_g_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network associated with this Autonomous VM cluster.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-odbnetworkid
        '''
        result = self._values.get("odb_network_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def scan_listener_port_non_tls(self) -> typing.Optional[jsii.Number]:
        '''The SCAN listener port for non-TLS (TCP) protocol.

        The default is 1521.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-scanlistenerportnontls
        '''
        result = self._values.get("scan_listener_port_non_tls")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def scan_listener_port_tls(self) -> typing.Optional[jsii.Number]:
        '''The SCAN listener port for TLS (TCP) protocol.

        The default is 2484.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-scanlistenerporttls
        '''
        result = self._values.get("scan_listener_port_tls")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Autonomous Vm Cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def time_zone(self) -> typing.Optional[builtins.str]:
        '''The time zone of the Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-timezone
        '''
        result = self._values.get("time_zone")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def total_container_databases(self) -> typing.Optional[jsii.Number]:
        '''The total number of Autonomous Container Databases that can be created with the allocated local storage.

        Required when creating an Autonomous VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudautonomousvmcluster.html#cfn-odb-cloudautonomousvmcluster-totalcontainerdatabases
        '''
        result = self._values.get("total_container_databases")
        return typing.cast(typing.Optional[jsii.Number], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCloudAutonomousVmClusterProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.ICloudExadataInfrastructureRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCloudExadataInfrastructure(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudExadataInfrastructure",
):
    '''The ``AWS::ODB::CloudExadataInfrastructure`` resource creates an Exadata infrastructure.

    An Exadata infrastructure provides the underlying compute and storage resources for Oracle Database workloads.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html
    :cloudformationResource: AWS::ODB::CloudExadataInfrastructure
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_cloud_exadata_infrastructure = odb.CfnCloudExadataInfrastructure(self, "MyCfnCloudExadataInfrastructure",
            availability_zone="availabilityZone",
            availability_zone_id="availabilityZoneId",
            compute_count=123,
            customer_contacts_to_send_to_oci=[odb.CfnCloudExadataInfrastructure.CustomerContactProperty(
                email="email"
            )],
            database_server_type="databaseServerType",
            display_name="displayName",
            maintenance_window=odb.CfnCloudExadataInfrastructure.MaintenanceWindowProperty(
                custom_action_timeout_in_mins=123,
                days_of_week=["daysOfWeek"],
                hours_of_day=[123],
                is_custom_action_timeout_enabled=False,
                lead_time_in_weeks=123,
                months=["months"],
                patching_mode="patchingMode",
                preference="preference",
                weeks_of_month=[123]
            ),
            shape="shape",
            storage_count=123,
            storage_server_type="storageServerType",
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
        availability_zone: typing.Optional[builtins.str] = None,
        availability_zone_id: typing.Optional[builtins.str] = None,
        compute_count: typing.Optional[jsii.Number] = None,
        customer_contacts_to_send_to_oci: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudExadataInfrastructure.CustomerContactProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        database_server_type: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        maintenance_window: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudExadataInfrastructure.MaintenanceWindowProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        shape: typing.Optional[builtins.str] = None,
        storage_count: typing.Optional[jsii.Number] = None,
        storage_server_type: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::CloudExadataInfrastructure``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param availability_zone: The name of the Availability Zone (AZ) where the Exadata infrastructure is located. Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.
        :param availability_zone_id: The AZ ID of the AZ where the Exadata infrastructure is located. Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.
        :param compute_count: The number of database servers for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param customer_contacts_to_send_to_oci: The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure.
        :param database_server_type: The database server model type of the Exadata infrastructure. For the list of valid model names, use the ``ListDbSystemShapes`` operation.
        :param display_name: The user-friendly name for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param maintenance_window: The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.
        :param shape: The model name of the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param storage_count: The number of storage servers that are activated for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param storage_server_type: The storage server model type of the Exadata infrastructure. For the list of valid model names, use the ``ListDbSystemShapes`` operation.
        :param tags: Tags to assign to the Exadata Infrastructure.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fd782f736e7ad827f171e15d160c54071c1fbef5443d136721533cbfdcdb7012)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCloudExadataInfrastructureProps(
            availability_zone=availability_zone,
            availability_zone_id=availability_zone_id,
            compute_count=compute_count,
            customer_contacts_to_send_to_oci=customer_contacts_to_send_to_oci,
            database_server_type=database_server_type,
            display_name=display_name,
            maintenance_window=maintenance_window,
            shape=shape,
            storage_count=storage_count,
            storage_server_type=storage_server_type,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCloudExadataInfrastructure")
    @builtins.classmethod
    def arn_for_cloud_exadata_infrastructure(
        cls,
        resource: "_aws_odb_a2fc65b3.ICloudExadataInfrastructureRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a9e784e2b60bf0ded6072c21a14696c9c37eb9b5ed869eb536dd419a555a8a4d)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCloudExadataInfrastructure", [resource]))

    @jsii.member(jsii_name="isCfnCloudExadataInfrastructure")
    @builtins.classmethod
    def is_cfn_cloud_exadata_infrastructure(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCloudExadataInfrastructure.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__203e17020262a387118e5a38d00675252617b126cf10586488f0a6cd1f562aea)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCloudExadataInfrastructure", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4f2b53aab94ecf4f8defcc0e14b676f19557d80b7dd0f9ff46a17b7649889a87)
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
            type_hints = cached_type_hints(_typecheckingstub__30c5d730c06a06b60c97eec0e4a7fec63bac2317a2c033784ea9da48cda003b4)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrActivatedStorageCount")
    def attr_activated_storage_count(self) -> jsii.Number:
        '''The number of storage servers requested for the Exadata infrastructure.

        :cloudformationAttribute: ActivatedStorageCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrActivatedStorageCount"))

    @builtins.property
    @jsii.member(jsii_name="attrAdditionalStorageCount")
    def attr_additional_storage_count(self) -> jsii.Number:
        '''The number of storage servers requested for the Exadata infrastructure.

        :cloudformationAttribute: AdditionalStorageCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrAdditionalStorageCount"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailableStorageSizeInGBs")
    def attr_available_storage_size_in_g_bs(self) -> jsii.Number:
        '''The amount of available storage, in gigabytes (GB), for the Exadata infrastructure.

        :cloudformationAttribute: AvailableStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrAvailableStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudExadataInfrastructureArn")
    def attr_cloud_exadata_infrastructure_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) for the Exadata infrastructure.

        :cloudformationAttribute: CloudExadataInfrastructureArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudExadataInfrastructureArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudExadataInfrastructureId")
    def attr_cloud_exadata_infrastructure_id(self) -> builtins.str:
        '''The unique identifier for the Exadata infrastructure.

        :cloudformationAttribute: CloudExadataInfrastructureId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudExadataInfrastructureId"))

    @builtins.property
    @jsii.member(jsii_name="attrComputeModel")
    def attr_compute_model(self) -> builtins.str:
        '''The OCI model compute model used when you create or clone an instance: ECPU or OCPU.

        An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled.

        :cloudformationAttribute: ComputeModel
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrComputeModel"))

    @builtins.property
    @jsii.member(jsii_name="attrCpuCount")
    def attr_cpu_count(self) -> jsii.Number:
        '''The total number of CPU cores that are allocated to the Exadata infrastructure.

        :cloudformationAttribute: CpuCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrCpuCount"))

    @builtins.property
    @jsii.member(jsii_name="attrDataStorageSizeInTBs")
    def attr_data_storage_size_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The size of the Exadata infrastructure's data disk group, in terabytes (TB).

        :cloudformationAttribute: DataStorageSizeInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrDataStorageSizeInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrDbNodeStorageSizeInGBs")
    def attr_db_node_storage_size_in_g_bs(self) -> jsii.Number:
        '''The size of the Exadata infrastructure's local node storage, in gigabytes (GB).

        :cloudformationAttribute: DbNodeStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrDbNodeStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrDbServerIds")
    def attr_db_server_ids(self) -> typing.List[builtins.str]:
        '''The list of database server identifiers for the Exadata infrastructure.

        :cloudformationAttribute: DbServerIds
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrDbServerIds"))

    @builtins.property
    @jsii.member(jsii_name="attrDbServerVersion")
    def attr_db_server_version(self) -> builtins.str:
        '''The software version of the database servers (dom0) in the Exadata infrastructure.

        :cloudformationAttribute: DbServerVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDbServerVersion"))

    @builtins.property
    @jsii.member(jsii_name="attrMaxCpuCount")
    def attr_max_cpu_count(self) -> jsii.Number:
        '''The total number of CPU cores available on the Exadata infrastructure.

        :cloudformationAttribute: MaxCpuCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMaxCpuCount"))

    @builtins.property
    @jsii.member(jsii_name="attrMaxDataStorageInTBs")
    def attr_max_data_storage_in_t_bs(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The total amount of data disk group storage, in terabytes (TB), that's available on the Exadata infrastructure.

        :cloudformationAttribute: MaxDataStorageInTBs
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrMaxDataStorageInTBs"))

    @builtins.property
    @jsii.member(jsii_name="attrMaxDbNodeStorageSizeInGBs")
    def attr_max_db_node_storage_size_in_g_bs(self) -> jsii.Number:
        '''The total amount of local node storage, in gigabytes (GB), that's available on the Exadata infrastructure.

        :cloudformationAttribute: MaxDbNodeStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMaxDbNodeStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrMaxMemoryInGBs")
    def attr_max_memory_in_g_bs(self) -> jsii.Number:
        '''The total amount of memory, in gigabytes (GB), that's available on the Exadata infrastructure.

        :cloudformationAttribute: MaxMemoryInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMaxMemoryInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrMemorySizeInGBs")
    def attr_memory_size_in_g_bs(self) -> jsii.Number:
        '''The amount of memory, in gigabytes (GB), that's allocated on the Exadata infrastructure.

        :cloudformationAttribute: MemorySizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrMemorySizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrOcid")
    def attr_ocid(self) -> builtins.str:
        '''The OCID of the Exadata infrastructure.

        :cloudformationAttribute: Ocid
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOcid"))

    @builtins.property
    @jsii.member(jsii_name="attrOciResourceAnchorName")
    def attr_oci_resource_anchor_name(self) -> builtins.str:
        '''The name of the OCI resource anchor for the Exadata infrastructure.

        :cloudformationAttribute: OciResourceAnchorName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciResourceAnchorName"))

    @builtins.property
    @jsii.member(jsii_name="attrOciUrl")
    def attr_oci_url(self) -> builtins.str:
        '''The HTTPS link to the Exadata infrastructure in OCI.

        :cloudformationAttribute: OciUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrStorageServerVersion")
    def attr_storage_server_version(self) -> builtins.str:
        '''The software version of the storage servers on the Exadata infrastructure.

        :cloudformationAttribute: StorageServerVersion
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStorageServerVersion"))

    @builtins.property
    @jsii.member(jsii_name="attrTotalStorageSizeInGBs")
    def attr_total_storage_size_in_g_bs(self) -> jsii.Number:
        '''The total amount of storage, in gigabytes (GB), on the the Exadata infrastructure.

        :cloudformationAttribute: TotalStorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrTotalStorageSizeInGBs"))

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
    @jsii.member(jsii_name="cloudExadataInfrastructureRef")
    def cloud_exadata_infrastructure_ref(
        self,
    ) -> "_aws_odb_a2fc65b3.CloudExadataInfrastructureReference":
        '''A reference to a CloudExadataInfrastructure resource.'''
        return typing.cast("_aws_odb_a2fc65b3.CloudExadataInfrastructureReference", jsii.get(self, "cloudExadataInfrastructureRef"))

    @builtins.property
    @jsii.member(jsii_name="availabilityZone")
    def availability_zone(self) -> typing.Optional[builtins.str]:
        '''The name of the Availability Zone (AZ) where the Exadata infrastructure is located.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "availabilityZone"))

    @availability_zone.setter
    def availability_zone(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7c16313314e3dc88f64b64a6807c0212a1ebb85e656c09cf7edb0f12490e36f6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "availabilityZone", value)

    @builtins.property
    @jsii.member(jsii_name="availabilityZoneId")
    def availability_zone_id(self) -> typing.Optional[builtins.str]:
        '''The AZ ID of the AZ where the Exadata infrastructure is located.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "availabilityZoneId"))

    @availability_zone_id.setter
    def availability_zone_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2438c10c6661d5ac7195e2cd938683127ead28b38288093164aed692e449d80a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "availabilityZoneId", value)

    @builtins.property
    @jsii.member(jsii_name="computeCount")
    def compute_count(self) -> typing.Optional[jsii.Number]:
        '''The number of database servers for the Exadata infrastructure.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "computeCount"))

    @compute_count.setter
    def compute_count(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ed6c897fe570d07a340273c57b43f97da5d100a17ae8701b161d22cf07674db5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "computeCount", value)

    @builtins.property
    @jsii.member(jsii_name="customerContactsToSendToOci")
    def customer_contacts_to_send_to_oci(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.CustomerContactProperty"]]]]:
        '''The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.CustomerContactProperty"]]]], jsii.get(self, "customerContactsToSendToOci"))

    @customer_contacts_to_send_to_oci.setter
    def customer_contacts_to_send_to_oci(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.CustomerContactProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__564d722d30f571b6b15ec3202d92d33e97da84125c2eabe6a9cebe8d28fed3d6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "customerContactsToSendToOci", value)

    @builtins.property
    @jsii.member(jsii_name="databaseServerType")
    def database_server_type(self) -> typing.Optional[builtins.str]:
        '''The database server model type of the Exadata infrastructure.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "databaseServerType"))

    @database_server_type.setter
    def database_server_type(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e15e2bca6e90c311020132fc94b88d4dd573507aadbba5a8fddfbd5970990a3e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "databaseServerType", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the Exadata infrastructure.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d12c1cc442676c06c38458b560f32148a7562dbf983c5df26ac19ffea7c7ee58)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="maintenanceWindow")
    def maintenance_window(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.MaintenanceWindowProperty"]]:
        '''The scheduling details for the maintenance window.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.MaintenanceWindowProperty"]], jsii.get(self, "maintenanceWindow"))

    @maintenance_window.setter
    def maintenance_window(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.MaintenanceWindowProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1e3bb28409835469386431431fb04ff62da0b9c236f5e4e6de86eaab458aa03d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "maintenanceWindow", value)

    @builtins.property
    @jsii.member(jsii_name="shape")
    def shape(self) -> typing.Optional[builtins.str]:
        '''The model name of the Exadata infrastructure.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "shape"))

    @shape.setter
    def shape(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__044d56c3db02ff4cda6e4851e60243f1c99ed89d6880d3e3d3d95a41f20c78c6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "shape", value)

    @builtins.property
    @jsii.member(jsii_name="storageCount")
    def storage_count(self) -> typing.Optional[jsii.Number]:
        '''The number of storage servers that are activated for the Exadata infrastructure.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "storageCount"))

    @storage_count.setter
    def storage_count(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__27c4cf52db8d984fcff55e5d69a31d9e228dff810356ee3b15020f688804596f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "storageCount", value)

    @builtins.property
    @jsii.member(jsii_name="storageServerType")
    def storage_server_type(self) -> typing.Optional[builtins.str]:
        '''The storage server model type of the Exadata infrastructure.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "storageServerType"))

    @storage_server_type.setter
    def storage_server_type(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0a8454cbe7499d2e89bee927276f8936ca72e6a1ce92f522f2f3a1178753392e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "storageServerType", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Exadata Infrastructure.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9909f2504aae00efa9d8adaf040cb71163078ccb5d88b84ca3af82a80de540b3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudExadataInfrastructure.CustomerContactProperty",
        jsii_struct_bases=[],
        name_mapping={"email": "email"},
    )
    class CustomerContactProperty:
        def __init__(self, *, email: typing.Optional[builtins.str] = None) -> None:
            '''A contact to receive notification from Oracle about maintenance updates for a specific Exadata infrastructure.

            :param email: The email address of the contact.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-customercontact.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                customer_contact_property = odb.CfnCloudExadataInfrastructure.CustomerContactProperty(
                    email="email"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__643c0e64847e961d0058c2280408d7c853e987c242dc2bdfb33b5b65dcc6c0f3)
                check_type(argname="argument email", value=email, expected_type=type_hints["email"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if email is not None:
                self._values["email"] = email

        @builtins.property
        def email(self) -> typing.Optional[builtins.str]:
            '''The email address of the contact.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-customercontact.html#cfn-odb-cloudexadatainfrastructure-customercontact-email
            '''
            result = self._values.get("email")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CustomerContactProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudExadataInfrastructure.MaintenanceWindowProperty",
        jsii_struct_bases=[],
        name_mapping={
            "custom_action_timeout_in_mins": "customActionTimeoutInMins",
            "days_of_week": "daysOfWeek",
            "hours_of_day": "hoursOfDay",
            "is_custom_action_timeout_enabled": "isCustomActionTimeoutEnabled",
            "lead_time_in_weeks": "leadTimeInWeeks",
            "months": "months",
            "patching_mode": "patchingMode",
            "preference": "preference",
            "weeks_of_month": "weeksOfMonth",
        },
    )
    class MaintenanceWindowProperty:
        def __init__(
            self,
            *,
            custom_action_timeout_in_mins: typing.Optional[jsii.Number] = None,
            days_of_week: typing.Optional[typing.Sequence[builtins.str]] = None,
            hours_of_day: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
            is_custom_action_timeout_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            lead_time_in_weeks: typing.Optional[jsii.Number] = None,
            months: typing.Optional[typing.Sequence[builtins.str]] = None,
            patching_mode: typing.Optional[builtins.str] = None,
            preference: typing.Optional[builtins.str] = None,
            weeks_of_month: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[jsii.Number]]] = None,
        ) -> None:
            '''The scheduling details for the maintenance window.

            Patching and system updates take place during the maintenance window.

            :param custom_action_timeout_in_mins: The custom action timeout in minutes for the maintenance window.
            :param days_of_week: The days of the week when maintenance can be performed.
            :param hours_of_day: The hours of the day when maintenance can be performed.
            :param is_custom_action_timeout_enabled: Indicates whether custom action timeout is enabled for the maintenance window.
            :param lead_time_in_weeks: The lead time in weeks before the maintenance window.
            :param months: The months when maintenance can be performed.
            :param patching_mode: The patching mode for the maintenance window.
            :param preference: The preference for the maintenance window scheduling.
            :param weeks_of_month: The weeks of the month when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                maintenance_window_property = odb.CfnCloudExadataInfrastructure.MaintenanceWindowProperty(
                    custom_action_timeout_in_mins=123,
                    days_of_week=["daysOfWeek"],
                    hours_of_day=[123],
                    is_custom_action_timeout_enabled=False,
                    lead_time_in_weeks=123,
                    months=["months"],
                    patching_mode="patchingMode",
                    preference="preference",
                    weeks_of_month=[123]
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__99303e5da5047eb80fd9260c2a8d18c444f4f01d29749076a86c0c0412db2caa)
                check_type(argname="argument custom_action_timeout_in_mins", value=custom_action_timeout_in_mins, expected_type=type_hints["custom_action_timeout_in_mins"])
                check_type(argname="argument days_of_week", value=days_of_week, expected_type=type_hints["days_of_week"])
                check_type(argname="argument hours_of_day", value=hours_of_day, expected_type=type_hints["hours_of_day"])
                check_type(argname="argument is_custom_action_timeout_enabled", value=is_custom_action_timeout_enabled, expected_type=type_hints["is_custom_action_timeout_enabled"])
                check_type(argname="argument lead_time_in_weeks", value=lead_time_in_weeks, expected_type=type_hints["lead_time_in_weeks"])
                check_type(argname="argument months", value=months, expected_type=type_hints["months"])
                check_type(argname="argument patching_mode", value=patching_mode, expected_type=type_hints["patching_mode"])
                check_type(argname="argument preference", value=preference, expected_type=type_hints["preference"])
                check_type(argname="argument weeks_of_month", value=weeks_of_month, expected_type=type_hints["weeks_of_month"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if custom_action_timeout_in_mins is not None:
                self._values["custom_action_timeout_in_mins"] = custom_action_timeout_in_mins
            if days_of_week is not None:
                self._values["days_of_week"] = days_of_week
            if hours_of_day is not None:
                self._values["hours_of_day"] = hours_of_day
            if is_custom_action_timeout_enabled is not None:
                self._values["is_custom_action_timeout_enabled"] = is_custom_action_timeout_enabled
            if lead_time_in_weeks is not None:
                self._values["lead_time_in_weeks"] = lead_time_in_weeks
            if months is not None:
                self._values["months"] = months
            if patching_mode is not None:
                self._values["patching_mode"] = patching_mode
            if preference is not None:
                self._values["preference"] = preference
            if weeks_of_month is not None:
                self._values["weeks_of_month"] = weeks_of_month

        @builtins.property
        def custom_action_timeout_in_mins(self) -> typing.Optional[jsii.Number]:
            '''The custom action timeout in minutes for the maintenance window.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-customactiontimeoutinmins
            '''
            result = self._values.get("custom_action_timeout_in_mins")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def days_of_week(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The days of the week when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-daysofweek
            '''
            result = self._values.get("days_of_week")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def hours_of_day(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The hours of the day when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-hoursofday
            '''
            result = self._values.get("hours_of_day")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        @builtins.property
        def is_custom_action_timeout_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Indicates whether custom action timeout is enabled for the maintenance window.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-iscustomactiontimeoutenabled
            '''
            result = self._values.get("is_custom_action_timeout_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def lead_time_in_weeks(self) -> typing.Optional[jsii.Number]:
            '''The lead time in weeks before the maintenance window.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-leadtimeinweeks
            '''
            result = self._values.get("lead_time_in_weeks")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def months(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The months when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-months
            '''
            result = self._values.get("months")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def patching_mode(self) -> typing.Optional[builtins.str]:
            '''The patching mode for the maintenance window.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-patchingmode
            '''
            result = self._values.get("patching_mode")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def preference(self) -> typing.Optional[builtins.str]:
            '''The preference for the maintenance window scheduling.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-preference
            '''
            result = self._values.get("preference")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def weeks_of_month(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]]:
            '''The weeks of the month when maintenance can be performed.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudexadatainfrastructure-maintenancewindow.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow-weeksofmonth
            '''
            result = self._values.get("weeks_of_month")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[jsii.Number]]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "MaintenanceWindowProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudExadataInfrastructureProps",
    jsii_struct_bases=[],
    name_mapping={
        "availability_zone": "availabilityZone",
        "availability_zone_id": "availabilityZoneId",
        "compute_count": "computeCount",
        "customer_contacts_to_send_to_oci": "customerContactsToSendToOci",
        "database_server_type": "databaseServerType",
        "display_name": "displayName",
        "maintenance_window": "maintenanceWindow",
        "shape": "shape",
        "storage_count": "storageCount",
        "storage_server_type": "storageServerType",
        "tags": "tags",
    },
)
class CfnCloudExadataInfrastructureProps:
    def __init__(
        self,
        *,
        availability_zone: typing.Optional[builtins.str] = None,
        availability_zone_id: typing.Optional[builtins.str] = None,
        compute_count: typing.Optional[jsii.Number] = None,
        customer_contacts_to_send_to_oci: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudExadataInfrastructure.CustomerContactProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        database_server_type: typing.Optional[builtins.str] = None,
        display_name: typing.Optional[builtins.str] = None,
        maintenance_window: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudExadataInfrastructure.MaintenanceWindowProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        shape: typing.Optional[builtins.str] = None,
        storage_count: typing.Optional[jsii.Number] = None,
        storage_server_type: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnCloudExadataInfrastructure``.

        :param availability_zone: The name of the Availability Zone (AZ) where the Exadata infrastructure is located. Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.
        :param availability_zone_id: The AZ ID of the AZ where the Exadata infrastructure is located. Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.
        :param compute_count: The number of database servers for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param customer_contacts_to_send_to_oci: The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure.
        :param database_server_type: The database server model type of the Exadata infrastructure. For the list of valid model names, use the ``ListDbSystemShapes`` operation.
        :param display_name: The user-friendly name for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param maintenance_window: The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.
        :param shape: The model name of the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param storage_count: The number of storage servers that are activated for the Exadata infrastructure. Required when creating an Exadata infrastructure.
        :param storage_server_type: The storage server model type of the Exadata infrastructure. For the list of valid model names, use the ``ListDbSystemShapes`` operation.
        :param tags: Tags to assign to the Exadata Infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_cloud_exadata_infrastructure_props = odb.CfnCloudExadataInfrastructureProps(
                availability_zone="availabilityZone",
                availability_zone_id="availabilityZoneId",
                compute_count=123,
                customer_contacts_to_send_to_oci=[odb.CfnCloudExadataInfrastructure.CustomerContactProperty(
                    email="email"
                )],
                database_server_type="databaseServerType",
                display_name="displayName",
                maintenance_window=odb.CfnCloudExadataInfrastructure.MaintenanceWindowProperty(
                    custom_action_timeout_in_mins=123,
                    days_of_week=["daysOfWeek"],
                    hours_of_day=[123],
                    is_custom_action_timeout_enabled=False,
                    lead_time_in_weeks=123,
                    months=["months"],
                    patching_mode="patchingMode",
                    preference="preference",
                    weeks_of_month=[123]
                ),
                shape="shape",
                storage_count=123,
                storage_server_type="storageServerType",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b021189fda911f5f9c01459f93a1cc1991300050c373d976ffb11c43e7ef9081)
            check_type(argname="argument availability_zone", value=availability_zone, expected_type=type_hints["availability_zone"])
            check_type(argname="argument availability_zone_id", value=availability_zone_id, expected_type=type_hints["availability_zone_id"])
            check_type(argname="argument compute_count", value=compute_count, expected_type=type_hints["compute_count"])
            check_type(argname="argument customer_contacts_to_send_to_oci", value=customer_contacts_to_send_to_oci, expected_type=type_hints["customer_contacts_to_send_to_oci"])
            check_type(argname="argument database_server_type", value=database_server_type, expected_type=type_hints["database_server_type"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument maintenance_window", value=maintenance_window, expected_type=type_hints["maintenance_window"])
            check_type(argname="argument shape", value=shape, expected_type=type_hints["shape"])
            check_type(argname="argument storage_count", value=storage_count, expected_type=type_hints["storage_count"])
            check_type(argname="argument storage_server_type", value=storage_server_type, expected_type=type_hints["storage_server_type"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if availability_zone is not None:
            self._values["availability_zone"] = availability_zone
        if availability_zone_id is not None:
            self._values["availability_zone_id"] = availability_zone_id
        if compute_count is not None:
            self._values["compute_count"] = compute_count
        if customer_contacts_to_send_to_oci is not None:
            self._values["customer_contacts_to_send_to_oci"] = customer_contacts_to_send_to_oci
        if database_server_type is not None:
            self._values["database_server_type"] = database_server_type
        if display_name is not None:
            self._values["display_name"] = display_name
        if maintenance_window is not None:
            self._values["maintenance_window"] = maintenance_window
        if shape is not None:
            self._values["shape"] = shape
        if storage_count is not None:
            self._values["storage_count"] = storage_count
        if storage_server_type is not None:
            self._values["storage_server_type"] = storage_server_type
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def availability_zone(self) -> typing.Optional[builtins.str]:
        '''The name of the Availability Zone (AZ) where the Exadata infrastructure is located.

        Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-availabilityzone
        '''
        result = self._values.get("availability_zone")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def availability_zone_id(self) -> typing.Optional[builtins.str]:
        '''The AZ ID of the AZ where the Exadata infrastructure is located.

        Required when creating an Exadata infrastructure. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-availabilityzoneid
        '''
        result = self._values.get("availability_zone_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def compute_count(self) -> typing.Optional[jsii.Number]:
        '''The number of database servers for the Exadata infrastructure.

        Required when creating an Exadata infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-computecount
        '''
        result = self._values.get("compute_count")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def customer_contacts_to_send_to_oci(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.CustomerContactProperty"]]]]:
        '''The email addresses of contacts to receive notification from Oracle about maintenance updates for the Exadata infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-customercontactstosendtooci
        '''
        result = self._values.get("customer_contacts_to_send_to_oci")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.CustomerContactProperty"]]]], result)

    @builtins.property
    def database_server_type(self) -> typing.Optional[builtins.str]:
        '''The database server model type of the Exadata infrastructure.

        For the list of valid model names, use the ``ListDbSystemShapes`` operation.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-databaseservertype
        '''
        result = self._values.get("database_server_type")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the Exadata infrastructure.

        Required when creating an Exadata infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def maintenance_window(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.MaintenanceWindowProperty"]]:
        '''The scheduling details for the maintenance window.

        Patching and system updates take place during the maintenance window.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-maintenancewindow
        '''
        result = self._values.get("maintenance_window")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudExadataInfrastructure.MaintenanceWindowProperty"]], result)

    @builtins.property
    def shape(self) -> typing.Optional[builtins.str]:
        '''The model name of the Exadata infrastructure.

        Required when creating an Exadata infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-shape
        '''
        result = self._values.get("shape")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def storage_count(self) -> typing.Optional[jsii.Number]:
        '''The number of storage servers that are activated for the Exadata infrastructure.

        Required when creating an Exadata infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-storagecount
        '''
        result = self._values.get("storage_count")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def storage_server_type(self) -> typing.Optional[builtins.str]:
        '''The storage server model type of the Exadata infrastructure.

        For the list of valid model names, use the ``ListDbSystemShapes`` operation.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-storageservertype
        '''
        result = self._values.get("storage_server_type")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Exadata Infrastructure.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudexadatainfrastructure.html#cfn-odb-cloudexadatainfrastructure-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCloudExadataInfrastructureProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.ICloudVmClusterRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnCloudVmCluster(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudVmCluster",
):
    '''The ``AWS::ODB::CloudVmCluster`` resource creates a VM cluster on the specified Exadata infrastructure in the Oracle Database.

    A VM cluster provides the compute resources for Oracle Database workloads.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html
    :cloudformationResource: AWS::ODB::CloudVmCluster
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag, CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_cloud_vm_cluster = odb.CfnCloudVmCluster(self, "MyCfnCloudVmCluster",
            cloud_exadata_infrastructure_id="cloudExadataInfrastructureId",
            cluster_name="clusterName",
            cpu_core_count=123,
            data_collection_options=odb.CfnCloudVmCluster.DataCollectionOptionsProperty(
                is_diagnostics_events_enabled=False,
                is_health_monitoring_enabled=False,
                is_incident_logs_enabled=False
            ),
            data_storage_size_in_t_bs=123,
            db_nodes=[odb.CfnCloudVmCluster.DbNodeProperty(
                db_server_id="dbServerId",
        
                # the properties below are optional
                backup_ip_id="backupIpId",
                backup_vnic2_id="backupVnic2Id",
                cpu_core_count=123,
                db_node_arn="dbNodeArn",
                db_node_id="dbNodeId",
                db_node_storage_size_in_g_bs=123,
                db_system_id="dbSystemId",
                host_ip_id="hostIpId",
                hostname="hostname",
                memory_size_in_g_bs=123,
                ocid="ocid",
                status="status",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                vnic2_id="vnic2Id",
                vnic_id="vnicId"
            )],
            db_node_storage_size_in_g_bs=123,
            db_servers=["dbServers"],
            display_name="displayName",
            gi_version="giVersion",
            hostname="hostname",
            iam_roles=[odb.CfnCloudVmCluster.IamRoleProperty(
                aws_integration="awsIntegration",
                iam_role_arn="iamRoleArn",
                status="status"
            )],
            is_local_backup_enabled=False,
            is_sparse_diskgroup_enabled=False,
            license_model="licenseModel",
            memory_size_in_g_bs=123,
            odb_network_id="odbNetworkId",
            scan_listener_port_tcp=123,
            ssh_public_keys=["sshPublicKeys"],
            system_version="systemVersion",
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            time_zone="timeZone"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
        cluster_name: typing.Optional[builtins.str] = None,
        cpu_core_count: typing.Optional[jsii.Number] = None,
        data_collection_options: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.DataCollectionOptionsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        db_nodes: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.DbNodeProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
        db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
        display_name: typing.Optional[builtins.str] = None,
        gi_version: typing.Optional[builtins.str] = None,
        hostname: typing.Optional[builtins.str] = None,
        iam_roles: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.IamRoleProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        is_local_backup_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_sparse_diskgroup_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        scan_listener_port_tcp: typing.Optional[jsii.Number] = None,
        ssh_public_keys: typing.Optional[typing.Sequence[builtins.str]] = None,
        system_version: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        time_zone: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::CloudVmCluster``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param cloud_exadata_infrastructure_id: The unique identifier of the Exadata infrastructure that this VM cluster belongs to. Required when creating a VM cluster.
        :param cluster_name: The name of the Grid Infrastructure (GI) cluster.
        :param cpu_core_count: The number of CPU cores enabled on the VM cluster. Required when creating a VM cluster.
        :param data_collection_options: The set of diagnostic collection options enabled for the VM cluster.
        :param data_storage_size_in_t_bs: The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster.
        :param db_nodes: The DB nodes that are implicitly created and managed as part of this VM Cluster.
        :param db_node_storage_size_in_g_bs: The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster.
        :param db_servers: The list of database servers for the VM cluster.
        :param display_name: The user-friendly name for the VM cluster. Required when creating a VM cluster.
        :param gi_version: The software version of the Oracle Grid Infrastructure (GI) for the VM cluster. Required when creating a VM cluster.
        :param hostname: The host name for the VM cluster. Required when creating a VM cluster.
        :param iam_roles: The AWS Identity and Access Management (IAM) service roles associated with the VM cluster.
        :param is_local_backup_enabled: Specifies whether database backups to local Exadata storage are enabled for the VM cluster.
        :param is_sparse_diskgroup_enabled: Specifies whether the VM cluster is configured with a sparse disk group.
        :param license_model: The Oracle license model applied to the VM cluster.
        :param memory_size_in_g_bs: The amount of memory, in gigabytes (GB), that's allocated for the VM cluster.
        :param odb_network_id: The unique identifier of the ODB network for the VM cluster. Required when creating a VM cluster.
        :param scan_listener_port_tcp: The port number for TCP connections to the single client access name (SCAN) listener. Valid values: ``1024–8999`` with the following exceptions: ``2484`` , ``6100`` , ``6200`` , ``7060`` , ``7070`` , ``7085`` , and ``7879`` Default: ``1521``
        :param ssh_public_keys: The public key portion of one or more key pairs used for SSH access to the VM cluster. Required when creating a VM cluster.
        :param system_version: The operating system version of the image chosen for the VM cluster.
        :param tags: Tags to assign to the Vm Cluster.
        :param time_zone: The time zone of the VM cluster.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__54a24296108cf4d367a887b0b65dc2c9163c185183c8fde1522a8cb329db03c9)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCloudVmClusterProps(
            cloud_exadata_infrastructure_id=cloud_exadata_infrastructure_id,
            cluster_name=cluster_name,
            cpu_core_count=cpu_core_count,
            data_collection_options=data_collection_options,
            data_storage_size_in_t_bs=data_storage_size_in_t_bs,
            db_nodes=db_nodes,
            db_node_storage_size_in_g_bs=db_node_storage_size_in_g_bs,
            db_servers=db_servers,
            display_name=display_name,
            gi_version=gi_version,
            hostname=hostname,
            iam_roles=iam_roles,
            is_local_backup_enabled=is_local_backup_enabled,
            is_sparse_diskgroup_enabled=is_sparse_diskgroup_enabled,
            license_model=license_model,
            memory_size_in_g_bs=memory_size_in_g_bs,
            odb_network_id=odb_network_id,
            scan_listener_port_tcp=scan_listener_port_tcp,
            ssh_public_keys=ssh_public_keys,
            system_version=system_version,
            tags=tags,
            time_zone=time_zone,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCloudVmCluster")
    @builtins.classmethod
    def arn_for_cloud_vm_cluster(
        cls,
        resource: "_aws_odb_a2fc65b3.ICloudVmClusterRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5ec1bb67eb1f8034aed766424720d834a10f73711ca4897fbf09bccd8e66a312)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCloudVmCluster", [resource]))

    @jsii.member(jsii_name="isCfnCloudVmCluster")
    @builtins.classmethod
    def is_cfn_cloud_vm_cluster(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCloudVmCluster.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3fae1183beddeb63437cb2f64384bdf7e2e417a3ba8f001ad23f5baaf9702c6d)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCloudVmCluster", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ed59e4637cf9d059e23e91ea16d89733fbc266730217c0eb52cd6e26b74ca7c7)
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
            type_hints = cached_type_hints(_typecheckingstub__1d823fc77af2f98ddeee14344f0e2eb8f2dd78ad96c2039f50849367a0710a3a)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudVmClusterArn")
    def attr_cloud_vm_cluster_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the VM cluster.

        :cloudformationAttribute: CloudVmClusterArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudVmClusterArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCloudVmClusterId")
    def attr_cloud_vm_cluster_id(self) -> builtins.str:
        '''The unique identifier of the VM cluster.

        :cloudformationAttribute: CloudVmClusterId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCloudVmClusterId"))

    @builtins.property
    @jsii.member(jsii_name="attrComputeModel")
    def attr_compute_model(self) -> builtins.str:
        '''The OCI model compute model used when you create or clone an instance: ECPU or OCPU.

        An ECPU is an abstracted measure of compute resources. ECPUs are based on the number of cores elastically allocated from a pool of compute and storage servers. An OCPU is a legacy physical measure of compute resources. OCPUs are based on the physical core of a processor with hyper-threading enabled.

        :cloudformationAttribute: ComputeModel
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrComputeModel"))

    @builtins.property
    @jsii.member(jsii_name="attrDiskRedundancy")
    def attr_disk_redundancy(self) -> builtins.str:
        '''The type of redundancy configured for the VM cluster.

        ``NORMAL`` is 2-way redundancy. ``HIGH`` is 3-way redundancy.

        :cloudformationAttribute: DiskRedundancy
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDiskRedundancy"))

    @builtins.property
    @jsii.member(jsii_name="attrDomain")
    def attr_domain(self) -> builtins.str:
        '''The domain of the VM cluster.

        :cloudformationAttribute: Domain
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDomain"))

    @builtins.property
    @jsii.member(jsii_name="attrListenerPort")
    def attr_listener_port(self) -> jsii.Number:
        '''The port number configured for the listener on the VM cluster.

        :cloudformationAttribute: ListenerPort
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrListenerPort"))

    @builtins.property
    @jsii.member(jsii_name="attrNodeCount")
    def attr_node_count(self) -> jsii.Number:
        '''The number of nodes in the VM cluster.

        :cloudformationAttribute: NodeCount
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrNodeCount"))

    @builtins.property
    @jsii.member(jsii_name="attrOcid")
    def attr_ocid(self) -> builtins.str:
        '''The OCID of the VM cluster.

        :cloudformationAttribute: Ocid
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOcid"))

    @builtins.property
    @jsii.member(jsii_name="attrOciResourceAnchorName")
    def attr_oci_resource_anchor_name(self) -> builtins.str:
        '''The name of the OCI resource anchor for the VM cluster.

        :cloudformationAttribute: OciResourceAnchorName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciResourceAnchorName"))

    @builtins.property
    @jsii.member(jsii_name="attrOciUrl")
    def attr_oci_url(self) -> builtins.str:
        '''The HTTPS link to the VM cluster in OCI.

        :cloudformationAttribute: OciUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrScanDnsName")
    def attr_scan_dns_name(self) -> builtins.str:
        '''The FQDN of the DNS record for the Single Client Access Name (SCAN) IP addresses that are associated with the VM cluster.

        :cloudformationAttribute: ScanDnsName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrScanDnsName"))

    @builtins.property
    @jsii.member(jsii_name="attrScanIpIds")
    def attr_scan_ip_ids(self) -> typing.List[builtins.str]:
        '''The OCID of the SCAN IP addresses that are associated with the VM cluster.

        :cloudformationAttribute: ScanIpIds
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrScanIpIds"))

    @builtins.property
    @jsii.member(jsii_name="attrShape")
    def attr_shape(self) -> builtins.str:
        '''The hardware model name of the Exadata infrastructure that's running the VM cluster.

        :cloudformationAttribute: Shape
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrShape"))

    @builtins.property
    @jsii.member(jsii_name="attrStorageSizeInGBs")
    def attr_storage_size_in_g_bs(self) -> jsii.Number:
        '''The amount of local node storage, in gigabytes (GB), that's allocated to the VM cluster.

        :cloudformationAttribute: StorageSizeInGBs
        '''
        return typing.cast(jsii.Number, jsii.get(self, "attrStorageSizeInGBs"))

    @builtins.property
    @jsii.member(jsii_name="attrVipIds")
    def attr_vip_ids(self) -> typing.List[builtins.str]:
        '''The virtual IP (VIP) addresses that are associated with the VM cluster.

        Oracle's Cluster Ready Services (CRS) creates and maintains one VIP address for each node in the VM cluster to enable failover. If one node fails, the VIP is reassigned to another active node in the cluster.

        :cloudformationAttribute: VipIds
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrVipIds"))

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
    @jsii.member(jsii_name="cloudVmClusterRef")
    def cloud_vm_cluster_ref(self) -> "_aws_odb_a2fc65b3.CloudVmClusterReference":
        '''A reference to a CloudVmCluster resource.'''
        return typing.cast("_aws_odb_a2fc65b3.CloudVmClusterReference", jsii.get(self, "cloudVmClusterRef"))

    @builtins.property
    @jsii.member(jsii_name="cloudExadataInfrastructureId")
    def cloud_exadata_infrastructure_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the Exadata infrastructure that this VM cluster belongs to.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "cloudExadataInfrastructureId"))

    @cloud_exadata_infrastructure_id.setter
    def cloud_exadata_infrastructure_id(
        self,
        value: typing.Optional[builtins.str],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__4bf5be722e37c84a8be0753f43f6ebea1d0a90a8366126ea1037239c338f1d8d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "cloudExadataInfrastructureId", value)

    @builtins.property
    @jsii.member(jsii_name="clusterName")
    def cluster_name(self) -> typing.Optional[builtins.str]:
        '''The name of the Grid Infrastructure (GI) cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "clusterName"))

    @cluster_name.setter
    def cluster_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d6ff07037dfba0ff0af683d4166a5b861e52d71412e3f43496c4333804c29424)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "clusterName", value)

    @builtins.property
    @jsii.member(jsii_name="cpuCoreCount")
    def cpu_core_count(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores enabled on the VM cluster.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "cpuCoreCount"))

    @cpu_core_count.setter
    def cpu_core_count(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__97dfb24de12ee075095d22107411f090b917260a37c1ad001b48d7a5c67cb754)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "cpuCoreCount", value)

    @builtins.property
    @jsii.member(jsii_name="dataCollectionOptions")
    def data_collection_options(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DataCollectionOptionsProperty"]]:
        '''The set of diagnostic collection options enabled for the VM cluster.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DataCollectionOptionsProperty"]], jsii.get(self, "dataCollectionOptions"))

    @data_collection_options.setter
    def data_collection_options(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DataCollectionOptionsProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__53fa60e8088e8fcfabc4956f1ab3fbbe0607d6039731af37fdbf97088759d7f1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dataCollectionOptions", value)

    @builtins.property
    @jsii.member(jsii_name="dataStorageSizeInTBs")
    def data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "dataStorageSizeInTBs"))

    @data_storage_size_in_t_bs.setter
    def data_storage_size_in_t_bs(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__10a4a98dd975dea2ac63836158b2dc7afd11f93fa6eef648312be262c3ea26ec)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dataStorageSizeInTBs", value)

    @builtins.property
    @jsii.member(jsii_name="dbNodes")
    def db_nodes(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DbNodeProperty"]]]]:
        '''The DB nodes that are implicitly created and managed as part of this VM Cluster.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DbNodeProperty"]]]], jsii.get(self, "dbNodes"))

    @db_nodes.setter
    def db_nodes(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DbNodeProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1d87bde62c7a3c3cf4ed0bfffab6f8bc36cc20a58ede136430e57b23880577ef)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbNodes", value)

    @builtins.property
    @jsii.member(jsii_name="dbNodeStorageSizeInGBs")
    def db_node_storage_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "dbNodeStorageSizeInGBs"))

    @db_node_storage_size_in_g_bs.setter
    def db_node_storage_size_in_g_bs(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__56b2b388df0abb719bfd805181dfedcccb07a854fdad9846d4422b3c03934e4f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbNodeStorageSizeInGBs", value)

    @builtins.property
    @jsii.member(jsii_name="dbServers")
    def db_servers(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The list of database servers for the VM cluster.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "dbServers"))

    @db_servers.setter
    def db_servers(self, value: typing.Optional[typing.List[builtins.str]]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5b1dc50ef9ded98095512787e029921d39680bf2148e093981b23da405bf6c6f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "dbServers", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__faa8f862640240013012d7cb9579c5f7537d081345be3b3e24850b27f8726e8e)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="giVersion")
    def gi_version(self) -> typing.Optional[builtins.str]:
        '''The software version of the Oracle Grid Infrastructure (GI) for the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "giVersion"))

    @gi_version.setter
    def gi_version(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e526643f4d50a0bc3309ec23106c8cf45132d45372c3b9b66ffc9329c9e1c8f1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "giVersion", value)

    @builtins.property
    @jsii.member(jsii_name="hostname")
    def hostname(self) -> typing.Optional[builtins.str]:
        '''The host name for the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "hostname"))

    @hostname.setter
    def hostname(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0fd54015f6c4b31aa2007d549141e71219e140c311d6f9e23a787d6f35024881)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "hostname", value)

    @builtins.property
    @jsii.member(jsii_name="iamRoles")
    def iam_roles(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.IamRoleProperty"]]]]:
        '''The AWS Identity and Access Management (IAM) service roles associated with the VM cluster.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.IamRoleProperty"]]]], jsii.get(self, "iamRoles"))

    @iam_roles.setter
    def iam_roles(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.IamRoleProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__27594cfc1f4f814bfd9ae1e614145ac51f37521ab853091729cfb3cd7b460557)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "iamRoles", value)

    @builtins.property
    @jsii.member(jsii_name="isLocalBackupEnabled")
    def is_local_backup_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether database backups to local Exadata storage are enabled for the VM cluster.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isLocalBackupEnabled"))

    @is_local_backup_enabled.setter
    def is_local_backup_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cee2b990c5219e427b51018646f252e8e93f20f5bc21497075e635e6fee21bc6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isLocalBackupEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="isSparseDiskgroupEnabled")
    def is_sparse_diskgroup_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether the VM cluster is configured with a sparse disk group.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "isSparseDiskgroupEnabled"))

    @is_sparse_diskgroup_enabled.setter
    def is_sparse_diskgroup_enabled(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3c9800b0f09654567a1b07e3e8f1762764faa4d45ca7c8f2740ead91709fa406)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "isSparseDiskgroupEnabled", value)

    @builtins.property
    @jsii.member(jsii_name="licenseModel")
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model applied to the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "licenseModel"))

    @license_model.setter
    def license_model(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__967fcd6461478a7564eb074b4498f432e3de0c5c89704737d521da3f25b82936)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "licenseModel", value)

    @builtins.property
    @jsii.member(jsii_name="memorySizeInGBs")
    def memory_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of memory, in gigabytes (GB), that's allocated for the VM cluster.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "memorySizeInGBs"))

    @memory_size_in_g_bs.setter
    def memory_size_in_g_bs(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__12fb5bc77e272b408d9ce9c7acda5e61ab3441f5399d13b2019847b549593e4b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "memorySizeInGBs", value)

    @builtins.property
    @jsii.member(jsii_name="odbNetworkId")
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network for the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "odbNetworkId"))

    @odb_network_id.setter
    def odb_network_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__350c5336798cdbfad4947370bdc277a67530ed8e6b01d083fca3f79b8830dea6)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "odbNetworkId", value)

    @builtins.property
    @jsii.member(jsii_name="scanListenerPortTcp")
    def scan_listener_port_tcp(self) -> typing.Optional[jsii.Number]:
        '''The port number for TCP connections to the single client access name (SCAN) listener.'''
        return typing.cast(typing.Optional[jsii.Number], jsii.get(self, "scanListenerPortTcp"))

    @scan_listener_port_tcp.setter
    def scan_listener_port_tcp(self, value: typing.Optional[jsii.Number]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5eb9bc6b7d5257f43d703fc090ba522f231e4a93d03f84a030b4df45e8c072b2)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "scanListenerPortTcp", value)

    @builtins.property
    @jsii.member(jsii_name="sshPublicKeys")
    def ssh_public_keys(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The public key portion of one or more key pairs used for SSH access to the VM cluster.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "sshPublicKeys"))

    @ssh_public_keys.setter
    def ssh_public_keys(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8b623a41b47f8d29ffe185d4d174da5e8c6c773a014a3ccf0409f011487bc1b1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "sshPublicKeys", value)

    @builtins.property
    @jsii.member(jsii_name="systemVersion")
    def system_version(self) -> typing.Optional[builtins.str]:
        '''The operating system version of the image chosen for the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "systemVersion"))

    @system_version.setter
    def system_version(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__95a2f67985613635273aa653a865d22f373a34cc2cf492bbaecbc97526a00620)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "systemVersion", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Vm Cluster.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cb35585e2ec32ece572f8bcd0f0a038f35ebbc9d6e29c933404bd886b5900921)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="timeZone")
    def time_zone(self) -> typing.Optional[builtins.str]:
        '''The time zone of the VM cluster.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "timeZone"))

    @time_zone.setter
    def time_zone(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__dbc007d119e94eccae2b52e6822c2ec73b5e10e124879ca88059e3b3b536edfd)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "timeZone", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudVmCluster.DataCollectionOptionsProperty",
        jsii_struct_bases=[],
        name_mapping={
            "is_diagnostics_events_enabled": "isDiagnosticsEventsEnabled",
            "is_health_monitoring_enabled": "isHealthMonitoringEnabled",
            "is_incident_logs_enabled": "isIncidentLogsEnabled",
        },
    )
    class DataCollectionOptionsProperty:
        def __init__(
            self,
            *,
            is_diagnostics_events_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            is_health_monitoring_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
            is_incident_logs_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        ) -> None:
            '''Information about the data collection options enabled for a VM cluster.

            :param is_diagnostics_events_enabled: Specifies whether diagnostic collection is enabled for the VM cluster.
            :param is_health_monitoring_enabled: Specifies whether health monitoring is enabled for the VM cluster.
            :param is_incident_logs_enabled: Specifies whether incident logs are enabled for the VM cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-datacollectionoptions.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                data_collection_options_property = odb.CfnCloudVmCluster.DataCollectionOptionsProperty(
                    is_diagnostics_events_enabled=False,
                    is_health_monitoring_enabled=False,
                    is_incident_logs_enabled=False
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0be5e048213b0ee63e4c9703a3c1b37da85fb4dc37d9458571be7e6789ddbe30)
                check_type(argname="argument is_diagnostics_events_enabled", value=is_diagnostics_events_enabled, expected_type=type_hints["is_diagnostics_events_enabled"])
                check_type(argname="argument is_health_monitoring_enabled", value=is_health_monitoring_enabled, expected_type=type_hints["is_health_monitoring_enabled"])
                check_type(argname="argument is_incident_logs_enabled", value=is_incident_logs_enabled, expected_type=type_hints["is_incident_logs_enabled"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if is_diagnostics_events_enabled is not None:
                self._values["is_diagnostics_events_enabled"] = is_diagnostics_events_enabled
            if is_health_monitoring_enabled is not None:
                self._values["is_health_monitoring_enabled"] = is_health_monitoring_enabled
            if is_incident_logs_enabled is not None:
                self._values["is_incident_logs_enabled"] = is_incident_logs_enabled

        @builtins.property
        def is_diagnostics_events_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Specifies whether diagnostic collection is enabled for the VM cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-datacollectionoptions.html#cfn-odb-cloudvmcluster-datacollectionoptions-isdiagnosticseventsenabled
            '''
            result = self._values.get("is_diagnostics_events_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def is_health_monitoring_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Specifies whether health monitoring is enabled for the VM cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-datacollectionoptions.html#cfn-odb-cloudvmcluster-datacollectionoptions-ishealthmonitoringenabled
            '''
            result = self._values.get("is_health_monitoring_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        @builtins.property
        def is_incident_logs_enabled(
            self,
        ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
            '''Specifies whether incident logs are enabled for the VM cluster.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-datacollectionoptions.html#cfn-odb-cloudvmcluster-datacollectionoptions-isincidentlogsenabled
            '''
            result = self._values.get("is_incident_logs_enabled")
            return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DataCollectionOptionsProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudVmCluster.DbNodeProperty",
        jsii_struct_bases=[],
        name_mapping={
            "db_server_id": "dbServerId",
            "backup_ip_id": "backupIpId",
            "backup_vnic2_id": "backupVnic2Id",
            "cpu_core_count": "cpuCoreCount",
            "db_node_arn": "dbNodeArn",
            "db_node_id": "dbNodeId",
            "db_node_storage_size_in_g_bs": "dbNodeStorageSizeInGBs",
            "db_system_id": "dbSystemId",
            "host_ip_id": "hostIpId",
            "hostname": "hostname",
            "memory_size_in_g_bs": "memorySizeInGBs",
            "ocid": "ocid",
            "status": "status",
            "tags": "tags",
            "vnic2_id": "vnic2Id",
            "vnic_id": "vnicId",
        },
    )
    class DbNodeProperty:
        def __init__(
            self,
            *,
            db_server_id: builtins.str,
            backup_ip_id: typing.Optional[builtins.str] = None,
            backup_vnic2_id: typing.Optional[builtins.str] = None,
            cpu_core_count: typing.Optional[jsii.Number] = None,
            db_node_arn: typing.Optional[builtins.str] = None,
            db_node_id: typing.Optional[builtins.str] = None,
            db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
            db_system_id: typing.Optional[builtins.str] = None,
            host_ip_id: typing.Optional[builtins.str] = None,
            hostname: typing.Optional[builtins.str] = None,
            memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
            ocid: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
            tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
            vnic2_id: typing.Optional[builtins.str] = None,
            vnic_id: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Information about a DB node.

            :param db_server_id: The unique identifier of the Db server that is associated with the DB node.
            :param backup_ip_id: The Oracle Cloud ID (OCID) of the backup IP address that's associated with the DB node.
            :param backup_vnic2_id: The OCID of the second backup VNIC.
            :param cpu_core_count: Number of CPU cores enabled on the DB node.
            :param db_node_arn: The Amazon Resource Name (ARN) of the DB node.
            :param db_node_id: The unique identifier of the DB node.
            :param db_node_storage_size_in_g_bs: The amount of local node storage, in gigabytes (GBs), that's allocated on the DB node.
            :param db_system_id: The OCID of the DB system.
            :param host_ip_id: The OCID of the host IP address that's associated with the DB node.
            :param hostname: The host name for the DB node.
            :param memory_size_in_g_bs: The allocated memory in GBs on the DB node.
            :param ocid: The OCID of the DB node.
            :param status: The current status of the DB node.
            :param tags: 
            :param vnic2_id: The OCID of the second VNIC.
            :param vnic_id: The OCID of the VNIC.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html
            :exampleMetadata: fixture=_generated

            Example::

                from aws_cdk import CfnTag
                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                db_node_property = odb.CfnCloudVmCluster.DbNodeProperty(
                    db_server_id="dbServerId",
                
                    # the properties below are optional
                    backup_ip_id="backupIpId",
                    backup_vnic2_id="backupVnic2Id",
                    cpu_core_count=123,
                    db_node_arn="dbNodeArn",
                    db_node_id="dbNodeId",
                    db_node_storage_size_in_g_bs=123,
                    db_system_id="dbSystemId",
                    host_ip_id="hostIpId",
                    hostname="hostname",
                    memory_size_in_g_bs=123,
                    ocid="ocid",
                    status="status",
                    tags=[CfnTag(
                        key="key",
                        value="value"
                    )],
                    vnic2_id="vnic2Id",
                    vnic_id="vnicId"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__c95a10051fe96e033b74a53129c8792115ffa8596c6e20c63b8b2bae5c33dd21)
                check_type(argname="argument db_server_id", value=db_server_id, expected_type=type_hints["db_server_id"])
                check_type(argname="argument backup_ip_id", value=backup_ip_id, expected_type=type_hints["backup_ip_id"])
                check_type(argname="argument backup_vnic2_id", value=backup_vnic2_id, expected_type=type_hints["backup_vnic2_id"])
                check_type(argname="argument cpu_core_count", value=cpu_core_count, expected_type=type_hints["cpu_core_count"])
                check_type(argname="argument db_node_arn", value=db_node_arn, expected_type=type_hints["db_node_arn"])
                check_type(argname="argument db_node_id", value=db_node_id, expected_type=type_hints["db_node_id"])
                check_type(argname="argument db_node_storage_size_in_g_bs", value=db_node_storage_size_in_g_bs, expected_type=type_hints["db_node_storage_size_in_g_bs"])
                check_type(argname="argument db_system_id", value=db_system_id, expected_type=type_hints["db_system_id"])
                check_type(argname="argument host_ip_id", value=host_ip_id, expected_type=type_hints["host_ip_id"])
                check_type(argname="argument hostname", value=hostname, expected_type=type_hints["hostname"])
                check_type(argname="argument memory_size_in_g_bs", value=memory_size_in_g_bs, expected_type=type_hints["memory_size_in_g_bs"])
                check_type(argname="argument ocid", value=ocid, expected_type=type_hints["ocid"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
                check_type(argname="argument vnic2_id", value=vnic2_id, expected_type=type_hints["vnic2_id"])
                check_type(argname="argument vnic_id", value=vnic_id, expected_type=type_hints["vnic_id"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "db_server_id": db_server_id,
            }
            if backup_ip_id is not None:
                self._values["backup_ip_id"] = backup_ip_id
            if backup_vnic2_id is not None:
                self._values["backup_vnic2_id"] = backup_vnic2_id
            if cpu_core_count is not None:
                self._values["cpu_core_count"] = cpu_core_count
            if db_node_arn is not None:
                self._values["db_node_arn"] = db_node_arn
            if db_node_id is not None:
                self._values["db_node_id"] = db_node_id
            if db_node_storage_size_in_g_bs is not None:
                self._values["db_node_storage_size_in_g_bs"] = db_node_storage_size_in_g_bs
            if db_system_id is not None:
                self._values["db_system_id"] = db_system_id
            if host_ip_id is not None:
                self._values["host_ip_id"] = host_ip_id
            if hostname is not None:
                self._values["hostname"] = hostname
            if memory_size_in_g_bs is not None:
                self._values["memory_size_in_g_bs"] = memory_size_in_g_bs
            if ocid is not None:
                self._values["ocid"] = ocid
            if status is not None:
                self._values["status"] = status
            if tags is not None:
                self._values["tags"] = tags
            if vnic2_id is not None:
                self._values["vnic2_id"] = vnic2_id
            if vnic_id is not None:
                self._values["vnic_id"] = vnic_id

        @builtins.property
        def db_server_id(self) -> builtins.str:
            '''The unique identifier of the Db server that is associated with the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-dbserverid
            '''
            result = self._values.get("db_server_id")
            assert result is not None, "Required property 'db_server_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def backup_ip_id(self) -> typing.Optional[builtins.str]:
            '''The Oracle Cloud ID (OCID) of the backup IP address that's associated with the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-backupipid
            '''
            result = self._values.get("backup_ip_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def backup_vnic2_id(self) -> typing.Optional[builtins.str]:
            '''The OCID of the second backup VNIC.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-backupvnic2id
            '''
            result = self._values.get("backup_vnic2_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def cpu_core_count(self) -> typing.Optional[jsii.Number]:
            '''Number of CPU cores enabled on the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-cpucorecount
            '''
            result = self._values.get("cpu_core_count")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def db_node_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-dbnodearn
            '''
            result = self._values.get("db_node_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def db_node_id(self) -> typing.Optional[builtins.str]:
            '''The unique identifier of the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-dbnodeid
            '''
            result = self._values.get("db_node_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def db_node_storage_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
            '''The amount of local node storage, in gigabytes (GBs), that's allocated on the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-dbnodestoragesizeingbs
            '''
            result = self._values.get("db_node_storage_size_in_g_bs")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def db_system_id(self) -> typing.Optional[builtins.str]:
            '''The OCID of the DB system.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-dbsystemid
            '''
            result = self._values.get("db_system_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def host_ip_id(self) -> typing.Optional[builtins.str]:
            '''The OCID of the host IP address that's associated with the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-hostipid
            '''
            result = self._values.get("host_ip_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def hostname(self) -> typing.Optional[builtins.str]:
            '''The host name for the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-hostname
            '''
            result = self._values.get("hostname")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def memory_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
            '''The allocated memory in GBs on the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-memorysizeingbs
            '''
            result = self._values.get("memory_size_in_g_bs")
            return typing.cast(typing.Optional[jsii.Number], result)

        @builtins.property
        def ocid(self) -> typing.Optional[builtins.str]:
            '''The OCID of the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-ocid
            '''
            result = self._values.get("ocid")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The current status of the DB node.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
            '''
            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-tags
            '''
            result = self._values.get("tags")
            return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

        @builtins.property
        def vnic2_id(self) -> typing.Optional[builtins.str]:
            '''The OCID of the second VNIC.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-vnic2id
            '''
            result = self._values.get("vnic2_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def vnic_id(self) -> typing.Optional[builtins.str]:
            '''The OCID of the VNIC.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-dbnode.html#cfn-odb-cloudvmcluster-dbnode-vnicid
            '''
            result = self._values.get("vnic_id")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "DbNodeProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnCloudVmCluster.IamRoleProperty",
        jsii_struct_bases=[],
        name_mapping={
            "aws_integration": "awsIntegration",
            "iam_role_arn": "iamRoleArn",
            "status": "status",
        },
    )
    class IamRoleProperty:
        def __init__(
            self,
            *,
            aws_integration: typing.Optional[builtins.str] = None,
            iam_role_arn: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''An AWS Identity and Access Management (IAM) service role associated with the VM cluster.

            :param aws_integration: The AWS integration configuration settings for the AWS Identity and Access Management (IAM) service role.
            :param iam_role_arn: The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) service role.
            :param status: The current status of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-iamrole.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                iam_role_property = odb.CfnCloudVmCluster.IamRoleProperty(
                    aws_integration="awsIntegration",
                    iam_role_arn="iamRoleArn",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8f2c528520e89712ffee62a837695d1ddeca48484519ed6f4a64efe1fc65e112)
                check_type(argname="argument aws_integration", value=aws_integration, expected_type=type_hints["aws_integration"])
                check_type(argname="argument iam_role_arn", value=iam_role_arn, expected_type=type_hints["iam_role_arn"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if aws_integration is not None:
                self._values["aws_integration"] = aws_integration
            if iam_role_arn is not None:
                self._values["iam_role_arn"] = iam_role_arn
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def aws_integration(self) -> typing.Optional[builtins.str]:
            '''The AWS integration configuration settings for the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-iamrole.html#cfn-odb-cloudvmcluster-iamrole-awsintegration
            '''
            result = self._values.get("aws_integration")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def iam_role_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-iamrole.html#cfn-odb-cloudvmcluster-iamrole-iamrolearn
            '''
            result = self._values.get("iam_role_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The current status of the AWS Identity and Access Management (IAM) service role.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-cloudvmcluster-iamrole.html#cfn-odb-cloudvmcluster-iamrole-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IamRoleProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnCloudVmClusterProps",
    jsii_struct_bases=[],
    name_mapping={
        "cloud_exadata_infrastructure_id": "cloudExadataInfrastructureId",
        "cluster_name": "clusterName",
        "cpu_core_count": "cpuCoreCount",
        "data_collection_options": "dataCollectionOptions",
        "data_storage_size_in_t_bs": "dataStorageSizeInTBs",
        "db_nodes": "dbNodes",
        "db_node_storage_size_in_g_bs": "dbNodeStorageSizeInGBs",
        "db_servers": "dbServers",
        "display_name": "displayName",
        "gi_version": "giVersion",
        "hostname": "hostname",
        "iam_roles": "iamRoles",
        "is_local_backup_enabled": "isLocalBackupEnabled",
        "is_sparse_diskgroup_enabled": "isSparseDiskgroupEnabled",
        "license_model": "licenseModel",
        "memory_size_in_g_bs": "memorySizeInGBs",
        "odb_network_id": "odbNetworkId",
        "scan_listener_port_tcp": "scanListenerPortTcp",
        "ssh_public_keys": "sshPublicKeys",
        "system_version": "systemVersion",
        "tags": "tags",
        "time_zone": "timeZone",
    },
)
class CfnCloudVmClusterProps:
    def __init__(
        self,
        *,
        cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
        cluster_name: typing.Optional[builtins.str] = None,
        cpu_core_count: typing.Optional[jsii.Number] = None,
        data_collection_options: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.DataCollectionOptionsProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
        db_nodes: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.DbNodeProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
        db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
        display_name: typing.Optional[builtins.str] = None,
        gi_version: typing.Optional[builtins.str] = None,
        hostname: typing.Optional[builtins.str] = None,
        iam_roles: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnCloudVmCluster.IamRoleProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        is_local_backup_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        is_sparse_diskgroup_enabled: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        license_model: typing.Optional[builtins.str] = None,
        memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        scan_listener_port_tcp: typing.Optional[jsii.Number] = None,
        ssh_public_keys: typing.Optional[typing.Sequence[builtins.str]] = None,
        system_version: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        time_zone: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnCloudVmCluster``.

        :param cloud_exadata_infrastructure_id: The unique identifier of the Exadata infrastructure that this VM cluster belongs to. Required when creating a VM cluster.
        :param cluster_name: The name of the Grid Infrastructure (GI) cluster.
        :param cpu_core_count: The number of CPU cores enabled on the VM cluster. Required when creating a VM cluster.
        :param data_collection_options: The set of diagnostic collection options enabled for the VM cluster.
        :param data_storage_size_in_t_bs: The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster.
        :param db_nodes: The DB nodes that are implicitly created and managed as part of this VM Cluster.
        :param db_node_storage_size_in_g_bs: The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster.
        :param db_servers: The list of database servers for the VM cluster.
        :param display_name: The user-friendly name for the VM cluster. Required when creating a VM cluster.
        :param gi_version: The software version of the Oracle Grid Infrastructure (GI) for the VM cluster. Required when creating a VM cluster.
        :param hostname: The host name for the VM cluster. Required when creating a VM cluster.
        :param iam_roles: The AWS Identity and Access Management (IAM) service roles associated with the VM cluster.
        :param is_local_backup_enabled: Specifies whether database backups to local Exadata storage are enabled for the VM cluster.
        :param is_sparse_diskgroup_enabled: Specifies whether the VM cluster is configured with a sparse disk group.
        :param license_model: The Oracle license model applied to the VM cluster.
        :param memory_size_in_g_bs: The amount of memory, in gigabytes (GB), that's allocated for the VM cluster.
        :param odb_network_id: The unique identifier of the ODB network for the VM cluster. Required when creating a VM cluster.
        :param scan_listener_port_tcp: The port number for TCP connections to the single client access name (SCAN) listener. Valid values: ``1024–8999`` with the following exceptions: ``2484`` , ``6100`` , ``6200`` , ``7060`` , ``7070`` , ``7085`` , and ``7879`` Default: ``1521``
        :param ssh_public_keys: The public key portion of one or more key pairs used for SSH access to the VM cluster. Required when creating a VM cluster.
        :param system_version: The operating system version of the image chosen for the VM cluster.
        :param tags: Tags to assign to the Vm Cluster.
        :param time_zone: The time zone of the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag, CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_cloud_vm_cluster_props = odb.CfnCloudVmClusterProps(
                cloud_exadata_infrastructure_id="cloudExadataInfrastructureId",
                cluster_name="clusterName",
                cpu_core_count=123,
                data_collection_options=odb.CfnCloudVmCluster.DataCollectionOptionsProperty(
                    is_diagnostics_events_enabled=False,
                    is_health_monitoring_enabled=False,
                    is_incident_logs_enabled=False
                ),
                data_storage_size_in_t_bs=123,
                db_nodes=[odb.CfnCloudVmCluster.DbNodeProperty(
                    db_server_id="dbServerId",
            
                    # the properties below are optional
                    backup_ip_id="backupIpId",
                    backup_vnic2_id="backupVnic2Id",
                    cpu_core_count=123,
                    db_node_arn="dbNodeArn",
                    db_node_id="dbNodeId",
                    db_node_storage_size_in_g_bs=123,
                    db_system_id="dbSystemId",
                    host_ip_id="hostIpId",
                    hostname="hostname",
                    memory_size_in_g_bs=123,
                    ocid="ocid",
                    status="status",
                    tags=[CfnTag(
                        key="key",
                        value="value"
                    )],
                    vnic2_id="vnic2Id",
                    vnic_id="vnicId"
                )],
                db_node_storage_size_in_g_bs=123,
                db_servers=["dbServers"],
                display_name="displayName",
                gi_version="giVersion",
                hostname="hostname",
                iam_roles=[odb.CfnCloudVmCluster.IamRoleProperty(
                    aws_integration="awsIntegration",
                    iam_role_arn="iamRoleArn",
                    status="status"
                )],
                is_local_backup_enabled=False,
                is_sparse_diskgroup_enabled=False,
                license_model="licenseModel",
                memory_size_in_g_bs=123,
                odb_network_id="odbNetworkId",
                scan_listener_port_tcp=123,
                ssh_public_keys=["sshPublicKeys"],
                system_version="systemVersion",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                time_zone="timeZone"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b7c1c550550cdc807e34dbb5ced4b50daf930df9156b6a6f0dfaa8e978be765a)
            check_type(argname="argument cloud_exadata_infrastructure_id", value=cloud_exadata_infrastructure_id, expected_type=type_hints["cloud_exadata_infrastructure_id"])
            check_type(argname="argument cluster_name", value=cluster_name, expected_type=type_hints["cluster_name"])
            check_type(argname="argument cpu_core_count", value=cpu_core_count, expected_type=type_hints["cpu_core_count"])
            check_type(argname="argument data_collection_options", value=data_collection_options, expected_type=type_hints["data_collection_options"])
            check_type(argname="argument data_storage_size_in_t_bs", value=data_storage_size_in_t_bs, expected_type=type_hints["data_storage_size_in_t_bs"])
            check_type(argname="argument db_nodes", value=db_nodes, expected_type=type_hints["db_nodes"])
            check_type(argname="argument db_node_storage_size_in_g_bs", value=db_node_storage_size_in_g_bs, expected_type=type_hints["db_node_storage_size_in_g_bs"])
            check_type(argname="argument db_servers", value=db_servers, expected_type=type_hints["db_servers"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument gi_version", value=gi_version, expected_type=type_hints["gi_version"])
            check_type(argname="argument hostname", value=hostname, expected_type=type_hints["hostname"])
            check_type(argname="argument iam_roles", value=iam_roles, expected_type=type_hints["iam_roles"])
            check_type(argname="argument is_local_backup_enabled", value=is_local_backup_enabled, expected_type=type_hints["is_local_backup_enabled"])
            check_type(argname="argument is_sparse_diskgroup_enabled", value=is_sparse_diskgroup_enabled, expected_type=type_hints["is_sparse_diskgroup_enabled"])
            check_type(argname="argument license_model", value=license_model, expected_type=type_hints["license_model"])
            check_type(argname="argument memory_size_in_g_bs", value=memory_size_in_g_bs, expected_type=type_hints["memory_size_in_g_bs"])
            check_type(argname="argument odb_network_id", value=odb_network_id, expected_type=type_hints["odb_network_id"])
            check_type(argname="argument scan_listener_port_tcp", value=scan_listener_port_tcp, expected_type=type_hints["scan_listener_port_tcp"])
            check_type(argname="argument ssh_public_keys", value=ssh_public_keys, expected_type=type_hints["ssh_public_keys"])
            check_type(argname="argument system_version", value=system_version, expected_type=type_hints["system_version"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument time_zone", value=time_zone, expected_type=type_hints["time_zone"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if cloud_exadata_infrastructure_id is not None:
            self._values["cloud_exadata_infrastructure_id"] = cloud_exadata_infrastructure_id
        if cluster_name is not None:
            self._values["cluster_name"] = cluster_name
        if cpu_core_count is not None:
            self._values["cpu_core_count"] = cpu_core_count
        if data_collection_options is not None:
            self._values["data_collection_options"] = data_collection_options
        if data_storage_size_in_t_bs is not None:
            self._values["data_storage_size_in_t_bs"] = data_storage_size_in_t_bs
        if db_nodes is not None:
            self._values["db_nodes"] = db_nodes
        if db_node_storage_size_in_g_bs is not None:
            self._values["db_node_storage_size_in_g_bs"] = db_node_storage_size_in_g_bs
        if db_servers is not None:
            self._values["db_servers"] = db_servers
        if display_name is not None:
            self._values["display_name"] = display_name
        if gi_version is not None:
            self._values["gi_version"] = gi_version
        if hostname is not None:
            self._values["hostname"] = hostname
        if iam_roles is not None:
            self._values["iam_roles"] = iam_roles
        if is_local_backup_enabled is not None:
            self._values["is_local_backup_enabled"] = is_local_backup_enabled
        if is_sparse_diskgroup_enabled is not None:
            self._values["is_sparse_diskgroup_enabled"] = is_sparse_diskgroup_enabled
        if license_model is not None:
            self._values["license_model"] = license_model
        if memory_size_in_g_bs is not None:
            self._values["memory_size_in_g_bs"] = memory_size_in_g_bs
        if odb_network_id is not None:
            self._values["odb_network_id"] = odb_network_id
        if scan_listener_port_tcp is not None:
            self._values["scan_listener_port_tcp"] = scan_listener_port_tcp
        if ssh_public_keys is not None:
            self._values["ssh_public_keys"] = ssh_public_keys
        if system_version is not None:
            self._values["system_version"] = system_version
        if tags is not None:
            self._values["tags"] = tags
        if time_zone is not None:
            self._values["time_zone"] = time_zone

    @builtins.property
    def cloud_exadata_infrastructure_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the Exadata infrastructure that this VM cluster belongs to.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-cloudexadatainfrastructureid
        '''
        result = self._values.get("cloud_exadata_infrastructure_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def cluster_name(self) -> typing.Optional[builtins.str]:
        '''The name of the Grid Infrastructure (GI) cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-clustername
        '''
        result = self._values.get("cluster_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def cpu_core_count(self) -> typing.Optional[jsii.Number]:
        '''The number of CPU cores enabled on the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-cpucorecount
        '''
        result = self._values.get("cpu_core_count")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def data_collection_options(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DataCollectionOptionsProperty"]]:
        '''The set of diagnostic collection options enabled for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-datacollectionoptions
        '''
        result = self._values.get("data_collection_options")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DataCollectionOptionsProperty"]], result)

    @builtins.property
    def data_storage_size_in_t_bs(self) -> typing.Optional[jsii.Number]:
        '''The size of the data disk group, in terabytes (TB), that's allocated for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-datastoragesizeintbs
        '''
        result = self._values.get("data_storage_size_in_t_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def db_nodes(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DbNodeProperty"]]]]:
        '''The DB nodes that are implicitly created and managed as part of this VM Cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-dbnodes
        '''
        result = self._values.get("db_nodes")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.DbNodeProperty"]]]], result)

    @builtins.property
    def db_node_storage_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of local node storage, in gigabytes (GB), that's allocated for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-dbnodestoragesizeingbs
        '''
        result = self._values.get("db_node_storage_size_in_g_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def db_servers(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The list of database servers for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-dbservers
        '''
        result = self._values.get("db_servers")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name for the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def gi_version(self) -> typing.Optional[builtins.str]:
        '''The software version of the Oracle Grid Infrastructure (GI) for the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-giversion
        '''
        result = self._values.get("gi_version")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def hostname(self) -> typing.Optional[builtins.str]:
        '''The host name for the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-hostname
        '''
        result = self._values.get("hostname")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def iam_roles(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.IamRoleProperty"]]]]:
        '''The AWS Identity and Access Management (IAM) service roles associated with the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-iamroles
        '''
        result = self._values.get("iam_roles")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnCloudVmCluster.IamRoleProperty"]]]], result)

    @builtins.property
    def is_local_backup_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether database backups to local Exadata storage are enabled for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-islocalbackupenabled
        '''
        result = self._values.get("is_local_backup_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def is_sparse_diskgroup_enabled(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether the VM cluster is configured with a sparse disk group.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-issparsediskgroupenabled
        '''
        result = self._values.get("is_sparse_diskgroup_enabled")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def license_model(self) -> typing.Optional[builtins.str]:
        '''The Oracle license model applied to the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-licensemodel
        '''
        result = self._values.get("license_model")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def memory_size_in_g_bs(self) -> typing.Optional[jsii.Number]:
        '''The amount of memory, in gigabytes (GB), that's allocated for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-memorysizeingbs
        '''
        result = self._values.get("memory_size_in_g_bs")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network for the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-odbnetworkid
        '''
        result = self._values.get("odb_network_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def scan_listener_port_tcp(self) -> typing.Optional[jsii.Number]:
        '''The port number for TCP connections to the single client access name (SCAN) listener.

        Valid values: ``1024–8999`` with the following exceptions: ``2484`` , ``6100`` , ``6200`` , ``7060`` , ``7070`` , ``7085`` , and ``7879``

        Default: ``1521``

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-scanlistenerporttcp
        '''
        result = self._values.get("scan_listener_port_tcp")
        return typing.cast(typing.Optional[jsii.Number], result)

    @builtins.property
    def ssh_public_keys(self) -> typing.Optional[typing.List[builtins.str]]:
        '''The public key portion of one or more key pairs used for SSH access to the VM cluster.

        Required when creating a VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-sshpublickeys
        '''
        result = self._values.get("ssh_public_keys")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def system_version(self) -> typing.Optional[builtins.str]:
        '''The operating system version of the image chosen for the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-systemversion
        '''
        result = self._values.get("system_version")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Vm Cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def time_zone(self) -> typing.Optional[builtins.str]:
        '''The time zone of the VM cluster.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-cloudvmcluster.html#cfn-odb-cloudvmcluster-timezone
        '''
        result = self._values.get("time_zone")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCloudVmClusterProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.IOdbNetworkRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnOdbNetwork(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork",
):
    '''The ``AWS::ODB::OdbNetwork`` resource creates an ODB network.

    An ODB network provides the networking foundation for Oracle Database resources.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html
    :cloudformationResource: AWS::ODB::OdbNetwork
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_odb_network = odb.CfnOdbNetwork(self, "MyCfnOdbNetwork",
            availability_zone="availabilityZone",
            availability_zone_id="availabilityZoneId",
            backup_subnet_cidr="backupSubnetCidr",
            client_subnet_cidr="clientSubnetCidr",
            cross_region_s3_restore_sources=["crossRegionS3RestoreSources"],
            custom_domain_name="customDomainName",
            default_dns_prefix="defaultDnsPrefix",
            delete_associated_resources=False,
            display_name="displayName",
            kms_access="kmsAccess",
            kms_policy_document="kmsPolicyDocument",
            s3_access="s3Access",
            s3_policy_document="s3PolicyDocument",
            sts_access="stsAccess",
            sts_policy_document="stsPolicyDocument",
            tags=[CfnTag(
                key="key",
                value="value"
            )],
            zero_etl_access="zeroEtlAccess"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        availability_zone: typing.Optional[builtins.str] = None,
        availability_zone_id: typing.Optional[builtins.str] = None,
        backup_subnet_cidr: typing.Optional[builtins.str] = None,
        client_subnet_cidr: typing.Optional[builtins.str] = None,
        cross_region_s3_restore_sources: typing.Optional[typing.Sequence[builtins.str]] = None,
        custom_domain_name: typing.Optional[builtins.str] = None,
        default_dns_prefix: typing.Optional[builtins.str] = None,
        delete_associated_resources: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        display_name: typing.Optional[builtins.str] = None,
        kms_access: typing.Optional[builtins.str] = None,
        kms_policy_document: typing.Optional[builtins.str] = None,
        s3_access: typing.Optional[builtins.str] = None,
        s3_policy_document: typing.Optional[builtins.str] = None,
        sts_access: typing.Optional[builtins.str] = None,
        sts_policy_document: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        zero_etl_access: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::OdbNetwork``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param availability_zone: The Availability Zone (AZ) where the ODB network is located. Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.
        :param availability_zone_id: The AZ ID of the AZ where the ODB network is located. Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.
        :param backup_subnet_cidr: The CIDR range of the backup subnet in the ODB network.
        :param client_subnet_cidr: The CIDR range of the client subnet in the ODB network. Required when creating an ODB network.
        :param cross_region_s3_restore_sources: The cross-Region Amazon S3 restore sources for the ODB network.
        :param custom_domain_name: The domain name for the resources in the ODB network.
        :param default_dns_prefix: The DNS prefix to the default DNS domain name. The default DNS domain name is oraclevcn.com.
        :param delete_associated_resources: Specifies whether to delete associated OCI networking resources along with the ODB network. Required when creating an ODB network.
        :param display_name: The user-friendly name of the ODB network. Required when creating an ODB network.
        :param kms_access: The AWS Key Management Service (KMS) access configuration for the ODB network.
        :param kms_policy_document: The AWS Key Management Service (KMS) policy document that defines permissions for key usage within the ODB network.
        :param s3_access: The configuration for Amazon S3 access from the ODB network.
        :param s3_policy_document: Specifies the endpoint policy for Amazon S3 access from the ODB network.
        :param sts_access: The AWS Security Token Service (STS) access configuration for the ODB network.
        :param sts_policy_document: The AWS Security Token Service (STS) policy document that defines permissions for token service usage within the ODB network.
        :param tags: Tags to assign to the Odb Network.
        :param zero_etl_access: The configuration for Zero-ETL access from the ODB network.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9fb7fc690c89d5ce8f5abecb60ad841f57c0a476f500c817c386b57c3cd0f5d6)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnOdbNetworkProps(
            availability_zone=availability_zone,
            availability_zone_id=availability_zone_id,
            backup_subnet_cidr=backup_subnet_cidr,
            client_subnet_cidr=client_subnet_cidr,
            cross_region_s3_restore_sources=cross_region_s3_restore_sources,
            custom_domain_name=custom_domain_name,
            default_dns_prefix=default_dns_prefix,
            delete_associated_resources=delete_associated_resources,
            display_name=display_name,
            kms_access=kms_access,
            kms_policy_document=kms_policy_document,
            s3_access=s3_access,
            s3_policy_document=s3_policy_document,
            sts_access=sts_access,
            sts_policy_document=sts_policy_document,
            tags=tags,
            zero_etl_access=zero_etl_access,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForOdbNetwork")
    @builtins.classmethod
    def arn_for_odb_network(
        cls,
        resource: "_aws_odb_a2fc65b3.IOdbNetworkRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ef0a50d37ee472fef04a96ce46352bd7892bc747ded64016afb5aa480b74841f)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForOdbNetwork", [resource]))

    @jsii.member(jsii_name="isCfnOdbNetwork")
    @builtins.classmethod
    def is_cfn_odb_network(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnOdbNetwork.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2c685aeaf1eb416dd2800fc48a3c1d1c7dd98708de1ce8239d0baced61c8ce83)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnOdbNetwork", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e2bd65fc6165cb531de2b171a21a41aaf44e19b81b1e54c00c7b0bb7dbc5feab)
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
            type_hints = cached_type_hints(_typecheckingstub__afa78d8af0d52b46b8c4cc90575b6a94e64eb6cb32aa68eb759b91d8213e31ac)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrEc2PlacementGroupIds")
    def attr_ec2_placement_group_ids(self) -> typing.List[builtins.str]:
        '''The list of EC2 placement group IDs associated with your ODB network.

        :cloudformationAttribute: Ec2PlacementGroupIds
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrEc2PlacementGroupIds"))

    @builtins.property
    @jsii.member(jsii_name="attrManagedServices")
    def attr_managed_services(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The managed services configuration for the ODB network.

        :cloudformationAttribute: ManagedServices
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrManagedServices"))

    @builtins.property
    @jsii.member(jsii_name="attrOciNetworkAnchorId")
    def attr_oci_network_anchor_id(self) -> builtins.str:
        '''The unique identifier of the OCI network anchor for the ODB network.

        :cloudformationAttribute: OciNetworkAnchorId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciNetworkAnchorId"))

    @builtins.property
    @jsii.member(jsii_name="attrOciResourceAnchorName")
    def attr_oci_resource_anchor_name(self) -> builtins.str:
        '''The name of the OCI resource anchor that's associated with the ODB network.

        :cloudformationAttribute: OciResourceAnchorName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciResourceAnchorName"))

    @builtins.property
    @jsii.member(jsii_name="attrOciVcnUrl")
    def attr_oci_vcn_url(self) -> builtins.str:
        '''The URL for the VCN that's associated with the ODB network.

        :cloudformationAttribute: OciVcnUrl
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOciVcnUrl"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbNetworkArn")
    def attr_odb_network_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the ODB network.

        :cloudformationAttribute: OdbNetworkArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbNetworkArn"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbNetworkId")
    def attr_odb_network_id(self) -> builtins.str:
        '''The unique identifier of the ODB network.

        :cloudformationAttribute: OdbNetworkId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbNetworkId"))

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
    @jsii.member(jsii_name="odbNetworkRef")
    def odb_network_ref(self) -> "_aws_odb_a2fc65b3.OdbNetworkReference":
        '''A reference to a OdbNetwork resource.'''
        return typing.cast("_aws_odb_a2fc65b3.OdbNetworkReference", jsii.get(self, "odbNetworkRef"))

    @builtins.property
    @jsii.member(jsii_name="availabilityZone")
    def availability_zone(self) -> typing.Optional[builtins.str]:
        '''The Availability Zone (AZ) where the ODB network is located.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "availabilityZone"))

    @availability_zone.setter
    def availability_zone(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__87621d2b03c5469d26954de7e37dfd0d3e012b5b4644ec0232e59bfecfb758e9)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "availabilityZone", value)

    @builtins.property
    @jsii.member(jsii_name="availabilityZoneId")
    def availability_zone_id(self) -> typing.Optional[builtins.str]:
        '''The AZ ID of the AZ where the ODB network is located.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "availabilityZoneId"))

    @availability_zone_id.setter
    def availability_zone_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__328deed1718c1266e8446a386f2cfe2272763b64c3f37b5bd93a7c2f77ab2d5d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "availabilityZoneId", value)

    @builtins.property
    @jsii.member(jsii_name="backupSubnetCidr")
    def backup_subnet_cidr(self) -> typing.Optional[builtins.str]:
        '''The CIDR range of the backup subnet in the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "backupSubnetCidr"))

    @backup_subnet_cidr.setter
    def backup_subnet_cidr(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eee98a4fbff2c83a839881f8a102d4b7813c50e6fdb9be0997144c385e71c305)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "backupSubnetCidr", value)

    @builtins.property
    @jsii.member(jsii_name="clientSubnetCidr")
    def client_subnet_cidr(self) -> typing.Optional[builtins.str]:
        '''The CIDR range of the client subnet in the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "clientSubnetCidr"))

    @client_subnet_cidr.setter
    def client_subnet_cidr(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__964e75c8af7e656feecdf2af9cc1f3709e5857d22d004e58037f1a4d97df301d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "clientSubnetCidr", value)

    @builtins.property
    @jsii.member(jsii_name="crossRegionS3RestoreSources")
    def cross_region_s3_restore_sources(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The cross-Region Amazon S3 restore sources for the ODB network.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "crossRegionS3RestoreSources"))

    @cross_region_s3_restore_sources.setter
    def cross_region_s3_restore_sources(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9ac378e112721957af33955fadad5a749e22c9bb120481a61d9ba2240c5f4c45)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "crossRegionS3RestoreSources", value)

    @builtins.property
    @jsii.member(jsii_name="customDomainName")
    def custom_domain_name(self) -> typing.Optional[builtins.str]:
        '''The domain name for the resources in the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "customDomainName"))

    @custom_domain_name.setter
    def custom_domain_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__d8107768076a5ec91104db244c22d754231524ae1e1cdad765edecf3270b5e9d)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "customDomainName", value)

    @builtins.property
    @jsii.member(jsii_name="defaultDnsPrefix")
    def default_dns_prefix(self) -> typing.Optional[builtins.str]:
        '''The DNS prefix to the default DNS domain name.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "defaultDnsPrefix"))

    @default_dns_prefix.setter
    def default_dns_prefix(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ccee4738061946ef5f75dacb78a62f5c60382f3bd85cd506ee1454b932d8374a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "defaultDnsPrefix", value)

    @builtins.property
    @jsii.member(jsii_name="deleteAssociatedResources")
    def delete_associated_resources(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether to delete associated OCI networking resources along with the ODB network.'''
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], jsii.get(self, "deleteAssociatedResources"))

    @delete_associated_resources.setter
    def delete_associated_resources(
        self,
        value: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cc86642a834ad1214ad781ba4b6b7516ddb5e4df5219e6f1572c3707c253846a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "deleteAssociatedResources", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name of the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6f9a4c06370e66400707daa4ab73fb37a67d67c8422f10b57fa0ee6b191128e7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="kmsAccess")
    def kms_access(self) -> typing.Optional[builtins.str]:
        '''The AWS Key Management Service (KMS) access configuration for the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "kmsAccess"))

    @kms_access.setter
    def kms_access(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__08e550741354799cf835d5b5cd11742347c9e515584bd2b5b58090bcf4f7f332)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "kmsAccess", value)

    @builtins.property
    @jsii.member(jsii_name="kmsPolicyDocument")
    def kms_policy_document(self) -> typing.Optional[builtins.str]:
        '''The AWS Key Management Service (KMS) policy document that defines permissions for key usage within the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "kmsPolicyDocument"))

    @kms_policy_document.setter
    def kms_policy_document(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__f7b692a54c478e17ba740716ed8f1a5f4bfff5a114836300a6c5efd38904ecbb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "kmsPolicyDocument", value)

    @builtins.property
    @jsii.member(jsii_name="s3Access")
    def s3_access(self) -> typing.Optional[builtins.str]:
        '''The configuration for Amazon S3 access from the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "s3Access"))

    @s3_access.setter
    def s3_access(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7f428808d342fa75b5322aafc69efcb16a9aadaf8c1f1602313528cb3d71f054)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "s3Access", value)

    @builtins.property
    @jsii.member(jsii_name="s3PolicyDocument")
    def s3_policy_document(self) -> typing.Optional[builtins.str]:
        '''Specifies the endpoint policy for Amazon S3 access from the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "s3PolicyDocument"))

    @s3_policy_document.setter
    def s3_policy_document(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__6e9a1278f83bd7d6781ffbd7b2e4e7ec97b8190160130c264991534d7c4eb6a7)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "s3PolicyDocument", value)

    @builtins.property
    @jsii.member(jsii_name="stsAccess")
    def sts_access(self) -> typing.Optional[builtins.str]:
        '''The AWS Security Token Service (STS) access configuration for the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "stsAccess"))

    @sts_access.setter
    def sts_access(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__fbb96c3fd86b0a5dd6b864d6c5f901a572327bed1d34fa5ffb2d6ade36117fee)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "stsAccess", value)

    @builtins.property
    @jsii.member(jsii_name="stsPolicyDocument")
    def sts_policy_document(self) -> typing.Optional[builtins.str]:
        '''The AWS Security Token Service (STS) policy document that defines permissions for token service usage within the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "stsPolicyDocument"))

    @sts_policy_document.setter
    def sts_policy_document(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0d5af2aac26a31e330bef17c6c74981d50bbe61a5731f101ee10e108ad58dfd3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "stsPolicyDocument", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Odb Network.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2a78f63e76d627d52015eb8e2a0dc2ab1a80a0926480a2a40fc93da33d803ce3)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @builtins.property
    @jsii.member(jsii_name="zeroEtlAccess")
    def zero_etl_access(self) -> typing.Optional[builtins.str]:
        '''The configuration for Zero-ETL access from the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "zeroEtlAccess"))

    @zero_etl_access.setter
    def zero_etl_access(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8b37fc0f36ed5a2463c0ef988c6f8aff7344389a8c80070dd7013b5e428fa33f)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "zeroEtlAccess", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty",
        jsii_struct_bases=[],
        name_mapping={
            "ipv4_addresses": "ipv4Addresses",
            "region": "region",
            "status": "status",
        },
    )
    class CrossRegionS3RestoreSourcesAccessProperty:
        def __init__(
            self,
            *,
            ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
            region: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration access for the cross-Region Amazon S3 database restore source for the ODB network.

            :param ipv4_addresses: The IPv4 addresses allowed for cross-Region Amazon S3 restore access.
            :param region: The AWS-Region for cross-Region Amazon S3 restore access.
            :param status: The status of the managed resource access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-crossregions3restoresourcesaccess.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                cross_region_s3_restore_sources_access_property = odb.CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty(
                    ipv4_addresses=["ipv4Addresses"],
                    region="region",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__ab87808b3bbf075d7918fb62502368d78d183ddadd3c8775d33e5acef025fc36)
                check_type(argname="argument ipv4_addresses", value=ipv4_addresses, expected_type=type_hints["ipv4_addresses"])
                check_type(argname="argument region", value=region, expected_type=type_hints["region"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if ipv4_addresses is not None:
                self._values["ipv4_addresses"] = ipv4_addresses
            if region is not None:
                self._values["region"] = region
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def ipv4_addresses(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 addresses allowed for cross-Region Amazon S3 restore access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-crossregions3restoresourcesaccess.html#cfn-odb-odbnetwork-crossregions3restoresourcesaccess-ipv4addresses
            '''
            result = self._values.get("ipv4_addresses")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def region(self) -> typing.Optional[builtins.str]:
            '''The AWS-Region for cross-Region Amazon S3 restore access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-crossregions3restoresourcesaccess.html#cfn-odb-odbnetwork-crossregions3restoresourcesaccess-region
            '''
            result = self._values.get("region")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the managed resource access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-crossregions3restoresourcesaccess.html#cfn-odb-odbnetwork-crossregions3restoresourcesaccess-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "CrossRegionS3RestoreSourcesAccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.KmsAccessProperty",
        jsii_struct_bases=[],
        name_mapping={
            "domain_name": "domainName",
            "ipv4_addresses": "ipv4Addresses",
            "kms_policy_document": "kmsPolicyDocument",
            "status": "status",
        },
    )
    class KmsAccessProperty:
        def __init__(
            self,
            *,
            domain_name: typing.Optional[builtins.str] = None,
            ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
            kms_policy_document: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The AWS Key Management Service (KMS) access configuration.

            :param domain_name: The domain name for the AWS KMS access.
            :param ipv4_addresses: The IPv4 addresses for the AWS KMS access.
            :param kms_policy_document: The endpoint policy for the AWS KMS access.
            :param status: The status of the managed resource access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-kmsaccess.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                kms_access_property = odb.CfnOdbNetwork.KmsAccessProperty(
                    domain_name="domainName",
                    ipv4_addresses=["ipv4Addresses"],
                    kms_policy_document="kmsPolicyDocument",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b806730b2e3d85d7530eb3a7761492a4600e5bbdfdb839d29dae41e41b362476)
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
                check_type(argname="argument ipv4_addresses", value=ipv4_addresses, expected_type=type_hints["ipv4_addresses"])
                check_type(argname="argument kms_policy_document", value=kms_policy_document, expected_type=type_hints["kms_policy_document"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if domain_name is not None:
                self._values["domain_name"] = domain_name
            if ipv4_addresses is not None:
                self._values["ipv4_addresses"] = ipv4_addresses
            if kms_policy_document is not None:
                self._values["kms_policy_document"] = kms_policy_document
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def domain_name(self) -> typing.Optional[builtins.str]:
            '''The domain name for the AWS KMS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-kmsaccess.html#cfn-odb-odbnetwork-kmsaccess-domainname
            '''
            result = self._values.get("domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ipv4_addresses(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 addresses for the AWS KMS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-kmsaccess.html#cfn-odb-odbnetwork-kmsaccess-ipv4addresses
            '''
            result = self._values.get("ipv4_addresses")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def kms_policy_document(self) -> typing.Optional[builtins.str]:
            '''The endpoint policy for the AWS KMS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-kmsaccess.html#cfn-odb-odbnetwork-kmsaccess-kmspolicydocument
            '''
            result = self._values.get("kms_policy_document")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the managed resource access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-kmsaccess.html#cfn-odb-odbnetwork-kmsaccess-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "KmsAccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.ManagedS3BackupAccessProperty",
        jsii_struct_bases=[],
        name_mapping={"ipv4_addresses": "ipv4Addresses", "status": "status"},
    )
    class ManagedS3BackupAccessProperty:
        def __init__(
            self,
            *,
            ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration for managed Amazon S3 backup access from the ODB network.

            :param ipv4_addresses: The IPv4 addresses for the managed Amazon S3 backup access.
            :param status: The status of the managed Amazon S3 backup access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-manageds3backupaccess.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                managed_s3_backup_access_property = odb.CfnOdbNetwork.ManagedS3BackupAccessProperty(
                    ipv4_addresses=["ipv4Addresses"],
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__1b0181205001e0daa042d78d18fe8d5325e5c0b3292546c75de8da725399ad6c)
                check_type(argname="argument ipv4_addresses", value=ipv4_addresses, expected_type=type_hints["ipv4_addresses"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if ipv4_addresses is not None:
                self._values["ipv4_addresses"] = ipv4_addresses
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def ipv4_addresses(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 addresses for the managed Amazon S3 backup access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-manageds3backupaccess.html#cfn-odb-odbnetwork-manageds3backupaccess-ipv4addresses
            '''
            result = self._values.get("ipv4_addresses")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the managed Amazon S3 backup access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-manageds3backupaccess.html#cfn-odb-odbnetwork-manageds3backupaccess-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ManagedS3BackupAccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.ManagedServicesProperty",
        jsii_struct_bases=[],
        name_mapping={
            "cross_region_s3_restore_sources_access": "crossRegionS3RestoreSourcesAccess",
            "kms_access": "kmsAccess",
            "managed_s3_backup_access": "managedS3BackupAccess",
            "managed_services_ipv4_cidrs": "managedServicesIpv4Cidrs",
            "resource_gateway_arn": "resourceGatewayArn",
            "s3_access": "s3Access",
            "service_network_arn": "serviceNetworkArn",
            "service_network_endpoint": "serviceNetworkEndpoint",
            "sts_access": "stsAccess",
            "zero_etl_access": "zeroEtlAccess",
        },
    )
    class ManagedServicesProperty:
        def __init__(
            self,
            *,
            cross_region_s3_restore_sources_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
            kms_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.KmsAccessProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            managed_s3_backup_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.ManagedS3BackupAccessProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            managed_services_ipv4_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
            resource_gateway_arn: typing.Optional[builtins.str] = None,
            s3_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.S3AccessProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            service_network_arn: typing.Optional[builtins.str] = None,
            service_network_endpoint: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.ServiceNetworkEndpointProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            sts_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.StsAccessProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
            zero_etl_access: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnOdbNetwork.ZeroEtlAccessProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        ) -> None:
            '''The managed services configuration for the ODB network.

            :param cross_region_s3_restore_sources_access: The access configuration for the cross-Region Amazon S3 database restore source.
            :param kms_access: The AWS Key Management Service (KMS) access configuration.
            :param managed_s3_backup_access: The managed Amazon S3 backup access configuration.
            :param managed_services_ipv4_cidrs: The IPv4 CIDR blocks for the managed services.
            :param resource_gateway_arn: The Amazon Resource Name (ARN) of the resource gateway.
            :param s3_access: The Amazon S3 access configuration.
            :param service_network_arn: The Amazon Resource Name (ARN) of the service network.
            :param service_network_endpoint: The service network endpoint configuration.
            :param sts_access: The AWS Security Token Service (STS) access configuration.
            :param zero_etl_access: The Zero-ETL access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                managed_services_property = odb.CfnOdbNetwork.ManagedServicesProperty(
                    cross_region_s3_restore_sources_access=[odb.CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty(
                        ipv4_addresses=["ipv4Addresses"],
                        region="region",
                        status="status"
                    )],
                    kms_access=odb.CfnOdbNetwork.KmsAccessProperty(
                        domain_name="domainName",
                        ipv4_addresses=["ipv4Addresses"],
                        kms_policy_document="kmsPolicyDocument",
                        status="status"
                    ),
                    managed_s3_backup_access=odb.CfnOdbNetwork.ManagedS3BackupAccessProperty(
                        ipv4_addresses=["ipv4Addresses"],
                        status="status"
                    ),
                    managed_services_ipv4_cidrs=["managedServicesIpv4Cidrs"],
                    resource_gateway_arn="resourceGatewayArn",
                    s3_access=odb.CfnOdbNetwork.S3AccessProperty(
                        domain_name="domainName",
                        ipv4_addresses=["ipv4Addresses"],
                        s3_policy_document="s3PolicyDocument",
                        status="status"
                    ),
                    service_network_arn="serviceNetworkArn",
                    service_network_endpoint=odb.CfnOdbNetwork.ServiceNetworkEndpointProperty(
                        vpc_endpoint_id="vpcEndpointId",
                        vpc_endpoint_type="vpcEndpointType"
                    ),
                    sts_access=odb.CfnOdbNetwork.StsAccessProperty(
                        domain_name="domainName",
                        ipv4_addresses=["ipv4Addresses"],
                        status="status",
                        sts_policy_document="stsPolicyDocument"
                    ),
                    zero_etl_access=odb.CfnOdbNetwork.ZeroEtlAccessProperty(
                        cidr="cidr",
                        status="status"
                    )
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f05f5ee314e82552aae02e8a14cfd272bb6288ddfa3db3a136edf0b694fc8f04)
                check_type(argname="argument cross_region_s3_restore_sources_access", value=cross_region_s3_restore_sources_access, expected_type=type_hints["cross_region_s3_restore_sources_access"])
                check_type(argname="argument kms_access", value=kms_access, expected_type=type_hints["kms_access"])
                check_type(argname="argument managed_s3_backup_access", value=managed_s3_backup_access, expected_type=type_hints["managed_s3_backup_access"])
                check_type(argname="argument managed_services_ipv4_cidrs", value=managed_services_ipv4_cidrs, expected_type=type_hints["managed_services_ipv4_cidrs"])
                check_type(argname="argument resource_gateway_arn", value=resource_gateway_arn, expected_type=type_hints["resource_gateway_arn"])
                check_type(argname="argument s3_access", value=s3_access, expected_type=type_hints["s3_access"])
                check_type(argname="argument service_network_arn", value=service_network_arn, expected_type=type_hints["service_network_arn"])
                check_type(argname="argument service_network_endpoint", value=service_network_endpoint, expected_type=type_hints["service_network_endpoint"])
                check_type(argname="argument sts_access", value=sts_access, expected_type=type_hints["sts_access"])
                check_type(argname="argument zero_etl_access", value=zero_etl_access, expected_type=type_hints["zero_etl_access"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cross_region_s3_restore_sources_access is not None:
                self._values["cross_region_s3_restore_sources_access"] = cross_region_s3_restore_sources_access
            if kms_access is not None:
                self._values["kms_access"] = kms_access
            if managed_s3_backup_access is not None:
                self._values["managed_s3_backup_access"] = managed_s3_backup_access
            if managed_services_ipv4_cidrs is not None:
                self._values["managed_services_ipv4_cidrs"] = managed_services_ipv4_cidrs
            if resource_gateway_arn is not None:
                self._values["resource_gateway_arn"] = resource_gateway_arn
            if s3_access is not None:
                self._values["s3_access"] = s3_access
            if service_network_arn is not None:
                self._values["service_network_arn"] = service_network_arn
            if service_network_endpoint is not None:
                self._values["service_network_endpoint"] = service_network_endpoint
            if sts_access is not None:
                self._values["sts_access"] = sts_access
            if zero_etl_access is not None:
                self._values["zero_etl_access"] = zero_etl_access

        @builtins.property
        def cross_region_s3_restore_sources_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty"]]]]:
            '''The access configuration for the cross-Region Amazon S3 database restore source.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-crossregions3restoresourcesaccess
            '''
            result = self._values.get("cross_region_s3_restore_sources_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty"]]]], result)

        @builtins.property
        def kms_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.KmsAccessProperty"]]:
            '''The AWS Key Management Service (KMS) access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-kmsaccess
            '''
            result = self._values.get("kms_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.KmsAccessProperty"]], result)

        @builtins.property
        def managed_s3_backup_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ManagedS3BackupAccessProperty"]]:
            '''The managed Amazon S3 backup access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-manageds3backupaccess
            '''
            result = self._values.get("managed_s3_backup_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ManagedS3BackupAccessProperty"]], result)

        @builtins.property
        def managed_services_ipv4_cidrs(
            self,
        ) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 CIDR blocks for the managed services.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-managedservicesipv4cidrs
            '''
            result = self._values.get("managed_services_ipv4_cidrs")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def resource_gateway_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the resource gateway.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-resourcegatewayarn
            '''
            result = self._values.get("resource_gateway_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def s3_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.S3AccessProperty"]]:
            '''The Amazon S3 access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-s3access
            '''
            result = self._values.get("s3_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.S3AccessProperty"]], result)

        @builtins.property
        def service_network_arn(self) -> typing.Optional[builtins.str]:
            '''The Amazon Resource Name (ARN) of the service network.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-servicenetworkarn
            '''
            result = self._values.get("service_network_arn")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def service_network_endpoint(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ServiceNetworkEndpointProperty"]]:
            '''The service network endpoint configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-servicenetworkendpoint
            '''
            result = self._values.get("service_network_endpoint")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ServiceNetworkEndpointProperty"]], result)

        @builtins.property
        def sts_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.StsAccessProperty"]]:
            '''The AWS Security Token Service (STS) access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-stsaccess
            '''
            result = self._values.get("sts_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.StsAccessProperty"]], result)

        @builtins.property
        def zero_etl_access(
            self,
        ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ZeroEtlAccessProperty"]]:
            '''The Zero-ETL access configuration.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-managedservices.html#cfn-odb-odbnetwork-managedservices-zeroetlaccess
            '''
            result = self._values.get("zero_etl_access")
            return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnOdbNetwork.ZeroEtlAccessProperty"]], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ManagedServicesProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.S3AccessProperty",
        jsii_struct_bases=[],
        name_mapping={
            "domain_name": "domainName",
            "ipv4_addresses": "ipv4Addresses",
            "s3_policy_document": "s3PolicyDocument",
            "status": "status",
        },
    )
    class S3AccessProperty:
        def __init__(
            self,
            *,
            domain_name: typing.Optional[builtins.str] = None,
            ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
            s3_policy_document: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration for Amazon S3 access from the ODB network.

            :param domain_name: The domain name for the Amazon S3 access.
            :param ipv4_addresses: The IPv4 addresses for the Amazon S3 access.
            :param s3_policy_document: The endpoint policy for the Amazon S3 access.
            :param status: The status of the Amazon S3 access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-s3access.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                s3_access_property = odb.CfnOdbNetwork.S3AccessProperty(
                    domain_name="domainName",
                    ipv4_addresses=["ipv4Addresses"],
                    s3_policy_document="s3PolicyDocument",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f9ceb49d35946863bf3c3373dfa2beadc7131a98014ab8760b8a753494ebd78d)
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
                check_type(argname="argument ipv4_addresses", value=ipv4_addresses, expected_type=type_hints["ipv4_addresses"])
                check_type(argname="argument s3_policy_document", value=s3_policy_document, expected_type=type_hints["s3_policy_document"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if domain_name is not None:
                self._values["domain_name"] = domain_name
            if ipv4_addresses is not None:
                self._values["ipv4_addresses"] = ipv4_addresses
            if s3_policy_document is not None:
                self._values["s3_policy_document"] = s3_policy_document
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def domain_name(self) -> typing.Optional[builtins.str]:
            '''The domain name for the Amazon S3 access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-s3access.html#cfn-odb-odbnetwork-s3access-domainname
            '''
            result = self._values.get("domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ipv4_addresses(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 addresses for the Amazon S3 access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-s3access.html#cfn-odb-odbnetwork-s3access-ipv4addresses
            '''
            result = self._values.get("ipv4_addresses")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def s3_policy_document(self) -> typing.Optional[builtins.str]:
            '''The endpoint policy for the Amazon S3 access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-s3access.html#cfn-odb-odbnetwork-s3access-s3policydocument
            '''
            result = self._values.get("s3_policy_document")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the Amazon S3 access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-s3access.html#cfn-odb-odbnetwork-s3access-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "S3AccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.ServiceNetworkEndpointProperty",
        jsii_struct_bases=[],
        name_mapping={
            "vpc_endpoint_id": "vpcEndpointId",
            "vpc_endpoint_type": "vpcEndpointType",
        },
    )
    class ServiceNetworkEndpointProperty:
        def __init__(
            self,
            *,
            vpc_endpoint_id: typing.Optional[builtins.str] = None,
            vpc_endpoint_type: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration for a service network endpoint.

            :param vpc_endpoint_id: The identifier of the VPC endpoint.
            :param vpc_endpoint_type: The type of the VPC endpoint.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-servicenetworkendpoint.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                service_network_endpoint_property = odb.CfnOdbNetwork.ServiceNetworkEndpointProperty(
                    vpc_endpoint_id="vpcEndpointId",
                    vpc_endpoint_type="vpcEndpointType"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__aa23d13536607858ecb17ec218e9d01d10a09d3dc235be793fb3ac7485d17be1)
                check_type(argname="argument vpc_endpoint_id", value=vpc_endpoint_id, expected_type=type_hints["vpc_endpoint_id"])
                check_type(argname="argument vpc_endpoint_type", value=vpc_endpoint_type, expected_type=type_hints["vpc_endpoint_type"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if vpc_endpoint_id is not None:
                self._values["vpc_endpoint_id"] = vpc_endpoint_id
            if vpc_endpoint_type is not None:
                self._values["vpc_endpoint_type"] = vpc_endpoint_type

        @builtins.property
        def vpc_endpoint_id(self) -> typing.Optional[builtins.str]:
            '''The identifier of the VPC endpoint.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-servicenetworkendpoint.html#cfn-odb-odbnetwork-servicenetworkendpoint-vpcendpointid
            '''
            result = self._values.get("vpc_endpoint_id")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def vpc_endpoint_type(self) -> typing.Optional[builtins.str]:
            '''The type of the VPC endpoint.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-servicenetworkendpoint.html#cfn-odb-odbnetwork-servicenetworkendpoint-vpcendpointtype
            '''
            result = self._values.get("vpc_endpoint_type")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ServiceNetworkEndpointProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.StsAccessProperty",
        jsii_struct_bases=[],
        name_mapping={
            "domain_name": "domainName",
            "ipv4_addresses": "ipv4Addresses",
            "status": "status",
            "sts_policy_document": "stsPolicyDocument",
        },
    )
    class StsAccessProperty:
        def __init__(
            self,
            *,
            domain_name: typing.Optional[builtins.str] = None,
            ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
            status: typing.Optional[builtins.str] = None,
            sts_policy_document: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The AWS Security Token Service (STS) access configuration.

            :param domain_name: The domain name for the AWS STS access.
            :param ipv4_addresses: The IPv4 addresses for the AWS STS access.
            :param status: The status of the managed resource access.
            :param sts_policy_document: The endpoint policy for the AWS STS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-stsaccess.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                sts_access_property = odb.CfnOdbNetwork.StsAccessProperty(
                    domain_name="domainName",
                    ipv4_addresses=["ipv4Addresses"],
                    status="status",
                    sts_policy_document="stsPolicyDocument"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__b8b2d27a4bbe89976fd3a6539cd1af84f9e26990b32fa427f2b176b687cb72a0)
                check_type(argname="argument domain_name", value=domain_name, expected_type=type_hints["domain_name"])
                check_type(argname="argument ipv4_addresses", value=ipv4_addresses, expected_type=type_hints["ipv4_addresses"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
                check_type(argname="argument sts_policy_document", value=sts_policy_document, expected_type=type_hints["sts_policy_document"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if domain_name is not None:
                self._values["domain_name"] = domain_name
            if ipv4_addresses is not None:
                self._values["ipv4_addresses"] = ipv4_addresses
            if status is not None:
                self._values["status"] = status
            if sts_policy_document is not None:
                self._values["sts_policy_document"] = sts_policy_document

        @builtins.property
        def domain_name(self) -> typing.Optional[builtins.str]:
            '''The domain name for the AWS STS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-stsaccess.html#cfn-odb-odbnetwork-stsaccess-domainname
            '''
            result = self._values.get("domain_name")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def ipv4_addresses(self) -> typing.Optional[typing.List[builtins.str]]:
            '''The IPv4 addresses for the AWS STS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-stsaccess.html#cfn-odb-odbnetwork-stsaccess-ipv4addresses
            '''
            result = self._values.get("ipv4_addresses")
            return typing.cast(typing.Optional[typing.List[builtins.str]], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the managed resource access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-stsaccess.html#cfn-odb-odbnetwork-stsaccess-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def sts_policy_document(self) -> typing.Optional[builtins.str]:
            '''The endpoint policy for the AWS STS access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-stsaccess.html#cfn-odb-odbnetwork-stsaccess-stspolicydocument
            '''
            result = self._values.get("sts_policy_document")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "StsAccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetwork.ZeroEtlAccessProperty",
        jsii_struct_bases=[],
        name_mapping={"cidr": "cidr", "status": "status"},
    )
    class ZeroEtlAccessProperty:
        def __init__(
            self,
            *,
            cidr: typing.Optional[builtins.str] = None,
            status: typing.Optional[builtins.str] = None,
        ) -> None:
            '''The configuration for Zero-ETL access from the ODB network.

            :param cidr: The CIDR block for the Zero-ETL access.
            :param status: The status of the Zero-ETL access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-zeroetlaccess.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_odb as odb
                
                zero_etl_access_property = odb.CfnOdbNetwork.ZeroEtlAccessProperty(
                    cidr="cidr",
                    status="status"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__8d8647c7f912887ddd8cf379fbed057ec6a564b3495caa039b6697c1b5aa3e9e)
                check_type(argname="argument cidr", value=cidr, expected_type=type_hints["cidr"])
                check_type(argname="argument status", value=status, expected_type=type_hints["status"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if cidr is not None:
                self._values["cidr"] = cidr
            if status is not None:
                self._values["status"] = status

        @builtins.property
        def cidr(self) -> typing.Optional[builtins.str]:
            '''The CIDR block for the Zero-ETL access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-zeroetlaccess.html#cfn-odb-odbnetwork-zeroetlaccess-cidr
            '''
            result = self._values.get("cidr")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def status(self) -> typing.Optional[builtins.str]:
            '''The status of the Zero-ETL access.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-odb-odbnetwork-zeroetlaccess.html#cfn-odb-odbnetwork-zeroetlaccess-status
            '''
            result = self._values.get("status")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ZeroEtlAccessProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnOdbNetworkProps",
    jsii_struct_bases=[],
    name_mapping={
        "availability_zone": "availabilityZone",
        "availability_zone_id": "availabilityZoneId",
        "backup_subnet_cidr": "backupSubnetCidr",
        "client_subnet_cidr": "clientSubnetCidr",
        "cross_region_s3_restore_sources": "crossRegionS3RestoreSources",
        "custom_domain_name": "customDomainName",
        "default_dns_prefix": "defaultDnsPrefix",
        "delete_associated_resources": "deleteAssociatedResources",
        "display_name": "displayName",
        "kms_access": "kmsAccess",
        "kms_policy_document": "kmsPolicyDocument",
        "s3_access": "s3Access",
        "s3_policy_document": "s3PolicyDocument",
        "sts_access": "stsAccess",
        "sts_policy_document": "stsPolicyDocument",
        "tags": "tags",
        "zero_etl_access": "zeroEtlAccess",
    },
)
class CfnOdbNetworkProps:
    def __init__(
        self,
        *,
        availability_zone: typing.Optional[builtins.str] = None,
        availability_zone_id: typing.Optional[builtins.str] = None,
        backup_subnet_cidr: typing.Optional[builtins.str] = None,
        client_subnet_cidr: typing.Optional[builtins.str] = None,
        cross_region_s3_restore_sources: typing.Optional[typing.Sequence[builtins.str]] = None,
        custom_domain_name: typing.Optional[builtins.str] = None,
        default_dns_prefix: typing.Optional[builtins.str] = None,
        delete_associated_resources: typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]] = None,
        display_name: typing.Optional[builtins.str] = None,
        kms_access: typing.Optional[builtins.str] = None,
        kms_policy_document: typing.Optional[builtins.str] = None,
        s3_access: typing.Optional[builtins.str] = None,
        s3_policy_document: typing.Optional[builtins.str] = None,
        sts_access: typing.Optional[builtins.str] = None,
        sts_policy_document: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
        zero_etl_access: typing.Optional[builtins.str] = None,
    ) -> None:
        '''Properties for defining a ``CfnOdbNetwork``.

        :param availability_zone: The Availability Zone (AZ) where the ODB network is located. Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.
        :param availability_zone_id: The AZ ID of the AZ where the ODB network is located. Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.
        :param backup_subnet_cidr: The CIDR range of the backup subnet in the ODB network.
        :param client_subnet_cidr: The CIDR range of the client subnet in the ODB network. Required when creating an ODB network.
        :param cross_region_s3_restore_sources: The cross-Region Amazon S3 restore sources for the ODB network.
        :param custom_domain_name: The domain name for the resources in the ODB network.
        :param default_dns_prefix: The DNS prefix to the default DNS domain name. The default DNS domain name is oraclevcn.com.
        :param delete_associated_resources: Specifies whether to delete associated OCI networking resources along with the ODB network. Required when creating an ODB network.
        :param display_name: The user-friendly name of the ODB network. Required when creating an ODB network.
        :param kms_access: The AWS Key Management Service (KMS) access configuration for the ODB network.
        :param kms_policy_document: The AWS Key Management Service (KMS) policy document that defines permissions for key usage within the ODB network.
        :param s3_access: The configuration for Amazon S3 access from the ODB network.
        :param s3_policy_document: Specifies the endpoint policy for Amazon S3 access from the ODB network.
        :param sts_access: The AWS Security Token Service (STS) access configuration for the ODB network.
        :param sts_policy_document: The AWS Security Token Service (STS) policy document that defines permissions for token service usage within the ODB network.
        :param tags: Tags to assign to the Odb Network.
        :param zero_etl_access: The configuration for Zero-ETL access from the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_odb_network_props = odb.CfnOdbNetworkProps(
                availability_zone="availabilityZone",
                availability_zone_id="availabilityZoneId",
                backup_subnet_cidr="backupSubnetCidr",
                client_subnet_cidr="clientSubnetCidr",
                cross_region_s3_restore_sources=["crossRegionS3RestoreSources"],
                custom_domain_name="customDomainName",
                default_dns_prefix="defaultDnsPrefix",
                delete_associated_resources=False,
                display_name="displayName",
                kms_access="kmsAccess",
                kms_policy_document="kmsPolicyDocument",
                s3_access="s3Access",
                s3_policy_document="s3PolicyDocument",
                sts_access="stsAccess",
                sts_policy_document="stsPolicyDocument",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )],
                zero_etl_access="zeroEtlAccess"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__41648888050cc85bcebe5a38dc9918a297404cec697643f0d6d43e8c7feb6ea8)
            check_type(argname="argument availability_zone", value=availability_zone, expected_type=type_hints["availability_zone"])
            check_type(argname="argument availability_zone_id", value=availability_zone_id, expected_type=type_hints["availability_zone_id"])
            check_type(argname="argument backup_subnet_cidr", value=backup_subnet_cidr, expected_type=type_hints["backup_subnet_cidr"])
            check_type(argname="argument client_subnet_cidr", value=client_subnet_cidr, expected_type=type_hints["client_subnet_cidr"])
            check_type(argname="argument cross_region_s3_restore_sources", value=cross_region_s3_restore_sources, expected_type=type_hints["cross_region_s3_restore_sources"])
            check_type(argname="argument custom_domain_name", value=custom_domain_name, expected_type=type_hints["custom_domain_name"])
            check_type(argname="argument default_dns_prefix", value=default_dns_prefix, expected_type=type_hints["default_dns_prefix"])
            check_type(argname="argument delete_associated_resources", value=delete_associated_resources, expected_type=type_hints["delete_associated_resources"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument kms_access", value=kms_access, expected_type=type_hints["kms_access"])
            check_type(argname="argument kms_policy_document", value=kms_policy_document, expected_type=type_hints["kms_policy_document"])
            check_type(argname="argument s3_access", value=s3_access, expected_type=type_hints["s3_access"])
            check_type(argname="argument s3_policy_document", value=s3_policy_document, expected_type=type_hints["s3_policy_document"])
            check_type(argname="argument sts_access", value=sts_access, expected_type=type_hints["sts_access"])
            check_type(argname="argument sts_policy_document", value=sts_policy_document, expected_type=type_hints["sts_policy_document"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
            check_type(argname="argument zero_etl_access", value=zero_etl_access, expected_type=type_hints["zero_etl_access"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if availability_zone is not None:
            self._values["availability_zone"] = availability_zone
        if availability_zone_id is not None:
            self._values["availability_zone_id"] = availability_zone_id
        if backup_subnet_cidr is not None:
            self._values["backup_subnet_cidr"] = backup_subnet_cidr
        if client_subnet_cidr is not None:
            self._values["client_subnet_cidr"] = client_subnet_cidr
        if cross_region_s3_restore_sources is not None:
            self._values["cross_region_s3_restore_sources"] = cross_region_s3_restore_sources
        if custom_domain_name is not None:
            self._values["custom_domain_name"] = custom_domain_name
        if default_dns_prefix is not None:
            self._values["default_dns_prefix"] = default_dns_prefix
        if delete_associated_resources is not None:
            self._values["delete_associated_resources"] = delete_associated_resources
        if display_name is not None:
            self._values["display_name"] = display_name
        if kms_access is not None:
            self._values["kms_access"] = kms_access
        if kms_policy_document is not None:
            self._values["kms_policy_document"] = kms_policy_document
        if s3_access is not None:
            self._values["s3_access"] = s3_access
        if s3_policy_document is not None:
            self._values["s3_policy_document"] = s3_policy_document
        if sts_access is not None:
            self._values["sts_access"] = sts_access
        if sts_policy_document is not None:
            self._values["sts_policy_document"] = sts_policy_document
        if tags is not None:
            self._values["tags"] = tags
        if zero_etl_access is not None:
            self._values["zero_etl_access"] = zero_etl_access

    @builtins.property
    def availability_zone(self) -> typing.Optional[builtins.str]:
        '''The Availability Zone (AZ) where the ODB network is located.

        Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-availabilityzone
        '''
        result = self._values.get("availability_zone")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def availability_zone_id(self) -> typing.Optional[builtins.str]:
        '''The AZ ID of the AZ where the ODB network is located.

        Required when creating an ODB network. Specify either AvailabilityZone or AvailabilityZoneId to define the location of the network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-availabilityzoneid
        '''
        result = self._values.get("availability_zone_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def backup_subnet_cidr(self) -> typing.Optional[builtins.str]:
        '''The CIDR range of the backup subnet in the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-backupsubnetcidr
        '''
        result = self._values.get("backup_subnet_cidr")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def client_subnet_cidr(self) -> typing.Optional[builtins.str]:
        '''The CIDR range of the client subnet in the ODB network.

        Required when creating an ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-clientsubnetcidr
        '''
        result = self._values.get("client_subnet_cidr")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def cross_region_s3_restore_sources(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The cross-Region Amazon S3 restore sources for the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-crossregions3restoresources
        '''
        result = self._values.get("cross_region_s3_restore_sources")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def custom_domain_name(self) -> typing.Optional[builtins.str]:
        '''The domain name for the resources in the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-customdomainname
        '''
        result = self._values.get("custom_domain_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def default_dns_prefix(self) -> typing.Optional[builtins.str]:
        '''The DNS prefix to the default DNS domain name.

        The default DNS domain name is oraclevcn.com.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-defaultdnsprefix
        '''
        result = self._values.get("default_dns_prefix")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def delete_associated_resources(
        self,
    ) -> typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]]:
        '''Specifies whether to delete associated OCI networking resources along with the ODB network.

        Required when creating an ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-deleteassociatedresources
        '''
        result = self._values.get("delete_associated_resources")
        return typing.cast(typing.Optional[typing.Union[builtins.bool, "_aws_cdk_0cae9daa.IResolvable"]], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The user-friendly name of the ODB network.

        Required when creating an ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def kms_access(self) -> typing.Optional[builtins.str]:
        '''The AWS Key Management Service (KMS) access configuration for the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-kmsaccess
        '''
        result = self._values.get("kms_access")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def kms_policy_document(self) -> typing.Optional[builtins.str]:
        '''The AWS Key Management Service (KMS) policy document that defines permissions for key usage within the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-kmspolicydocument
        '''
        result = self._values.get("kms_policy_document")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def s3_access(self) -> typing.Optional[builtins.str]:
        '''The configuration for Amazon S3 access from the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-s3access
        '''
        result = self._values.get("s3_access")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def s3_policy_document(self) -> typing.Optional[builtins.str]:
        '''Specifies the endpoint policy for Amazon S3 access from the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-s3policydocument
        '''
        result = self._values.get("s3_policy_document")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def sts_access(self) -> typing.Optional[builtins.str]:
        '''The AWS Security Token Service (STS) access configuration for the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-stsaccess
        '''
        result = self._values.get("sts_access")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def sts_policy_document(self) -> typing.Optional[builtins.str]:
        '''The AWS Security Token Service (STS) policy document that defines permissions for token service usage within the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-stspolicydocument
        '''
        result = self._values.get("sts_policy_document")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Odb Network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    @builtins.property
    def zero_etl_access(self) -> typing.Optional[builtins.str]:
        '''The configuration for Zero-ETL access from the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbnetwork.html#cfn-odb-odbnetwork-zeroetlaccess
        '''
        result = self._values.get("zero_etl_access")
        return typing.cast(typing.Optional[builtins.str], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnOdbNetworkProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_odb_a2fc65b3.IOdbPeeringConnectionRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnOdbPeeringConnection(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_odb.CfnOdbPeeringConnection",
):
    '''Creates a peering connection between an ODB network and a VPC.

    A peering connection enables private connectivity between the networks for application-tier communication.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html
    :cloudformationResource: AWS::ODB::OdbPeeringConnection
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_odb as odb
        
        cfn_odb_peering_connection = odb.CfnOdbPeeringConnection(self, "MyCfnOdbPeeringConnection",
            additional_peer_network_cidrs=["additionalPeerNetworkCidrs"],
            display_name="displayName",
            odb_network_id="odbNetworkId",
            peer_network_id="peerNetworkId",
            peer_network_route_table_ids=["peerNetworkRouteTableIds"],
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
        additional_peer_network_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
        display_name: typing.Optional[builtins.str] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        peer_network_id: typing.Optional[builtins.str] = None,
        peer_network_route_table_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::ODB::OdbPeeringConnection``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param additional_peer_network_cidrs: The additional CIDR blocks for the ODB peering connection.
        :param display_name: The display name of the ODB peering connection.
        :param odb_network_id: The unique identifier of the ODB network.
        :param peer_network_id: The unique identifier of the peer network.
        :param peer_network_route_table_ids: The unique identifier of the VPC route table for which a route to the ODB network is automatically created during peering connection establishment.
        :param tags: Tags to assign to the Odb peering connection.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cf0303fdbabd342a7442eedc20c217c961164af3d96d803130ec699ce6cf84d0)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnOdbPeeringConnectionProps(
            additional_peer_network_cidrs=additional_peer_network_cidrs,
            display_name=display_name,
            odb_network_id=odb_network_id,
            peer_network_id=peer_network_id,
            peer_network_route_table_ids=peer_network_route_table_ids,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForOdbPeeringConnection")
    @builtins.classmethod
    def arn_for_odb_peering_connection(
        cls,
        resource: "_aws_odb_a2fc65b3.IOdbPeeringConnectionRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__71634217fabaa9fdeeb3b6936b0b0dbfb0fa7bf82bc155a002f7a1a5d503784d)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForOdbPeeringConnection", [resource]))

    @jsii.member(jsii_name="isCfnOdbPeeringConnection")
    @builtins.classmethod
    def is_cfn_odb_peering_connection(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnOdbPeeringConnection.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c1141e5f59d4c3840f2aa56b777a97bf3e009ee928e5ca90e05fcc3d376d87f5)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnOdbPeeringConnection", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3c607296b85b8e34cc1971180744ea86ab063bf6e70311b45f2a5e22464c0506)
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
            type_hints = cached_type_hints(_typecheckingstub__fdee86eadecbb57db0a54818b6bf117c40239d065452a626ca98bb6f57e734f3)
            check_type(argname="argument props", value=props, expected_type=type_hints["props"])
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.invoke(self, "renderProperties", [props]))

    @jsii.python.classproperty
    @jsii.member(jsii_name="CFN_RESOURCE_TYPE_NAME")
    @builtins.classmethod
    def CFN_RESOURCE_TYPE_NAME(cls) -> builtins.str:
        '''The CloudFormation resource type name for this resource class.'''
        return typing.cast(builtins.str, jsii.sget(cls, "CFN_RESOURCE_TYPE_NAME"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbNetworkArn")
    def attr_odb_network_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the ODB network that initiated the peering connection.

        :cloudformationAttribute: OdbNetworkArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbNetworkArn"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbPeeringConnectionArn")
    def attr_odb_peering_connection_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the ODB peering connection.

        :cloudformationAttribute: OdbPeeringConnectionArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbPeeringConnectionArn"))

    @builtins.property
    @jsii.member(jsii_name="attrOdbPeeringConnectionId")
    def attr_odb_peering_connection_id(self) -> builtins.str:
        '''The unique identifier of the ODB peering connection.

        A sample ID is ``odbpcx-abcdefgh12345678`` .

        :cloudformationAttribute: OdbPeeringConnectionId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrOdbPeeringConnectionId"))

    @builtins.property
    @jsii.member(jsii_name="attrPeerNetworkArn")
    def attr_peer_network_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the peer network.

        :cloudformationAttribute: PeerNetworkArn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrPeerNetworkArn"))

    @builtins.property
    @jsii.member(jsii_name="attrPeerNetworkCidrs")
    def attr_peer_network_cidrs(self) -> typing.List[builtins.str]:
        '''The CIDR blocks associated with the peering connection.

        These CIDR blocks define the IP address ranges that can communicate through the peering connection.

        :cloudformationAttribute: PeerNetworkCidrs
        '''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "attrPeerNetworkCidrs"))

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
    @jsii.member(jsii_name="odbPeeringConnectionRef")
    def odb_peering_connection_ref(
        self,
    ) -> "_aws_odb_a2fc65b3.OdbPeeringConnectionReference":
        '''A reference to a OdbPeeringConnection resource.'''
        return typing.cast("_aws_odb_a2fc65b3.OdbPeeringConnectionReference", jsii.get(self, "odbPeeringConnectionRef"))

    @builtins.property
    @jsii.member(jsii_name="additionalPeerNetworkCidrs")
    def additional_peer_network_cidrs(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The additional CIDR blocks for the ODB peering connection.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "additionalPeerNetworkCidrs"))

    @additional_peer_network_cidrs.setter
    def additional_peer_network_cidrs(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__be8b3690a5b92ba19ccadca1d0fbda9304d4e8efd29fee0b9118c09a792a08da)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "additionalPeerNetworkCidrs", value)

    @builtins.property
    @jsii.member(jsii_name="displayName")
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The display name of the ODB peering connection.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "displayName"))

    @display_name.setter
    def display_name(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__8e5c2d7c7680dd80443dde7963eb8b7ebf34b6b63b1c6c155d7867956062438a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "displayName", value)

    @builtins.property
    @jsii.member(jsii_name="odbNetworkId")
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "odbNetworkId"))

    @odb_network_id.setter
    def odb_network_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9fefb4bfab3abcea0bd112930eb81eda4161508620e9868a51c31460a3bc6124)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "odbNetworkId", value)

    @builtins.property
    @jsii.member(jsii_name="peerNetworkId")
    def peer_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the peer network.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "peerNetworkId"))

    @peer_network_id.setter
    def peer_network_id(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__9ab942a64178d4b44a12a7c4d77ac39a95872d25a99449973520d474cd6d4cbc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "peerNetworkId", value)

    @builtins.property
    @jsii.member(jsii_name="peerNetworkRouteTableIds")
    def peer_network_route_table_ids(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The unique identifier of the VPC route table for which a route to the ODB network is automatically created during peering connection establishment.'''
        return typing.cast(typing.Optional[typing.List[builtins.str]], jsii.get(self, "peerNetworkRouteTableIds"))

    @peer_network_route_table_ids.setter
    def peer_network_route_table_ids(
        self,
        value: typing.Optional[typing.List[builtins.str]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__36924cc18a5ef3db750d5231afdfca833233f6d260ff64fc44bf2a36cbb5d1ba)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "peerNetworkRouteTableIds", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Odb peering connection.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e52d668f36d0789e49c0196d151e22c497a4f1c0a77cff71369f51481f5725dc)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_odb.CfnOdbPeeringConnectionProps",
    jsii_struct_bases=[],
    name_mapping={
        "additional_peer_network_cidrs": "additionalPeerNetworkCidrs",
        "display_name": "displayName",
        "odb_network_id": "odbNetworkId",
        "peer_network_id": "peerNetworkId",
        "peer_network_route_table_ids": "peerNetworkRouteTableIds",
        "tags": "tags",
    },
)
class CfnOdbPeeringConnectionProps:
    def __init__(
        self,
        *,
        additional_peer_network_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
        display_name: typing.Optional[builtins.str] = None,
        odb_network_id: typing.Optional[builtins.str] = None,
        peer_network_id: typing.Optional[builtins.str] = None,
        peer_network_route_table_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnOdbPeeringConnection``.

        :param additional_peer_network_cidrs: The additional CIDR blocks for the ODB peering connection.
        :param display_name: The display name of the ODB peering connection.
        :param odb_network_id: The unique identifier of the ODB network.
        :param peer_network_id: The unique identifier of the peer network.
        :param peer_network_route_table_ids: The unique identifier of the VPC route table for which a route to the ODB network is automatically created during peering connection establishment.
        :param tags: Tags to assign to the Odb peering connection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_odb as odb
            
            cfn_odb_peering_connection_props = odb.CfnOdbPeeringConnectionProps(
                additional_peer_network_cidrs=["additionalPeerNetworkCidrs"],
                display_name="displayName",
                odb_network_id="odbNetworkId",
                peer_network_id="peerNetworkId",
                peer_network_route_table_ids=["peerNetworkRouteTableIds"],
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__cb14f6a041f61647a57988c9818fe08cae77494cecfe8f526e6f77c42849303b)
            check_type(argname="argument additional_peer_network_cidrs", value=additional_peer_network_cidrs, expected_type=type_hints["additional_peer_network_cidrs"])
            check_type(argname="argument display_name", value=display_name, expected_type=type_hints["display_name"])
            check_type(argname="argument odb_network_id", value=odb_network_id, expected_type=type_hints["odb_network_id"])
            check_type(argname="argument peer_network_id", value=peer_network_id, expected_type=type_hints["peer_network_id"])
            check_type(argname="argument peer_network_route_table_ids", value=peer_network_route_table_ids, expected_type=type_hints["peer_network_route_table_ids"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {}
        if additional_peer_network_cidrs is not None:
            self._values["additional_peer_network_cidrs"] = additional_peer_network_cidrs
        if display_name is not None:
            self._values["display_name"] = display_name
        if odb_network_id is not None:
            self._values["odb_network_id"] = odb_network_id
        if peer_network_id is not None:
            self._values["peer_network_id"] = peer_network_id
        if peer_network_route_table_ids is not None:
            self._values["peer_network_route_table_ids"] = peer_network_route_table_ids
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def additional_peer_network_cidrs(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The additional CIDR blocks for the ODB peering connection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-additionalpeernetworkcidrs
        '''
        result = self._values.get("additional_peer_network_cidrs")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def display_name(self) -> typing.Optional[builtins.str]:
        '''The display name of the ODB peering connection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-displayname
        '''
        result = self._values.get("display_name")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def odb_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the ODB network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-odbnetworkid
        '''
        result = self._values.get("odb_network_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def peer_network_id(self) -> typing.Optional[builtins.str]:
        '''The unique identifier of the peer network.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-peernetworkid
        '''
        result = self._values.get("peer_network_id")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def peer_network_route_table_ids(
        self,
    ) -> typing.Optional[typing.List[builtins.str]]:
        '''The unique identifier of the VPC route table for which a route to the ODB network is automatically created during peering connection establishment.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-peernetworkroutetableids
        '''
        result = self._values.get("peer_network_route_table_ids")
        return typing.cast(typing.Optional[typing.List[builtins.str]], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''Tags to assign to the Odb peering connection.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-odb-odbpeeringconnection.html#cfn-odb-odbpeeringconnection-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnOdbPeeringConnectionProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnAutonomousDatabase",
    "CfnAutonomousDatabaseBackup",
    "CfnAutonomousDatabaseBackupProps",
    "CfnAutonomousDatabaseProps",
    "CfnCloudAutonomousVmCluster",
    "CfnCloudAutonomousVmClusterProps",
    "CfnCloudExadataInfrastructure",
    "CfnCloudExadataInfrastructureProps",
    "CfnCloudVmCluster",
    "CfnCloudVmClusterProps",
    "CfnOdbNetwork",
    "CfnOdbNetworkProps",
    "CfnOdbPeeringConnection",
    "CfnOdbPeeringConnectionProps",
]

publication.publish()

def _typecheckingstub__bfcf37411efdc98dece67631b15e12c454a4193a026e98e6c527fc9ae8fc312b(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    admin_password_source: typing.Optional[builtins.str] = None,
    admin_password_source_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
    autonomous_maintenance_schedule_type: typing.Optional[builtins.str] = None,
    backup_retention_period_in_days: typing.Optional[jsii.Number] = None,
    byol_compute_count_limit: typing.Optional[jsii.Number] = None,
    character_set: typing.Optional[builtins.str] = None,
    compute_count: typing.Optional[jsii.Number] = None,
    cpu_core_count: typing.Optional[jsii.Number] = None,
    customer_contacts_to_send_to_oci: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.CustomerContactProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    database_edition: typing.Optional[builtins.str] = None,
    data_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
    data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    db_name: typing.Optional[builtins.str] = None,
    db_tools_details: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.DatabaseToolProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    db_version: typing.Optional[builtins.str] = None,
    db_workload: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    encryption_key_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.EncryptionKeyConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    encryption_key_provider: typing.Optional[builtins.str] = None,
    is_auto_scaling_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_auto_scaling_for_storage_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_backup_retention_locked: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_local_data_guard_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_mtls_connection_required: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    local_adg_auto_failover_max_data_loss_limit: typing.Optional[jsii.Number] = None,
    long_term_backup_schedule: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.LongTermBackupScheduleProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    ncharacter_set: typing.Optional[builtins.str] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    open_mode: typing.Optional[builtins.str] = None,
    permission_level: typing.Optional[builtins.str] = None,
    private_endpoint_ip: typing.Optional[builtins.str] = None,
    private_endpoint_label: typing.Optional[builtins.str] = None,
    resource_pool_leader_id: typing.Optional[builtins.str] = None,
    resource_pool_summary: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.ResourcePoolSummaryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    scheduled_operations: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.ScheduledOperationDetailsProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    source: typing.Optional[builtins.str] = None,
    source_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.SourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    standby_allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
    standby_allowlisted_ips_source: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fe75eeeaf2d64425caaaba66857f2fa146576faf58b0f00b28b3b0e6c4500682(
    resource: _aws_odb_a2fc65b3.IAutonomousDatabaseRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__954baae5301f1e023214106ee527d2613179a57fc5ed7f66f4f87bf629788d59(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fbdd602a2657fcb7a1cbecc34a5aad236f136b8a961e2f9cdb3ed964bdcad266(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__453df84e44fb5bc8f1a306fdc499c68ee045e972da4b8ea3e0fd424d1e8352d3(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__25fa0145e6c9666066b044c9fdbe37b11e28183c64c475ce3d0dec65886ff05c(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__96730b326225fc81581b0fbd9f6ca902542ce06c12b5976377aad0cd8fb11931(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f2645df4f4c94aace8cc506a90e7bb4b19a3bc27034221eb01b64827d367496d(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__45b0def563972bb8254c6e33d9771b87c52835e7c7137a4e1c61a7f697c6d254(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a05e14a6792fea462a5cfae89ae6587af9de5fffb81f86dd0b55ca4fb467332e(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9fed3b714d5f88b1df6e8d53818598e609f7e377fd836fdc7c658f9763baa0b3(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__66764396b9f4b117a0555f0ef8ea6797f620df2a754d6897e5ae7dfdfe9b67d3(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__85732235363d01f7fb34c5129f331b8a42a2c89e549fe9a0e099bf39215e285f(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__00be6497fc98cb7feb11721379106d57981c1ae1a1deb9f1f78fe7003255a439(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b2067860c9d2212746eaf411cfc66eeb1789bc5d9bac5d708d4c90f59f25be7e(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.CustomerContactProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1aea1efc775656b4e2a0d9e686e9ca61a8e0a87052db966036aed0d49561bc78(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9d4bac442f9b78e00691fc6843b09510aaee9c28a53c767a88d7e1b13dee4d40(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__95fe8310765eb2c86d37302925194fb6f25f082e617b82bd1dea750e44a52641(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f2879a294913fac44c6d454fed736ba25ae28863b8005f5adb45a2fcffa8fbc5(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ba4f5762691548bf0fb26d4f6d71d3606b1efe2b1b83565a54e980c3da57b1ee(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.DatabaseToolProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__17e510fc1fbf06f76077a99e4db19ae1e65af79fe552cf8019e91df5742c5521(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fde57eaa27ad861b5542dc425e1c4e54c94e39842b12043130f3a318f1d8c385(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7d32820d974d75bc902a67c6eb6b1578b6ca1f5fa13653e3ac533fcfde6e9550(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4e93630a7866052ba898d3a330a2b9705808877d2e69585929c4ad60a3699665(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.EncryptionKeyConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4525043c64fe0df38454c06c9408c87baa61567972d8544246ffac5d823c3861(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c2c5fe0b6cd0a773165d4e567884ea1846119a14c0207f6f4bd93da84d28a09e(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c577d5f1368d5c81d805c0258cbe68c06fddeb6c5cb2d360473d474d9426f86e(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__206dda12538f26370ea74d4d933a7e141f52ee1338e254c23782263f2e36fcc6(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__798bfb9d04c1d37a793dd7aebcc4b83ea5b69ca90ab9129920121856e24e301f(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8bb5097206e833bcd8742cf5479fbdd95d01a82a29e4f5b53895297a8c7b0612(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5120afe7ab461e648154cb72d8bb6f3ef5ca21dcdb691d4b1629e744d040407a(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7c600a46f838a4347d166195d2178e6c471661819bb7d2003f03e8faab811473(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fb57ede24efe1d0c10d7436244de7e7a5dcdfb003d0399e7852f563a34701ed5(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.LongTermBackupScheduleProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d6304c37562ee9aad1fc6700e35ee0eaa53e10a3ca3ef2821a4291072c928c44(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2e790c11788ee79baa3f1d7eb6c0391786368953303e2c489d192cadee8ce18e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__554037423303c26d40f63db8aa3ff5bc36ff430b1c81476c1db4ae5c0ea2aaab(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1e3170035eea5d1b6fd605f48e3c20f0e9c169ed68a07c8375f2e71db2b4d5fe(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__843be9d8306f74653d2d9187d408e318de7ed54f94d4499c6fdc50b37caec37e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c58e0ed3e40f38ad1737b8bded99fea849db0382908a5e66f526be07e380ee3b(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cccdf1f0f62e2f338b3a5e80c30cbe9993bcbe69fd1398178d07fc6f5ed53abe(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c8447a08f83b0840b9ae7cfd2cf9f3d38f10be5279f6299c75ae5925f363102c(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.ResourcePoolSummaryProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0135d36a74bf80ced751b9c4e7c4911ff52eb0f0b2f412432ba6de53a9058c42(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.ScheduledOperationDetailsProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b854f3b60cb40a3060d25b5385efb67a8158401a5f0e02434f6d594b241a4e97(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0a543bf30486887e8629fb2f37a61a4feeb14e8c9c27d8d86f23c585fb85d068(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnAutonomousDatabase.SourceConfigurationProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a69b107ddcd5c7009fbdf123e2993c0013c366d01b53c6f13fd4c40647e18ff6(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b86d07212dd85c77b8f0230b1381d14939051b122b3b7606edad5b98e3c890ee(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__67c51cffb5590644b1e00fec2c19bff2866462f1afe972c80da061032c770e3c(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__68be300f258d53bb774aeb1c62377cecf37500178ca8543e7b731ef359776dd2(
    *,
    secret_arn: builtins.str,
    external_id_type: typing.Optional[builtins.str] = None,
    iam_role_arn: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f6d946e0678c915c9eeb448bb6f46f7edf895f754f2c4dc706c26f396628fb2(
    *,
    apex_version: typing.Optional[builtins.str] = None,
    ords_version: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__01577fb6e8db6343b94ab0c0baa66bd6f6bd29a3dbcb7b74ec49090fdab9c7ff(
    *,
    dedicated: typing.Optional[builtins.str] = None,
    high: typing.Optional[builtins.str] = None,
    low: typing.Optional[builtins.str] = None,
    medium: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a0814937d59c18c9de22efe71c17323e190eea6af8ee8bb37c7755f5ac79a183(
    *,
    apex_url: typing.Optional[builtins.str] = None,
    graph_studio_url: typing.Optional[builtins.str] = None,
    machine_learning_notebook_url: typing.Optional[builtins.str] = None,
    mongo_db_url: typing.Optional[builtins.str] = None,
    ords_url: typing.Optional[builtins.str] = None,
    sql_dev_web_url: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f01316b31d2651819e5df6b7c86d6f87eb92cf104800d9c1f95564c51c29e985(
    *,
    external_id_type: typing.Optional[builtins.str] = None,
    iam_role_arn: typing.Optional[builtins.str] = None,
    kms_key_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a42eecb2a5a4a96c3ac7ce938f91565fd418e620cbc7cd796158c03774958cde(
    *,
    source_autonomous_database_id: builtins.str,
    auto_refresh_frequency_in_seconds: typing.Optional[jsii.Number] = None,
    auto_refresh_point_lag_in_seconds: typing.Optional[jsii.Number] = None,
    clone_type: typing.Optional[builtins.str] = None,
    open_mode: typing.Optional[builtins.str] = None,
    refreshable_mode: typing.Optional[builtins.str] = None,
    time_of_auto_refresh_start: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__732aa04c897d84e783a53ff01bcff073169dfbdc479731e92baa3ec428b00d28(
    *,
    source_autonomous_database_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__efda20261e9bbbfe9a16bf6b060d1101ed2fdaa4e882cfd0058ec4271880d8cd(
    *,
    remote_disaster_recovery_type: builtins.str,
    source_autonomous_database_arn: builtins.str,
    is_replicate_automatic_backups: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__744d88d9ab3e8093ae6ce85cec2471dc879e030799d7fe426fcf713b0ee429cf(
    *,
    email: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__062a6cb1443bd1eaf8faeaa3dc93f668f4a91ad42451899601fd80b42f8e1a9b(
    *,
    clone_type: builtins.str,
    source_autonomous_database_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__accf17674391956b07f53ef85e10f580b07654713035e27a5750ec51453424bc(
    *,
    lag_time_in_seconds: typing.Optional[jsii.Number] = None,
    status: typing.Optional[builtins.str] = None,
    status_reason: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7aab5ac27f6a469944c5cbdfeb20abf0cc7f75990cfda9588a95b98c0fe01e36(
    *,
    compute_count: typing.Optional[jsii.Number] = None,
    is_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    max_idle_time_in_minutes: typing.Optional[jsii.Number] = None,
    name: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e083ea6bb6543526c7acdcc42147b4351b8f6c6f143fed191d9998afdd35d432(
    *,
    disaster_recovery_type: typing.Optional[builtins.str] = None,
    is_replicate_automatic_backups: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_snapshot_standby: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fe520ffb7516f16b0d31af5ea471ac8b173f3ec6d2725ca678e50696d11ea992(
    *,
    aws_encryption_key: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.AwsEncryptionKeyConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6da174344e6e49654e8086ef337a031b161bef767690e096a9c4029253832398(
    *,
    is_disabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    repeat_cadence: typing.Optional[builtins.str] = None,
    retention_period_in_days: typing.Optional[jsii.Number] = None,
    time_of_backup: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__17fb2a69950dd925f3839ebe1511b99df0941398916c752eda5cf5ce94d96607(
    *,
    clone_type: builtins.str,
    source_autonomous_database_id: builtins.str,
    clone_table_space_list: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
    timestamp: typing.Optional[builtins.str] = None,
    use_latest_available_backup_timestamp: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8a8d0a79e4352e5d49588d7856573731c939565b6f4b41431b7fb03fb5ded0a4(
    *,
    is_disabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    pool_size: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e6f09a0bc25f21e9789e4daef6c34969ab88de894e57df94868afa9151e6e69d(
    *,
    autonomous_database_backup_id: builtins.str,
    clone_type: builtins.str,
    clone_table_space_list: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d923f1838e670a207f98b44b976ac6e72a47d2dc8eb76e5bf25317d3d206185c(
    *,
    day_of_week: builtins.str,
    scheduled_start_time: typing.Optional[builtins.str] = None,
    scheduled_stop_time: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__33b907860872cc1d364326756214a08fc310bb9016a1712a1177890aebddbff5(
    *,
    clone_to_refreshable: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.CloneToRefreshableConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    cross_region_data_guard: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.CrossRegionDataGuardConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    cross_region_disaster_recovery: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.CrossRegionDisasterRecoveryConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    database_clone: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.DatabaseCloneConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    point_in_time_restore: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.PointInTimeRestoreConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    restore_from_backup: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.RestoreFromBackupConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b8a78e81d33acc82bf828223b9c3725ab899b52fbadce7fb4111a2cab4aee8dd(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    autonomous_database_id: builtins.str,
    display_name: typing.Optional[builtins.str] = None,
    retention_period_in_days: typing.Optional[jsii.Number] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9a6fd090df4223a944a5976c7e2e894dc7a7a4332dfd601b8a4ca0621f63c44a(
    resource: _aws_odb_a2fc65b3.IAutonomousDatabaseBackupRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aaa805035a2d0c7786faa9bbca9b39c9c837f58f9d92800b9008e2360ce60f85(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4246a606c562ee1ebe5e5411fec703d2ec3cff280fe28da15d2a60f358096fea(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__975e1d150ce57863a6887ab9ec54eb0d1a97d1cd7f0bcebf9ad51627193ebd76(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__25513fadbfa7a5d3fc176ab8d8ea70bb77ac6cba08a77ae67c1706f76d1f1b98(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b99508ce1ffaf7c549b7c31ecc1b9ecc213e4846c69c50593f4c07dc946b4ff9(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cf3d7169332348213e15b12a82e76e394e1b114082acf7be9743dee6b63f6bc8(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2ab93399a40092cef60a1120f0ca7e7243252655f2ce2a29a4f9fac7ff9979d5(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a6115657fe497c5cbaccb49ce539f149d509f9ed6643e0f98870cd7b881615c1(
    *,
    autonomous_database_id: builtins.str,
    display_name: typing.Optional[builtins.str] = None,
    retention_period_in_days: typing.Optional[jsii.Number] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1a92696c42f9d4f2eed8f1d8b43be7e2265a67f9db4739f38c58d7585ee314c3(
    *,
    admin_password_source: typing.Optional[builtins.str] = None,
    admin_password_source_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.AdminPasswordSourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
    autonomous_maintenance_schedule_type: typing.Optional[builtins.str] = None,
    backup_retention_period_in_days: typing.Optional[jsii.Number] = None,
    byol_compute_count_limit: typing.Optional[jsii.Number] = None,
    character_set: typing.Optional[builtins.str] = None,
    compute_count: typing.Optional[jsii.Number] = None,
    cpu_core_count: typing.Optional[jsii.Number] = None,
    customer_contacts_to_send_to_oci: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.CustomerContactProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    database_edition: typing.Optional[builtins.str] = None,
    data_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
    data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    db_name: typing.Optional[builtins.str] = None,
    db_tools_details: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.DatabaseToolProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    db_version: typing.Optional[builtins.str] = None,
    db_workload: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    encryption_key_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.EncryptionKeyConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    encryption_key_provider: typing.Optional[builtins.str] = None,
    is_auto_scaling_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_auto_scaling_for_storage_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_backup_retention_locked: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_local_data_guard_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_mtls_connection_required: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    local_adg_auto_failover_max_data_loss_limit: typing.Optional[jsii.Number] = None,
    long_term_backup_schedule: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.LongTermBackupScheduleProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    ncharacter_set: typing.Optional[builtins.str] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    open_mode: typing.Optional[builtins.str] = None,
    permission_level: typing.Optional[builtins.str] = None,
    private_endpoint_ip: typing.Optional[builtins.str] = None,
    private_endpoint_label: typing.Optional[builtins.str] = None,
    resource_pool_leader_id: typing.Optional[builtins.str] = None,
    resource_pool_summary: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.ResourcePoolSummaryProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    scheduled_operations: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.ScheduledOperationDetailsProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    source: typing.Optional[builtins.str] = None,
    source_configuration: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnAutonomousDatabase.SourceConfigurationProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    standby_allowlisted_ips: typing.Optional[typing.Sequence[builtins.str]] = None,
    standby_allowlisted_ips_source: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d5f3b11bad526801ca3c7c4e0e6c7dadf7c59ded4c26290e2160449d622fe4b7(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    autonomous_data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
    cpu_core_count_per_node: typing.Optional[jsii.Number] = None,
    db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    description: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    iam_roles: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudAutonomousVmCluster.IamRoleProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    is_mtls_enabled_vm_cluster: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    maintenance_window: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudAutonomousVmCluster.MaintenanceWindowProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    memory_per_oracle_compute_unit_in_g_bs: typing.Optional[jsii.Number] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    scan_listener_port_non_tls: typing.Optional[jsii.Number] = None,
    scan_listener_port_tls: typing.Optional[jsii.Number] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    time_zone: typing.Optional[builtins.str] = None,
    total_container_databases: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__86063b64a76451e09f7cc3c098d3a20d6095c5fd75becc743f4fb325ff458295(
    resource: _aws_odb_a2fc65b3.ICloudAutonomousVmClusterRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6ce337b4462c2a2db2945b875b9f04881a80baf036e635c50ef2333cb3a45472(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__84a4f6b25bd9fc71f4af4608dc8d871a48a14e3aa106d9234cbf4fe28cb2b58f(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1e2eb3cdd94f355c2d04e4e4acfc5c7ab515c2cf6e1291a5cd397e7293bef9dc(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__40074e4af0815e5d10dc283d57884238e94d4495641eabd516fb0756ea7c3470(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f5301a4ddecbbb56f2a61e1dc19ab1b23bbb1871188111de8c469ba85ec8831c(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5d5db84de12cdb3e5fabc3ed93ef628c9b5d3c1442b857b2ed5613f1ae8ee8d8(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3920feef52a9977e900bf54bab82c28ef41365e37516fc5e8e6a08317645e7bb(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__376a9ebe12aa174628e81620a3eb8d3f7a5903598d84242a38a6521b11c10c8d(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__75d262c2ba8661c4d2d20abe159b3efce30fa2a6854ff6d4d27b98c116630ce7(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__105257ef44474dd5c7bb2e24057c1aa2109abc7bcfe92a2155def87abce5a367(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudAutonomousVmCluster.IamRoleProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b71c28f08596e3a8e06bf9ac61f202a72d06b5f6a93ae96a6cd988fa2c8b3457(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__429e238c2071c653da37b075f2da161573e5972cfc94448900389409da574e63(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9893af2fa0c239ed09a25053b836f4c53aa964e484761b3656bf3f69ee2f20aa(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudAutonomousVmCluster.MaintenanceWindowProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bd777a3c3d03d11ff6d441f65051a7d1dcba1c191c5da7776d901c5b9765eb42(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d834f35ba34f357c207777de5cc71d5a4ff7f1fc34d7d2258c384cf3f2fe69ea(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dd9cf4eca6ac7c9c9481d6618538bfd5cfd343c9c4dee27e927e579919f0ee93(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6a7c3ab9bede20a7946889e0e134a092708444b390ea3a2deaafb7e86de212cb(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4c0f9eb455c371aedd7a5d89d20d74ae053b5c2fbe1fd8e6614a484ac7e8c9a1(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8343f27429e0f5eae088fa7811047979c32cb60a08a24cfaa30bd3ccb47ed883(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7f4f14ad61521ea763f91422ba382ad5682e9530d8b2883c57ade0003139ff56(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__886b68400d89131ff223d65666709636b3deb438b3925bc4e692acc8123b05f8(
    *,
    aws_integration: typing.Optional[builtins.str] = None,
    iam_role_arn: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bec420fa64b103170ca1fde88b7f5526381889811659e8a32ae9356eed292838(
    *,
    days_of_week: typing.Optional[typing.Sequence[builtins.str]] = None,
    hours_of_day: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
    lead_time_in_weeks: typing.Optional[jsii.Number] = None,
    months: typing.Optional[typing.Sequence[builtins.str]] = None,
    preference: typing.Optional[builtins.str] = None,
    weeks_of_month: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__221a7c6782ef0d7603f8cd9a8a17d1bbaad9d65511e49e607ac274b8a007d48b(
    *,
    autonomous_data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
    cpu_core_count_per_node: typing.Optional[jsii.Number] = None,
    db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    description: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    iam_roles: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudAutonomousVmCluster.IamRoleProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    is_mtls_enabled_vm_cluster: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    maintenance_window: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudAutonomousVmCluster.MaintenanceWindowProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    memory_per_oracle_compute_unit_in_g_bs: typing.Optional[jsii.Number] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    scan_listener_port_non_tls: typing.Optional[jsii.Number] = None,
    scan_listener_port_tls: typing.Optional[jsii.Number] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    time_zone: typing.Optional[builtins.str] = None,
    total_container_databases: typing.Optional[jsii.Number] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fd782f736e7ad827f171e15d160c54071c1fbef5443d136721533cbfdcdb7012(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    availability_zone: typing.Optional[builtins.str] = None,
    availability_zone_id: typing.Optional[builtins.str] = None,
    compute_count: typing.Optional[jsii.Number] = None,
    customer_contacts_to_send_to_oci: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudExadataInfrastructure.CustomerContactProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    database_server_type: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    maintenance_window: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudExadataInfrastructure.MaintenanceWindowProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    shape: typing.Optional[builtins.str] = None,
    storage_count: typing.Optional[jsii.Number] = None,
    storage_server_type: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a9e784e2b60bf0ded6072c21a14696c9c37eb9b5ed869eb536dd419a555a8a4d(
    resource: _aws_odb_a2fc65b3.ICloudExadataInfrastructureRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__203e17020262a387118e5a38d00675252617b126cf10586488f0a6cd1f562aea(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4f2b53aab94ecf4f8defcc0e14b676f19557d80b7dd0f9ff46a17b7649889a87(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__30c5d730c06a06b60c97eec0e4a7fec63bac2317a2c033784ea9da48cda003b4(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7c16313314e3dc88f64b64a6807c0212a1ebb85e656c09cf7edb0f12490e36f6(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2438c10c6661d5ac7195e2cd938683127ead28b38288093164aed692e449d80a(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ed6c897fe570d07a340273c57b43f97da5d100a17ae8701b161d22cf07674db5(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__564d722d30f571b6b15ec3202d92d33e97da84125c2eabe6a9cebe8d28fed3d6(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudExadataInfrastructure.CustomerContactProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e15e2bca6e90c311020132fc94b88d4dd573507aadbba5a8fddfbd5970990a3e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d12c1cc442676c06c38458b560f32148a7562dbf983c5df26ac19ffea7c7ee58(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1e3bb28409835469386431431fb04ff62da0b9c236f5e4e6de86eaab458aa03d(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudExadataInfrastructure.MaintenanceWindowProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__044d56c3db02ff4cda6e4851e60243f1c99ed89d6880d3e3d3d95a41f20c78c6(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__27c4cf52db8d984fcff55e5d69a31d9e228dff810356ee3b15020f688804596f(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0a8454cbe7499d2e89bee927276f8936ca72e6a1ce92f522f2f3a1178753392e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9909f2504aae00efa9d8adaf040cb71163078ccb5d88b84ca3af82a80de540b3(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__643c0e64847e961d0058c2280408d7c853e987c242dc2bdfb33b5b65dcc6c0f3(
    *,
    email: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__99303e5da5047eb80fd9260c2a8d18c444f4f01d29749076a86c0c0412db2caa(
    *,
    custom_action_timeout_in_mins: typing.Optional[jsii.Number] = None,
    days_of_week: typing.Optional[typing.Sequence[builtins.str]] = None,
    hours_of_day: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
    is_custom_action_timeout_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    lead_time_in_weeks: typing.Optional[jsii.Number] = None,
    months: typing.Optional[typing.Sequence[builtins.str]] = None,
    patching_mode: typing.Optional[builtins.str] = None,
    preference: typing.Optional[builtins.str] = None,
    weeks_of_month: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[jsii.Number]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b021189fda911f5f9c01459f93a1cc1991300050c373d976ffb11c43e7ef9081(
    *,
    availability_zone: typing.Optional[builtins.str] = None,
    availability_zone_id: typing.Optional[builtins.str] = None,
    compute_count: typing.Optional[jsii.Number] = None,
    customer_contacts_to_send_to_oci: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudExadataInfrastructure.CustomerContactProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    database_server_type: typing.Optional[builtins.str] = None,
    display_name: typing.Optional[builtins.str] = None,
    maintenance_window: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudExadataInfrastructure.MaintenanceWindowProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    shape: typing.Optional[builtins.str] = None,
    storage_count: typing.Optional[jsii.Number] = None,
    storage_server_type: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__54a24296108cf4d367a887b0b65dc2c9163c185183c8fde1522a8cb329db03c9(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
    cluster_name: typing.Optional[builtins.str] = None,
    cpu_core_count: typing.Optional[jsii.Number] = None,
    data_collection_options: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.DataCollectionOptionsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    db_nodes: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.DbNodeProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
    db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    display_name: typing.Optional[builtins.str] = None,
    gi_version: typing.Optional[builtins.str] = None,
    hostname: typing.Optional[builtins.str] = None,
    iam_roles: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.IamRoleProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    is_local_backup_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_sparse_diskgroup_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    scan_listener_port_tcp: typing.Optional[jsii.Number] = None,
    ssh_public_keys: typing.Optional[typing.Sequence[builtins.str]] = None,
    system_version: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    time_zone: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5ec1bb67eb1f8034aed766424720d834a10f73711ca4897fbf09bccd8e66a312(
    resource: _aws_odb_a2fc65b3.ICloudVmClusterRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3fae1183beddeb63437cb2f64384bdf7e2e417a3ba8f001ad23f5baaf9702c6d(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ed59e4637cf9d059e23e91ea16d89733fbc266730217c0eb52cd6e26b74ca7c7(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1d823fc77af2f98ddeee14344f0e2eb8f2dd78ad96c2039f50849367a0710a3a(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__4bf5be722e37c84a8be0753f43f6ebea1d0a90a8366126ea1037239c338f1d8d(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d6ff07037dfba0ff0af683d4166a5b861e52d71412e3f43496c4333804c29424(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__97dfb24de12ee075095d22107411f090b917260a37c1ad001b48d7a5c67cb754(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__53fa60e8088e8fcfabc4956f1ab3fbbe0607d6039731af37fdbf97088759d7f1(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudVmCluster.DataCollectionOptionsProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__10a4a98dd975dea2ac63836158b2dc7afd11f93fa6eef648312be262c3ea26ec(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1d87bde62c7a3c3cf4ed0bfffab6f8bc36cc20a58ede136430e57b23880577ef(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudVmCluster.DbNodeProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__56b2b388df0abb719bfd805181dfedcccb07a854fdad9846d4422b3c03934e4f(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5b1dc50ef9ded98095512787e029921d39680bf2148e093981b23da405bf6c6f(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__faa8f862640240013012d7cb9579c5f7537d081345be3b3e24850b27f8726e8e(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e526643f4d50a0bc3309ec23106c8cf45132d45372c3b9b66ffc9329c9e1c8f1(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0fd54015f6c4b31aa2007d549141e71219e140c311d6f9e23a787d6f35024881(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__27594cfc1f4f814bfd9ae1e614145ac51f37521ab853091729cfb3cd7b460557(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnCloudVmCluster.IamRoleProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cee2b990c5219e427b51018646f252e8e93f20f5bc21497075e635e6fee21bc6(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3c9800b0f09654567a1b07e3e8f1762764faa4d45ca7c8f2740ead91709fa406(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__967fcd6461478a7564eb074b4498f432e3de0c5c89704737d521da3f25b82936(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__12fb5bc77e272b408d9ce9c7acda5e61ab3441f5399d13b2019847b549593e4b(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__350c5336798cdbfad4947370bdc277a67530ed8e6b01d083fca3f79b8830dea6(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5eb9bc6b7d5257f43d703fc090ba522f231e4a93d03f84a030b4df45e8c072b2(
    value: typing.Optional[jsii.Number],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8b623a41b47f8d29ffe185d4d174da5e8c6c773a014a3ccf0409f011487bc1b1(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__95a2f67985613635273aa653a865d22f373a34cc2cf492bbaecbc97526a00620(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cb35585e2ec32ece572f8bcd0f0a038f35ebbc9d6e29c933404bd886b5900921(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__dbc007d119e94eccae2b52e6822c2ec73b5e10e124879ca88059e3b3b536edfd(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0be5e048213b0ee63e4c9703a3c1b37da85fb4dc37d9458571be7e6789ddbe30(
    *,
    is_diagnostics_events_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_health_monitoring_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_incident_logs_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c95a10051fe96e033b74a53129c8792115ffa8596c6e20c63b8b2bae5c33dd21(
    *,
    db_server_id: builtins.str,
    backup_ip_id: typing.Optional[builtins.str] = None,
    backup_vnic2_id: typing.Optional[builtins.str] = None,
    cpu_core_count: typing.Optional[jsii.Number] = None,
    db_node_arn: typing.Optional[builtins.str] = None,
    db_node_id: typing.Optional[builtins.str] = None,
    db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
    db_system_id: typing.Optional[builtins.str] = None,
    host_ip_id: typing.Optional[builtins.str] = None,
    hostname: typing.Optional[builtins.str] = None,
    memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
    ocid: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    vnic2_id: typing.Optional[builtins.str] = None,
    vnic_id: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8f2c528520e89712ffee62a837695d1ddeca48484519ed6f4a64efe1fc65e112(
    *,
    aws_integration: typing.Optional[builtins.str] = None,
    iam_role_arn: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b7c1c550550cdc807e34dbb5ced4b50daf930df9156b6a6f0dfaa8e978be765a(
    *,
    cloud_exadata_infrastructure_id: typing.Optional[builtins.str] = None,
    cluster_name: typing.Optional[builtins.str] = None,
    cpu_core_count: typing.Optional[jsii.Number] = None,
    data_collection_options: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.DataCollectionOptionsProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    data_storage_size_in_t_bs: typing.Optional[jsii.Number] = None,
    db_nodes: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.DbNodeProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    db_node_storage_size_in_g_bs: typing.Optional[jsii.Number] = None,
    db_servers: typing.Optional[typing.Sequence[builtins.str]] = None,
    display_name: typing.Optional[builtins.str] = None,
    gi_version: typing.Optional[builtins.str] = None,
    hostname: typing.Optional[builtins.str] = None,
    iam_roles: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnCloudVmCluster.IamRoleProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    is_local_backup_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    is_sparse_diskgroup_enabled: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    license_model: typing.Optional[builtins.str] = None,
    memory_size_in_g_bs: typing.Optional[jsii.Number] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    scan_listener_port_tcp: typing.Optional[jsii.Number] = None,
    ssh_public_keys: typing.Optional[typing.Sequence[builtins.str]] = None,
    system_version: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    time_zone: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9fb7fc690c89d5ce8f5abecb60ad841f57c0a476f500c817c386b57c3cd0f5d6(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    availability_zone: typing.Optional[builtins.str] = None,
    availability_zone_id: typing.Optional[builtins.str] = None,
    backup_subnet_cidr: typing.Optional[builtins.str] = None,
    client_subnet_cidr: typing.Optional[builtins.str] = None,
    cross_region_s3_restore_sources: typing.Optional[typing.Sequence[builtins.str]] = None,
    custom_domain_name: typing.Optional[builtins.str] = None,
    default_dns_prefix: typing.Optional[builtins.str] = None,
    delete_associated_resources: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    display_name: typing.Optional[builtins.str] = None,
    kms_access: typing.Optional[builtins.str] = None,
    kms_policy_document: typing.Optional[builtins.str] = None,
    s3_access: typing.Optional[builtins.str] = None,
    s3_policy_document: typing.Optional[builtins.str] = None,
    sts_access: typing.Optional[builtins.str] = None,
    sts_policy_document: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    zero_etl_access: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ef0a50d37ee472fef04a96ce46352bd7892bc747ded64016afb5aa480b74841f(
    resource: _aws_odb_a2fc65b3.IOdbNetworkRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c685aeaf1eb416dd2800fc48a3c1d1c7dd98708de1ce8239d0baced61c8ce83(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e2bd65fc6165cb531de2b171a21a41aaf44e19b81b1e54c00c7b0bb7dbc5feab(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__afa78d8af0d52b46b8c4cc90575b6a94e64eb6cb32aa68eb759b91d8213e31ac(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__87621d2b03c5469d26954de7e37dfd0d3e012b5b4644ec0232e59bfecfb758e9(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__328deed1718c1266e8446a386f2cfe2272763b64c3f37b5bd93a7c2f77ab2d5d(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eee98a4fbff2c83a839881f8a102d4b7813c50e6fdb9be0997144c385e71c305(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__964e75c8af7e656feecdf2af9cc1f3709e5857d22d004e58037f1a4d97df301d(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9ac378e112721957af33955fadad5a749e22c9bb120481a61d9ba2240c5f4c45(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__d8107768076a5ec91104db244c22d754231524ae1e1cdad765edecf3270b5e9d(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ccee4738061946ef5f75dacb78a62f5c60382f3bd85cd506ee1454b932d8374a(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cc86642a834ad1214ad781ba4b6b7516ddb5e4df5219e6f1572c3707c253846a(
    value: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6f9a4c06370e66400707daa4ab73fb37a67d67c8422f10b57fa0ee6b191128e7(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__08e550741354799cf835d5b5cd11742347c9e515584bd2b5b58090bcf4f7f332(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f7b692a54c478e17ba740716ed8f1a5f4bfff5a114836300a6c5efd38904ecbb(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7f428808d342fa75b5322aafc69efcb16a9aadaf8c1f1602313528cb3d71f054(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__6e9a1278f83bd7d6781ffbd7b2e4e7ec97b8190160130c264991534d7c4eb6a7(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fbb96c3fd86b0a5dd6b864d6c5f901a572327bed1d34fa5ffb2d6ade36117fee(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0d5af2aac26a31e330bef17c6c74981d50bbe61a5731f101ee10e108ad58dfd3(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2a78f63e76d627d52015eb8e2a0dc2ab1a80a0926480a2a40fc93da33d803ce3(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8b37fc0f36ed5a2463c0ef988c6f8aff7344389a8c80070dd7013b5e428fa33f(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ab87808b3bbf075d7918fb62502368d78d183ddadd3c8775d33e5acef025fc36(
    *,
    ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
    region: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b806730b2e3d85d7530eb3a7761492a4600e5bbdfdb839d29dae41e41b362476(
    *,
    domain_name: typing.Optional[builtins.str] = None,
    ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
    kms_policy_document: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1b0181205001e0daa042d78d18fe8d5325e5c0b3292546c75de8da725399ad6c(
    *,
    ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f05f5ee314e82552aae02e8a14cfd272bb6288ddfa3db3a136edf0b694fc8f04(
    *,
    cross_region_s3_restore_sources_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.CrossRegionS3RestoreSourcesAccessProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    kms_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.KmsAccessProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    managed_s3_backup_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.ManagedS3BackupAccessProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    managed_services_ipv4_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
    resource_gateway_arn: typing.Optional[builtins.str] = None,
    s3_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.S3AccessProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    service_network_arn: typing.Optional[builtins.str] = None,
    service_network_endpoint: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.ServiceNetworkEndpointProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    sts_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.StsAccessProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    zero_etl_access: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnOdbNetwork.ZeroEtlAccessProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f9ceb49d35946863bf3c3373dfa2beadc7131a98014ab8760b8a753494ebd78d(
    *,
    domain_name: typing.Optional[builtins.str] = None,
    ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
    s3_policy_document: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aa23d13536607858ecb17ec218e9d01d10a09d3dc235be793fb3ac7485d17be1(
    *,
    vpc_endpoint_id: typing.Optional[builtins.str] = None,
    vpc_endpoint_type: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__b8b2d27a4bbe89976fd3a6539cd1af84f9e26990b32fa427f2b176b687cb72a0(
    *,
    domain_name: typing.Optional[builtins.str] = None,
    ipv4_addresses: typing.Optional[typing.Sequence[builtins.str]] = None,
    status: typing.Optional[builtins.str] = None,
    sts_policy_document: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8d8647c7f912887ddd8cf379fbed057ec6a564b3495caa039b6697c1b5aa3e9e(
    *,
    cidr: typing.Optional[builtins.str] = None,
    status: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__41648888050cc85bcebe5a38dc9918a297404cec697643f0d6d43e8c7feb6ea8(
    *,
    availability_zone: typing.Optional[builtins.str] = None,
    availability_zone_id: typing.Optional[builtins.str] = None,
    backup_subnet_cidr: typing.Optional[builtins.str] = None,
    client_subnet_cidr: typing.Optional[builtins.str] = None,
    cross_region_s3_restore_sources: typing.Optional[typing.Sequence[builtins.str]] = None,
    custom_domain_name: typing.Optional[builtins.str] = None,
    default_dns_prefix: typing.Optional[builtins.str] = None,
    delete_associated_resources: typing.Optional[typing.Union[builtins.bool, _aws_cdk_0cae9daa.IResolvable]] = None,
    display_name: typing.Optional[builtins.str] = None,
    kms_access: typing.Optional[builtins.str] = None,
    kms_policy_document: typing.Optional[builtins.str] = None,
    s3_access: typing.Optional[builtins.str] = None,
    s3_policy_document: typing.Optional[builtins.str] = None,
    sts_access: typing.Optional[builtins.str] = None,
    sts_policy_document: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
    zero_etl_access: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cf0303fdbabd342a7442eedc20c217c961164af3d96d803130ec699ce6cf84d0(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    additional_peer_network_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
    display_name: typing.Optional[builtins.str] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    peer_network_id: typing.Optional[builtins.str] = None,
    peer_network_route_table_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__71634217fabaa9fdeeb3b6936b0b0dbfb0fa7bf82bc155a002f7a1a5d503784d(
    resource: _aws_odb_a2fc65b3.IOdbPeeringConnectionRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c1141e5f59d4c3840f2aa56b777a97bf3e009ee928e5ca90e05fcc3d376d87f5(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3c607296b85b8e34cc1971180744ea86ab063bf6e70311b45f2a5e22464c0506(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__fdee86eadecbb57db0a54818b6bf117c40239d065452a626ca98bb6f57e734f3(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__be8b3690a5b92ba19ccadca1d0fbda9304d4e8efd29fee0b9118c09a792a08da(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__8e5c2d7c7680dd80443dde7963eb8b7ebf34b6b63b1c6c155d7867956062438a(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9fefb4bfab3abcea0bd112930eb81eda4161508620e9868a51c31460a3bc6124(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9ab942a64178d4b44a12a7c4d77ac39a95872d25a99449973520d474cd6d4cbc(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__36924cc18a5ef3db750d5231afdfca833233f6d260ff64fc44bf2a36cbb5d1ba(
    value: typing.Optional[typing.List[builtins.str]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e52d668f36d0789e49c0196d151e22c497a4f1c0a77cff71369f51481f5725dc(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cb14f6a041f61647a57988c9818fe08cae77494cecfe8f526e6f77c42849303b(
    *,
    additional_peer_network_cidrs: typing.Optional[typing.Sequence[builtins.str]] = None,
    display_name: typing.Optional[builtins.str] = None,
    odb_network_id: typing.Optional[builtins.str] = None,
    peer_network_id: typing.Optional[builtins.str] = None,
    peer_network_route_table_ids: typing.Optional[typing.Sequence[builtins.str]] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
