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


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IPublicPremiumRepositoryRef")
class IPublicPremiumRepositoryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PublicPremiumRepository.'''

    @builtins.property
    @jsii.member(jsii_name="publicPremiumRepositoryRef")
    def public_premium_repository_ref(self) -> "PublicPremiumRepositoryReference":
        '''A reference to a PublicPremiumRepository resource.'''
        ...


class _IPublicPremiumRepositoryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PublicPremiumRepository.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IPublicPremiumRepositoryRef"

    @builtins.property
    @jsii.member(jsii_name="publicPremiumRepositoryRef")
    def public_premium_repository_ref(self) -> "PublicPremiumRepositoryReference":
        '''A reference to a PublicPremiumRepository resource.'''
        return typing.cast("PublicPremiumRepositoryReference", jsii.get(self, "publicPremiumRepositoryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPublicPremiumRepositoryRef).__jsii_proxy_class__ = lambda : _IPublicPremiumRepositoryRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IPublicRepositoryRef")
class IPublicRepositoryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PublicRepository.'''

    @builtins.property
    @jsii.member(jsii_name="publicRepositoryRef")
    def public_repository_ref(self) -> "PublicRepositoryReference":
        '''A reference to a PublicRepository resource.'''
        ...


class _IPublicRepositoryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PublicRepository.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IPublicRepositoryRef"

    @builtins.property
    @jsii.member(jsii_name="publicRepositoryRef")
    def public_repository_ref(self) -> "PublicRepositoryReference":
        '''A reference to a PublicRepository resource.'''
        return typing.cast("PublicRepositoryReference", jsii.get(self, "publicRepositoryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPublicRepositoryRef).__jsii_proxy_class__ = lambda : _IPublicRepositoryRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IPullThroughCacheRuleRef")
class IPullThroughCacheRuleRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PullThroughCacheRule.'''

    @builtins.property
    @jsii.member(jsii_name="pullThroughCacheRuleRef")
    def pull_through_cache_rule_ref(self) -> "PullThroughCacheRuleReference":
        '''A reference to a PullThroughCacheRule resource.'''
        ...


class _IPullThroughCacheRuleRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PullThroughCacheRule.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IPullThroughCacheRuleRef"

    @builtins.property
    @jsii.member(jsii_name="pullThroughCacheRuleRef")
    def pull_through_cache_rule_ref(self) -> "PullThroughCacheRuleReference":
        '''A reference to a PullThroughCacheRule resource.'''
        return typing.cast("PullThroughCacheRuleReference", jsii.get(self, "pullThroughCacheRuleRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPullThroughCacheRuleRef).__jsii_proxy_class__ = lambda : _IPullThroughCacheRuleRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IPullTimeUpdateExclusionRef")
class IPullTimeUpdateExclusionRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a PullTimeUpdateExclusion.'''

    @builtins.property
    @jsii.member(jsii_name="pullTimeUpdateExclusionRef")
    def pull_time_update_exclusion_ref(self) -> "PullTimeUpdateExclusionReference":
        '''A reference to a PullTimeUpdateExclusion resource.'''
        ...


class _IPullTimeUpdateExclusionRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a PullTimeUpdateExclusion.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IPullTimeUpdateExclusionRef"

    @builtins.property
    @jsii.member(jsii_name="pullTimeUpdateExclusionRef")
    def pull_time_update_exclusion_ref(self) -> "PullTimeUpdateExclusionReference":
        '''A reference to a PullTimeUpdateExclusion resource.'''
        return typing.cast("PullTimeUpdateExclusionReference", jsii.get(self, "pullTimeUpdateExclusionRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IPullTimeUpdateExclusionRef).__jsii_proxy_class__ = lambda : _IPullTimeUpdateExclusionRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IRegistryPolicyRef")
class IRegistryPolicyRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RegistryPolicy.'''

    @builtins.property
    @jsii.member(jsii_name="registryPolicyRef")
    def registry_policy_ref(self) -> "RegistryPolicyReference":
        '''A reference to a RegistryPolicy resource.'''
        ...


class _IRegistryPolicyRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RegistryPolicy.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IRegistryPolicyRef"

    @builtins.property
    @jsii.member(jsii_name="registryPolicyRef")
    def registry_policy_ref(self) -> "RegistryPolicyReference":
        '''A reference to a RegistryPolicy resource.'''
        return typing.cast("RegistryPolicyReference", jsii.get(self, "registryPolicyRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRegistryPolicyRef).__jsii_proxy_class__ = lambda : _IRegistryPolicyRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.IRegistryScanningConfigurationRef"
)
class IRegistryScanningConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RegistryScanningConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="registryScanningConfigurationRef")
    def registry_scanning_configuration_ref(
        self,
    ) -> "RegistryScanningConfigurationReference":
        '''A reference to a RegistryScanningConfiguration resource.'''
        ...


class _IRegistryScanningConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RegistryScanningConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IRegistryScanningConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="registryScanningConfigurationRef")
    def registry_scanning_configuration_ref(
        self,
    ) -> "RegistryScanningConfigurationReference":
        '''A reference to a RegistryScanningConfiguration resource.'''
        return typing.cast("RegistryScanningConfigurationReference", jsii.get(self, "registryScanningConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRegistryScanningConfigurationRef).__jsii_proxy_class__ = lambda : _IRegistryScanningConfigurationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.IReplicationConfigurationRef"
)
class IReplicationConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a ReplicationConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="replicationConfigurationRef")
    def replication_configuration_ref(self) -> "ReplicationConfigurationReference":
        '''A reference to a ReplicationConfiguration resource.'''
        ...


class _IReplicationConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a ReplicationConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IReplicationConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="replicationConfigurationRef")
    def replication_configuration_ref(self) -> "ReplicationConfigurationReference":
        '''A reference to a ReplicationConfiguration resource.'''
        return typing.cast("ReplicationConfigurationReference", jsii.get(self, "replicationConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IReplicationConfigurationRef).__jsii_proxy_class__ = lambda : _IReplicationConfigurationRefProxy


@jsii.interface(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.IRepositoryCreationTemplateRef"
)
class IRepositoryCreationTemplateRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a RepositoryCreationTemplate.'''

    @builtins.property
    @jsii.member(jsii_name="repositoryCreationTemplateRef")
    def repository_creation_template_ref(self) -> "RepositoryCreationTemplateReference":
        '''A reference to a RepositoryCreationTemplate resource.'''
        ...


class _IRepositoryCreationTemplateRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a RepositoryCreationTemplate.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IRepositoryCreationTemplateRef"

    @builtins.property
    @jsii.member(jsii_name="repositoryCreationTemplateRef")
    def repository_creation_template_ref(self) -> "RepositoryCreationTemplateReference":
        '''A reference to a RepositoryCreationTemplate resource.'''
        return typing.cast("RepositoryCreationTemplateReference", jsii.get(self, "repositoryCreationTemplateRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRepositoryCreationTemplateRef).__jsii_proxy_class__ = lambda : _IRepositoryCreationTemplateRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.IRepositoryRef")
class IRepositoryRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a Repository.'''

    @builtins.property
    @jsii.member(jsii_name="repositoryRef")
    def repository_ref(self) -> "RepositoryReference":
        '''A reference to a Repository resource.'''
        ...


class _IRepositoryRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a Repository.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.IRepositoryRef"

    @builtins.property
    @jsii.member(jsii_name="repositoryRef")
    def repository_ref(self) -> "RepositoryReference":
        '''A reference to a Repository resource.'''
        return typing.cast("RepositoryReference", jsii.get(self, "repositoryRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, IRepositoryRef).__jsii_proxy_class__ = lambda : _IRepositoryRefProxy


@jsii.interface(jsii_type="aws-cdk-lib.interfaces.aws_ecr.ISigningConfigurationRef")
class ISigningConfigurationRef(
    _constructs_77d1e7e8.IConstruct,
    _interfaces_8ca7e747.IEnvironmentAware,
    typing_extensions.Protocol,
):
    '''Indicates that this resource can be referenced as a SigningConfiguration.'''

    @builtins.property
    @jsii.member(jsii_name="signingConfigurationRef")
    def signing_configuration_ref(self) -> "SigningConfigurationReference":
        '''A reference to a SigningConfiguration resource.'''
        ...


class _ISigningConfigurationRefProxy(
    jsii.proxy_for(_constructs_77d1e7e8.IConstruct), # type: ignore[misc]
    jsii.proxy_for(_interfaces_8ca7e747.IEnvironmentAware), # type: ignore[misc]
):
    '''Indicates that this resource can be referenced as a SigningConfiguration.'''

    __jsii_type__: typing.ClassVar[str] = "aws-cdk-lib.interfaces.aws_ecr.ISigningConfigurationRef"

    @builtins.property
    @jsii.member(jsii_name="signingConfigurationRef")
    def signing_configuration_ref(self) -> "SigningConfigurationReference":
        '''A reference to a SigningConfiguration resource.'''
        return typing.cast("SigningConfigurationReference", jsii.get(self, "signingConfigurationRef"))

# Adding a "__jsii_proxy_class__(): typing.Type" function to the interface
typing.cast(typing.Any, ISigningConfigurationRef).__jsii_proxy_class__ = lambda : _ISigningConfigurationRefProxy


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.PublicPremiumRepositoryReference",
    jsii_struct_bases=[],
    name_mapping={
        "public_premium_repository_arn": "publicPremiumRepositoryArn",
        "repository_name": "repositoryName",
    },
)
class PublicPremiumRepositoryReference:
    def __init__(
        self,
        *,
        public_premium_repository_arn: builtins.str,
        repository_name: builtins.str,
    ) -> None:
        '''A reference to a PublicPremiumRepository resource.

        :param public_premium_repository_arn: The ARN of the PublicPremiumRepository resource.
        :param repository_name: The RepositoryName of the PublicPremiumRepository resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            public_premium_repository_reference = interfaces_ecr.PublicPremiumRepositoryReference(
                public_premium_repository_arn="publicPremiumRepositoryArn",
                repository_name="repositoryName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__83e2d1307ff6e19955067625504e4e325ddcf55c21d936850ab4c7c424978023)
            check_type(argname="argument public_premium_repository_arn", value=public_premium_repository_arn, expected_type=type_hints["public_premium_repository_arn"])
            check_type(argname="argument repository_name", value=repository_name, expected_type=type_hints["repository_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "public_premium_repository_arn": public_premium_repository_arn,
            "repository_name": repository_name,
        }

    @builtins.property
    def public_premium_repository_arn(self) -> builtins.str:
        '''The ARN of the PublicPremiumRepository resource.'''
        result = self._values.get("public_premium_repository_arn")
        assert result is not None, "Required property 'public_premium_repository_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def repository_name(self) -> builtins.str:
        '''The RepositoryName of the PublicPremiumRepository resource.'''
        result = self._values.get("repository_name")
        assert result is not None, "Required property 'repository_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PublicPremiumRepositoryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.PublicRepositoryReference",
    jsii_struct_bases=[],
    name_mapping={
        "public_repository_arn": "publicRepositoryArn",
        "repository_name": "repositoryName",
    },
)
class PublicRepositoryReference:
    def __init__(
        self,
        *,
        public_repository_arn: builtins.str,
        repository_name: builtins.str,
    ) -> None:
        '''A reference to a PublicRepository resource.

        :param public_repository_arn: The ARN of the PublicRepository resource.
        :param repository_name: The RepositoryName of the PublicRepository resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            public_repository_reference = interfaces_ecr.PublicRepositoryReference(
                public_repository_arn="publicRepositoryArn",
                repository_name="repositoryName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ebfd2912489ae24385c01d2d04e3310cbb4346432c48a1318317144a875e6a58)
            check_type(argname="argument public_repository_arn", value=public_repository_arn, expected_type=type_hints["public_repository_arn"])
            check_type(argname="argument repository_name", value=repository_name, expected_type=type_hints["repository_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "public_repository_arn": public_repository_arn,
            "repository_name": repository_name,
        }

    @builtins.property
    def public_repository_arn(self) -> builtins.str:
        '''The ARN of the PublicRepository resource.'''
        result = self._values.get("public_repository_arn")
        assert result is not None, "Required property 'public_repository_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def repository_name(self) -> builtins.str:
        '''The RepositoryName of the PublicRepository resource.'''
        result = self._values.get("repository_name")
        assert result is not None, "Required property 'repository_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PublicRepositoryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.PullThroughCacheRuleReference",
    jsii_struct_bases=[],
    name_mapping={"ecr_repository_prefix": "ecrRepositoryPrefix"},
)
class PullThroughCacheRuleReference:
    def __init__(self, *, ecr_repository_prefix: builtins.str) -> None:
        '''A reference to a PullThroughCacheRule resource.

        :param ecr_repository_prefix: The EcrRepositoryPrefix of the PullThroughCacheRule resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            pull_through_cache_rule_reference = interfaces_ecr.PullThroughCacheRuleReference(
                ecr_repository_prefix="ecrRepositoryPrefix"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__145dab6c3bc935d0a97f691c737a910e8ba1300b79792f40d3dfb1008511c177)
            check_type(argname="argument ecr_repository_prefix", value=ecr_repository_prefix, expected_type=type_hints["ecr_repository_prefix"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "ecr_repository_prefix": ecr_repository_prefix,
        }

    @builtins.property
    def ecr_repository_prefix(self) -> builtins.str:
        '''The EcrRepositoryPrefix of the PullThroughCacheRule resource.'''
        result = self._values.get("ecr_repository_prefix")
        assert result is not None, "Required property 'ecr_repository_prefix' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PullThroughCacheRuleReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.PullTimeUpdateExclusionReference",
    jsii_struct_bases=[],
    name_mapping={"principal_arn": "principalArn"},
)
class PullTimeUpdateExclusionReference:
    def __init__(self, *, principal_arn: builtins.str) -> None:
        '''A reference to a PullTimeUpdateExclusion resource.

        :param principal_arn: The PrincipalArn of the PullTimeUpdateExclusion resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            pull_time_update_exclusion_reference = interfaces_ecr.PullTimeUpdateExclusionReference(
                principal_arn="principalArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__330a03e1fa55fb9c9d03472c69de74e957ac563c8d7dc720929d2a24569ea675)
            check_type(argname="argument principal_arn", value=principal_arn, expected_type=type_hints["principal_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "principal_arn": principal_arn,
        }

    @builtins.property
    def principal_arn(self) -> builtins.str:
        '''The PrincipalArn of the PullTimeUpdateExclusion resource.'''
        result = self._values.get("principal_arn")
        assert result is not None, "Required property 'principal_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "PullTimeUpdateExclusionReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.RegistryPolicyReference",
    jsii_struct_bases=[],
    name_mapping={"registry_id": "registryId"},
)
class RegistryPolicyReference:
    def __init__(self, *, registry_id: builtins.str) -> None:
        '''A reference to a RegistryPolicy resource.

        :param registry_id: The RegistryId of the RegistryPolicy resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            registry_policy_reference = interfaces_ecr.RegistryPolicyReference(
                registry_id="registryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__adbdf7f0cd6e663344f70be0b5fa348493a990a080943914514a05cfacf2dc95)
            check_type(argname="argument registry_id", value=registry_id, expected_type=type_hints["registry_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registry_id": registry_id,
        }

    @builtins.property
    def registry_id(self) -> builtins.str:
        '''The RegistryId of the RegistryPolicy resource.'''
        result = self._values.get("registry_id")
        assert result is not None, "Required property 'registry_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RegistryPolicyReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.RegistryScanningConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"registry_id": "registryId"},
)
class RegistryScanningConfigurationReference:
    def __init__(self, *, registry_id: builtins.str) -> None:
        '''A reference to a RegistryScanningConfiguration resource.

        :param registry_id: The RegistryId of the RegistryScanningConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            registry_scanning_configuration_reference = interfaces_ecr.RegistryScanningConfigurationReference(
                registry_id="registryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__1ee207c1cd4e8682993e949b8972b5f14d9e37a776fc2cb20f7fe381aaf8c25d)
            check_type(argname="argument registry_id", value=registry_id, expected_type=type_hints["registry_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registry_id": registry_id,
        }

    @builtins.property
    def registry_id(self) -> builtins.str:
        '''The RegistryId of the RegistryScanningConfiguration resource.'''
        result = self._values.get("registry_id")
        assert result is not None, "Required property 'registry_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RegistryScanningConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.ReplicationConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"registry_id": "registryId"},
)
class ReplicationConfigurationReference:
    def __init__(self, *, registry_id: builtins.str) -> None:
        '''A reference to a ReplicationConfiguration resource.

        :param registry_id: The RegistryId of the ReplicationConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            replication_configuration_reference = interfaces_ecr.ReplicationConfigurationReference(
                registry_id="registryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c47cd53463c588d1b5b205c09185c16a98bbabe3ab9a58d21c9d9c458bc95220)
            check_type(argname="argument registry_id", value=registry_id, expected_type=type_hints["registry_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registry_id": registry_id,
        }

    @builtins.property
    def registry_id(self) -> builtins.str:
        '''The RegistryId of the ReplicationConfiguration resource.'''
        result = self._values.get("registry_id")
        assert result is not None, "Required property 'registry_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "ReplicationConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.RepositoryCreationTemplateReference",
    jsii_struct_bases=[],
    name_mapping={"prefix": "prefix"},
)
class RepositoryCreationTemplateReference:
    def __init__(self, *, prefix: builtins.str) -> None:
        '''A reference to a RepositoryCreationTemplate resource.

        :param prefix: The Prefix of the RepositoryCreationTemplate resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            repository_creation_template_reference = interfaces_ecr.RepositoryCreationTemplateReference(
                prefix="prefix"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__80d0639d93d36d2a80d3b390e50a9eb750e26e65b1ac6939a9416a6455008fac)
            check_type(argname="argument prefix", value=prefix, expected_type=type_hints["prefix"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "prefix": prefix,
        }

    @builtins.property
    def prefix(self) -> builtins.str:
        '''The Prefix of the RepositoryCreationTemplate resource.'''
        result = self._values.get("prefix")
        assert result is not None, "Required property 'prefix' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RepositoryCreationTemplateReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.RepositoryReference",
    jsii_struct_bases=[],
    name_mapping={
        "repository_arn": "repositoryArn",
        "repository_name": "repositoryName",
    },
)
class RepositoryReference:
    def __init__(
        self,
        *,
        repository_arn: builtins.str,
        repository_name: builtins.str,
    ) -> None:
        '''A reference to a Repository resource.

        :param repository_arn: The ARN of the Repository resource.
        :param repository_name: The RepositoryName of the Repository resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            repository_reference = interfaces_ecr.RepositoryReference(
                repository_arn="repositoryArn",
                repository_name="repositoryName"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__66f32cea5ccda62bfe26a5f38558d87cb2981e17b98568d84bbddab158c09060)
            check_type(argname="argument repository_arn", value=repository_arn, expected_type=type_hints["repository_arn"])
            check_type(argname="argument repository_name", value=repository_name, expected_type=type_hints["repository_name"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "repository_arn": repository_arn,
            "repository_name": repository_name,
        }

    @builtins.property
    def repository_arn(self) -> builtins.str:
        '''The ARN of the Repository resource.'''
        result = self._values.get("repository_arn")
        assert result is not None, "Required property 'repository_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def repository_name(self) -> builtins.str:
        '''The RepositoryName of the Repository resource.'''
        result = self._values.get("repository_name")
        assert result is not None, "Required property 'repository_name' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "RepositoryReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.data_type(
    jsii_type="aws-cdk-lib.interfaces.aws_ecr.SigningConfigurationReference",
    jsii_struct_bases=[],
    name_mapping={"registry_id": "registryId"},
)
class SigningConfigurationReference:
    def __init__(self, *, registry_id: builtins.str) -> None:
        '''A reference to a SigningConfiguration resource.

        :param registry_id: The RegistryId of the SigningConfiguration resource.

        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk.interfaces import aws_ecr as interfaces_ecr
            
            signing_configuration_reference = interfaces_ecr.SigningConfigurationReference(
                registry_id="registryId"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7ca5da87623cd8967a68263b6732601acb2deab8aca8c22890cdd5142d8a3a9d)
            check_type(argname="argument registry_id", value=registry_id, expected_type=type_hints["registry_id"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "registry_id": registry_id,
        }

    @builtins.property
    def registry_id(self) -> builtins.str:
        '''The RegistryId of the SigningConfiguration resource.'''
        result = self._values.get("registry_id")
        assert result is not None, "Required property 'registry_id' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "SigningConfigurationReference(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "IPublicPremiumRepositoryRef",
    "IPublicRepositoryRef",
    "IPullThroughCacheRuleRef",
    "IPullTimeUpdateExclusionRef",
    "IRegistryPolicyRef",
    "IRegistryScanningConfigurationRef",
    "IReplicationConfigurationRef",
    "IRepositoryCreationTemplateRef",
    "IRepositoryRef",
    "ISigningConfigurationRef",
    "PublicPremiumRepositoryReference",
    "PublicRepositoryReference",
    "PullThroughCacheRuleReference",
    "PullTimeUpdateExclusionReference",
    "RegistryPolicyReference",
    "RegistryScanningConfigurationReference",
    "ReplicationConfigurationReference",
    "RepositoryCreationTemplateReference",
    "RepositoryReference",
    "SigningConfigurationReference",
]

publication.publish()

def _typecheckingstub__83e2d1307ff6e19955067625504e4e325ddcf55c21d936850ab4c7c424978023(
    *,
    public_premium_repository_arn: builtins.str,
    repository_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ebfd2912489ae24385c01d2d04e3310cbb4346432c48a1318317144a875e6a58(
    *,
    public_repository_arn: builtins.str,
    repository_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__145dab6c3bc935d0a97f691c737a910e8ba1300b79792f40d3dfb1008511c177(
    *,
    ecr_repository_prefix: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__330a03e1fa55fb9c9d03472c69de74e957ac563c8d7dc720929d2a24569ea675(
    *,
    principal_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__adbdf7f0cd6e663344f70be0b5fa348493a990a080943914514a05cfacf2dc95(
    *,
    registry_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__1ee207c1cd4e8682993e949b8972b5f14d9e37a776fc2cb20f7fe381aaf8c25d(
    *,
    registry_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c47cd53463c588d1b5b205c09185c16a98bbabe3ab9a58d21c9d9c458bc95220(
    *,
    registry_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__80d0639d93d36d2a80d3b390e50a9eb750e26e65b1ac6939a9416a6455008fac(
    *,
    prefix: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__66f32cea5ccda62bfe26a5f38558d87cb2981e17b98568d84bbddab158c09060(
    *,
    repository_arn: builtins.str,
    repository_name: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7ca5da87623cd8967a68263b6732601acb2deab8aca8c22890cdd5142d8a3a9d(
    *,
    registry_id: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

for cls in [IPublicPremiumRepositoryRef, IPublicRepositoryRef, IPullThroughCacheRuleRef, IPullTimeUpdateExclusionRef, IRegistryPolicyRef, IRegistryScanningConfigurationRef, IReplicationConfigurationRef, IRepositoryCreationTemplateRef, IRepositoryRef, ISigningConfigurationRef]:
    typing.cast(typing.Any, cls).__protocol_attrs__ = typing.cast(typing.Any, cls).__protocol_attrs__ - set(['__jsii_proxy_class__', '__jsii_type__'])
