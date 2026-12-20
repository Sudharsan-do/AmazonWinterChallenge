r'''
# AWS::ElasticLoadBalancingProxy Construct Library

<!--BEGIN STABILITY BANNER-->---


![cfn-resources: Stable](https://img.shields.io/badge/cfn--resources-stable-success.svg?style=for-the-badge)

> All classes with the `Cfn` prefix in this module ([CFN Resources](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) are always stable and safe to use.

---
<!--END STABILITY BANNER-->

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```python
import aws_cdk.aws_elasticloadbalancingproxy as elasticloadbalancingproxy
```

<!--BEGIN CFNONLY DISCLAIMER-->

There are no official hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet. Here are some suggestions on how to proceed:

* Search [Construct Hub for ElasticLoadBalancingProxy construct libraries](https://constructs.dev/search?q=elasticloadbalancingproxy)
* Use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::ElasticLoadBalancingProxy resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_ElasticLoadBalancingProxy.html) directly.

<!--BEGIN CFNONLY DISCLAIMER-->

There are no hand-written ([L2](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_lib)) constructs for this service yet.
However, you can still use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, and use this service exactly as you would using CloudFormation directly.

For more information on the resources and properties available for this service, see the [CloudFormation documentation for AWS::ElasticLoadBalancingProxy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_ElasticLoadBalancingProxy.html).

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
    import aws_cdk.interfaces.aws_elasticloadbalancingproxy as _aws_elasticloadbalancingproxy_6dacb863
    import constructs as _constructs_77d1e7e8
else:

    _aws_cdk_0cae9daa = _LazyImport("aws_cdk")
    _aws_elasticloadbalancingproxy_6dacb863 = _LazyImport("aws_cdk.interfaces.aws_elasticloadbalancingproxy")
    _constructs_77d1e7e8 = _LazyImport("constructs")


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_elasticloadbalancingproxy_6dacb863.ICertificateAssociationRef)
class CfnCertificateAssociation(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnCertificateAssociation",
):
    '''Resource Type definition for AWS::ElasticLoadBalancingProxy::CertificateAssociation.

    Associates an AWS Certificate Manager (ACM) certificate with an Elastic Load Balancing for Envoy proxy so the proxy can serve TLS with it. If an earlier association of the same proxy and certificate failed, remove it with DisassociateCertificate before creating it again; while the failed association exists, a create reports the resource as already existing.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-certificateassociation.html
    :cloudformationResource: AWS::ElasticLoadBalancingProxy::CertificateAssociation
    :exampleMetadata: fixture=_generated

    Example::

        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
        
        cfn_certificate_association = elasticloadbalancingproxy.CfnCertificateAssociation(self, "MyCfnCertificateAssociation",
            certificate_arn="certificateArn",
            proxy_arn="proxyArn"
        )
    '''

    def __init__(
        self,
        scope: "_constructs_77d1e7e8.Construct",
        id: builtins.str,
        *,
        certificate_arn: builtins.str,
        proxy_arn: builtins.str,
    ) -> None:
        '''Create a new ``AWS::ElasticLoadBalancingProxy::CertificateAssociation``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param certificate_arn: The ARN of the ACM certificate to associate with the proxy. The certificate must be in the same account and Region as the proxy. A certificate from another account fails as not found.
        :param proxy_arn: The ARN of the proxy to associate the certificate with.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__b9ef4f82527978c211f4065c0ef012c39cea8a63e247dd830a26e43a9aaf0ace)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnCertificateAssociationProps(
            certificate_arn=certificate_arn, proxy_arn=proxy_arn
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForCertificateAssociation")
    @builtins.classmethod
    def arn_for_certificate_association(
        cls,
        resource: "_aws_elasticloadbalancingproxy_6dacb863.ICertificateAssociationRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__2bd59c1380c4d9de4039042b4593752b8d57265134f7cf99a85f931836721aed)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForCertificateAssociation", [resource]))

    @jsii.member(jsii_name="isCfnCertificateAssociation")
    @builtins.classmethod
    def is_cfn_certificate_association(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnCertificateAssociation.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5a10b6723e309f1a3e30b30e96e9eef471b60878436f448528117d47cbb75429)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnCertificateAssociation", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__400da7f02fdf9f0f18b8c42ecdac69401e36af3d6ff8460d74ceeb6da6d601e7)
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
            type_hints = cached_type_hints(_typecheckingstub__db539743df89f7c4d8d0d1ee1600ce0b0e9a578ac05827fb250a4ef10c112f61)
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
        '''Identifier of the association.

        The service does not issue an ARN for a certificate association; this value is built from the proxy ARN and the certificate ID so CloudFormation can address the association, and it is not accepted by any service API.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrCertificateId")
    def attr_certificate_id(self) -> builtins.str:
        '''The ID of the ACM certificate, taken from the certificate ARN.

        :cloudformationAttribute: CertificateId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCertificateId"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time the association was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrProxyId")
    def attr_proxy_id(self) -> builtins.str:
        '''The ID of the proxy, taken from the proxy ARN.

        :cloudformationAttribute: ProxyId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProxyId"))

    @builtins.property
    @jsii.member(jsii_name="attrProxyName")
    def attr_proxy_name(self) -> builtins.str:
        '''The name of the proxy, taken from the proxy ARN.

        :cloudformationAttribute: ProxyName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrProxyName"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The status of the association.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="certificateAssociationRef")
    def certificate_association_ref(
        self,
    ) -> "_aws_elasticloadbalancingproxy_6dacb863.CertificateAssociationReference":
        '''A reference to a CertificateAssociation resource.'''
        return typing.cast("_aws_elasticloadbalancingproxy_6dacb863.CertificateAssociationReference", jsii.get(self, "certificateAssociationRef"))

    @builtins.property
    @jsii.member(jsii_name="cfnProperties")
    def _cfn_properties(self) -> typing.Mapping[builtins.str, typing.Any]:
        return typing.cast(typing.Mapping[builtins.str, typing.Any], jsii.get(self, "cfnProperties"))

    @builtins.property
    @jsii.member(jsii_name="cfnPropertyNames")
    def _cfn_property_names(self) -> typing.Mapping[builtins.str, builtins.str]:
        return typing.cast(typing.Mapping[builtins.str, builtins.str], jsii.get(self, "cfnPropertyNames"))

    @builtins.property
    @jsii.member(jsii_name="certificateArn")
    def certificate_arn(self) -> builtins.str:
        '''The ARN of the ACM certificate to associate with the proxy.'''
        return typing.cast(builtins.str, jsii.get(self, "certificateArn"))

    @certificate_arn.setter
    def certificate_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3ba959e2c573d91a35869d3ea5a3dbc4161d96546e02daa76d9fc592c4e533df)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "certificateArn", value)

    @builtins.property
    @jsii.member(jsii_name="proxyArn")
    def proxy_arn(self) -> builtins.str:
        '''The ARN of the proxy to associate the certificate with.'''
        return typing.cast(builtins.str, jsii.get(self, "proxyArn"))

    @proxy_arn.setter
    def proxy_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__0b3c701fcfc388a18827c4b95e3ec39428f206ba3616674afa7825f62eee1de1)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "proxyArn", value)


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnCertificateAssociationProps",
    jsii_struct_bases=[],
    name_mapping={"certificate_arn": "certificateArn", "proxy_arn": "proxyArn"},
)
class CfnCertificateAssociationProps:
    def __init__(
        self,
        *,
        certificate_arn: builtins.str,
        proxy_arn: builtins.str,
    ) -> None:
        '''Properties for defining a ``CfnCertificateAssociation``.

        :param certificate_arn: The ARN of the ACM certificate to associate with the proxy. The certificate must be in the same account and Region as the proxy. A certificate from another account fails as not found.
        :param proxy_arn: The ARN of the proxy to associate the certificate with.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-certificateassociation.html
        :exampleMetadata: fixture=_generated

        Example::

            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
            
            cfn_certificate_association_props = elasticloadbalancingproxy.CfnCertificateAssociationProps(
                certificate_arn="certificateArn",
                proxy_arn="proxyArn"
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__ae478289737b9818291529d1d30e63e6eeb508223fc03513e648b42b4eba90bf)
            check_type(argname="argument certificate_arn", value=certificate_arn, expected_type=type_hints["certificate_arn"])
            check_type(argname="argument proxy_arn", value=proxy_arn, expected_type=type_hints["proxy_arn"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "certificate_arn": certificate_arn,
            "proxy_arn": proxy_arn,
        }

    @builtins.property
    def certificate_arn(self) -> builtins.str:
        '''The ARN of the ACM certificate to associate with the proxy.

        The certificate must be in the same account and Region as the proxy. A certificate from another account fails as not found.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-certificateassociation.html#cfn-elasticloadbalancingproxy-certificateassociation-certificatearn
        '''
        result = self._values.get("certificate_arn")
        assert result is not None, "Required property 'certificate_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def proxy_arn(self) -> builtins.str:
        '''The ARN of the proxy to associate the certificate with.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-certificateassociation.html#cfn-elasticloadbalancingproxy-certificateassociation-proxyarn
        '''
        result = self._values.get("proxy_arn")
        assert result is not None, "Required property 'proxy_arn' is missing"
        return typing.cast(builtins.str, result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnCertificateAssociationProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


@jsii.implements(_aws_cdk_0cae9daa.IInspectable, _aws_elasticloadbalancingproxy_6dacb863.IProxyRef, _aws_cdk_0cae9daa.ITaggableV2)
class CfnProxy(
    _aws_cdk_0cae9daa.CfnResource,
    metaclass=jsii.JSIIMeta,
    jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy",
):
    '''Resource type definition for AWS::ElasticLoadBalancingProxy::Proxy.

    An Elastic Load Balancing for Envoy proxy is a fully managed, scalable Envoy proxy fleet that AWS provisions and operates in your VPC.

    :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html
    :cloudformationResource: AWS::ElasticLoadBalancingProxy::Proxy
    :exampleMetadata: fixture=_generated

    Example::

        from aws_cdk import CfnTag
        # The code below shows an example of how to instantiate this type.
        # The values are placeholders you should change.
        from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
        
        cfn_proxy = elasticloadbalancingproxy.CfnProxy(self, "MyCfnProxy",
            ip_addressing_configuration=elasticloadbalancingproxy.CfnProxy.IpAddressingConfigurationProperty(
                ipv4_addressability="ipv4Addressability",
                ipv6_addressability="ipv6Addressability"
            ),
            name="name",
            proxy_version="proxyVersion",
            role_arn="roleArn",
            security_groups=["securityGroups"],
            subnets=["subnets"],
            type="type",
        
            # the properties below are optional
            attributes=[elasticloadbalancingproxy.CfnProxy.AttributeProperty(
                key="key",
                value="value"
            )],
            configuration_archive=elasticloadbalancingproxy.CfnProxy.ConfigurationArchiveProperty(
                configuration_bytes="configurationBytes"
            ),
            configuration_file=elasticloadbalancingproxy.CfnProxy.ConfigurationFileProperty(
                configuration_bytes="configurationBytes"
            ),
            customer_kms_key_arn="customerKmsKeyArn",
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
        ip_addressing_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.IpAddressingConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        name: builtins.str,
        proxy_version: builtins.str,
        role_arn: builtins.str,
        security_groups: typing.Sequence[builtins.str],
        subnets: typing.Sequence[builtins.str],
        type: builtins.str,
        attributes: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.AttributeProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        configuration_archive: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.ConfigurationArchiveProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        configuration_file: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.ConfigurationFileProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        customer_kms_key_arn: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Create a new ``AWS::ElasticLoadBalancingProxy::Proxy``.

        :param scope: Scope in which this resource is defined.
        :param id: Construct identifier for this resource (unique in its scope).
        :param ip_addressing_configuration: The IP addressing configuration of the proxy. This configuration cannot be changed after the proxy is created.
        :param name: The name of the proxy. The name must be unique within your account for the Region.
        :param proxy_version: The version of the proxy software to run.
        :param role_arn: The Amazon Resource Name (ARN) of the IAM role whose permissions the proxy uses when it calls AWS services. The role's trust policy must allow the ELB for Envoy service to assume the role.
        :param security_groups: The IDs of the security groups associated with the proxy.
        :param subnets: The IDs of the subnets the proxy is deployed into. All subnets must belong to the same VPC and must be in distinct Availability Zones.
        :param type: The type of the proxy.
        :param attributes: The configurable attributes of the proxy, as a list of key-value pairs. Attributes you omit are set to their service-assigned defaults, and removing one from your template resets it to its default. Some attributes can be set only at creation; changing one afterward fails and leaves the proxy unchanged. The AWS WAF setup is one such create-time choice: no web ACL is attached unless you set waf.web_acl_arn at creation to a web ACL you own.
        :param configuration_archive: The configuration archive for the proxy. This is a bundle of the files referenced by the configuration file.
        :param configuration_file: The configuration file for the proxy.
        :param customer_kms_key_arn: The ARN of a customer managed AWS KMS key used to encrypt the proxy's configuration. Omit it to use a key owned by the service.
        :param tags: The tags assigned to the proxy.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__44b04cfbee44c633b64cf07c7d8012615571f0690b7fab9b8af43d1a2298949d)
            check_type(argname="argument scope", value=scope, expected_type=type_hints["scope"])
            check_type(argname="argument id", value=id, expected_type=type_hints["id"])
        props = CfnProxyProps(
            ip_addressing_configuration=ip_addressing_configuration,
            name=name,
            proxy_version=proxy_version,
            role_arn=role_arn,
            security_groups=security_groups,
            subnets=subnets,
            type=type,
            attributes=attributes,
            configuration_archive=configuration_archive,
            configuration_file=configuration_file,
            customer_kms_key_arn=customer_kms_key_arn,
            tags=tags,
        )

        jsii.create(self.__class__, self, [scope, id, props])

    @jsii.member(jsii_name="arnForProxy")
    @builtins.classmethod
    def arn_for_proxy(
        cls,
        resource: "_aws_elasticloadbalancingproxy_6dacb863.IProxyRef",
    ) -> builtins.str:
        '''
        :param resource: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__aa4dfa1b28f62cbd91648283bf3d0da987f0bc190f3e9c3d5b7a1f6813e0def2)
            check_type(argname="argument resource", value=resource, expected_type=type_hints["resource"])
        return typing.cast(builtins.str, jsii.sinvoke(cls, "arnForProxy", [resource]))

    @jsii.member(jsii_name="isCfnProxy")
    @builtins.classmethod
    def is_cfn_proxy(cls, x: typing.Any) -> builtins.bool:
        '''Checks whether the given object is a CfnProxy.

        :param x: -
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__3e3841bc0de60ae0520bc71cf170e0dc44a6bac37369459b784e4f623e26d007)
            check_type(argname="argument x", value=x, expected_type=type_hints["x"])
        return typing.cast(builtins.bool, jsii.sinvoke(cls, "isCfnProxy", [x]))

    @jsii.member(jsii_name="inspect")
    def inspect(self, inspector: "_aws_cdk_0cae9daa.TreeInspector") -> None:
        '''Examines the CloudFormation resource and discloses attributes.

        :param inspector: tree inspector to collect and process attributes.
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bbb0b550d679e44234341ac800c931c68eeba2cdd4c6f69ba076ecda9208c8a4)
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
            type_hints = cached_type_hints(_typecheckingstub__3e33c4c2ef64faf80c53eace85ce58952a3e1fdf6aec7eda837706cfd2a88158)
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
        '''The Amazon Resource Name (ARN) of the proxy.

        :cloudformationAttribute: Arn
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrArn"))

    @builtins.property
    @jsii.member(jsii_name="attrAvailabilityZones")
    def attr_availability_zones(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''The subnets the proxy is deployed into, together with their Availability Zones.

        :cloudformationAttribute: AvailabilityZones
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrAvailabilityZones"))

    @builtins.property
    @jsii.member(jsii_name="attrConfigurationMetadata")
    def attr_configuration_metadata(self) -> "_aws_cdk_0cae9daa.IResolvable":
        '''Metadata describing the currently applied proxy configuration.

        :cloudformationAttribute: ConfigurationMetadata
        '''
        return typing.cast("_aws_cdk_0cae9daa.IResolvable", jsii.get(self, "attrConfigurationMetadata"))

    @builtins.property
    @jsii.member(jsii_name="attrConfigurationMetadataConfigArchiveHash")
    def attr_configuration_metadata_config_archive_hash(self) -> builtins.str:
        '''The hash of the currently applied configuration archive.

        Absent when the proxy does not have a configuration archive.

        :cloudformationAttribute: ConfigurationMetadata.ConfigArchiveHash
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrConfigurationMetadataConfigArchiveHash"))

    @builtins.property
    @jsii.member(jsii_name="attrConfigurationMetadataConfigArchiveLastUpdatedAt")
    def attr_configuration_metadata_config_archive_last_updated_at(
        self,
    ) -> builtins.str:
        '''The time when the configuration archive was last updated.

        :cloudformationAttribute: ConfigurationMetadata.ConfigArchiveLastUpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrConfigurationMetadataConfigArchiveLastUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrConfigurationMetadataConfigFileHash")
    def attr_configuration_metadata_config_file_hash(self) -> builtins.str:
        '''The hash of the currently applied configuration file.

        :cloudformationAttribute: ConfigurationMetadata.ConfigFileHash
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrConfigurationMetadataConfigFileHash"))

    @builtins.property
    @jsii.member(jsii_name="attrConfigurationMetadataConfigFileLastUpdatedAt")
    def attr_configuration_metadata_config_file_last_updated_at(self) -> builtins.str:
        '''The time when the configuration file was last updated.

        :cloudformationAttribute: ConfigurationMetadata.ConfigFileLastUpdatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrConfigurationMetadataConfigFileLastUpdatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrCreatedAt")
    def attr_created_at(self) -> builtins.str:
        '''The time when the proxy was created.

        :cloudformationAttribute: CreatedAt
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrCreatedAt"))

    @builtins.property
    @jsii.member(jsii_name="attrDnsName")
    def attr_dns_name(self) -> builtins.str:
        '''The public DNS name of the proxy.

        :cloudformationAttribute: DnsName
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrDnsName"))

    @builtins.property
    @jsii.member(jsii_name="attrStatus")
    def attr_status(self) -> builtins.str:
        '''The current status of the proxy.

        :cloudformationAttribute: Status
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrStatus"))

    @builtins.property
    @jsii.member(jsii_name="attrVpcId")
    def attr_vpc_id(self) -> builtins.str:
        '''The ID of the VPC that contains the proxy.

        :cloudformationAttribute: VpcId
        '''
        return typing.cast(builtins.str, jsii.get(self, "attrVpcId"))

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
    @jsii.member(jsii_name="proxyRef")
    def proxy_ref(self) -> "_aws_elasticloadbalancingproxy_6dacb863.ProxyReference":
        '''A reference to a Proxy resource.'''
        return typing.cast("_aws_elasticloadbalancingproxy_6dacb863.ProxyReference", jsii.get(self, "proxyRef"))

    @builtins.property
    @jsii.member(jsii_name="ipAddressingConfiguration")
    def ip_addressing_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.IpAddressingConfigurationProperty"]:
        '''The IP addressing configuration of the proxy.'''
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.IpAddressingConfigurationProperty"], jsii.get(self, "ipAddressingConfiguration"))

    @ip_addressing_configuration.setter
    def ip_addressing_configuration(
        self,
        value: typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.IpAddressingConfigurationProperty"],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__bdbd9b4353e7975e5eaae94af26b41b5c8aed09d0a305e40033920944fc92dc5)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "ipAddressingConfiguration", value)

    @builtins.property
    @jsii.member(jsii_name="name")
    def name(self) -> builtins.str:
        '''The name of the proxy.'''
        return typing.cast(builtins.str, jsii.get(self, "name"))

    @name.setter
    def name(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e2a91a244f594e2988d0c9e9add9fa5989710f382dff5a5e43827ced6529355b)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "name", value)

    @builtins.property
    @jsii.member(jsii_name="proxyVersion")
    def proxy_version(self) -> builtins.str:
        '''The version of the proxy software to run.'''
        return typing.cast(builtins.str, jsii.get(self, "proxyVersion"))

    @proxy_version.setter
    def proxy_version(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e702d62e51c1cbae2c6611b4f9a862a4bf8273739e5f935f26a9575417221931)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "proxyVersion", value)

    @builtins.property
    @jsii.member(jsii_name="roleArn")
    def role_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the IAM role whose permissions the proxy uses when it calls AWS services.'''
        return typing.cast(builtins.str, jsii.get(self, "roleArn"))

    @role_arn.setter
    def role_arn(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__726328199e9d7a74c93f4a0c713d06d6074b712530e7a2d4f7ae78034d42a947)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "roleArn", value)

    @builtins.property
    @jsii.member(jsii_name="securityGroups")
    def security_groups(self) -> typing.List[builtins.str]:
        '''The IDs of the security groups associated with the proxy.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "securityGroups"))

    @security_groups.setter
    def security_groups(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__e33cd55cb460eb3195762d3f0e242807710d67cc84dd00f6788e80ce9995facd)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "securityGroups", value)

    @builtins.property
    @jsii.member(jsii_name="subnets")
    def subnets(self) -> typing.List[builtins.str]:
        '''The IDs of the subnets the proxy is deployed into.'''
        return typing.cast(typing.List[builtins.str], jsii.get(self, "subnets"))

    @subnets.setter
    def subnets(self, value: typing.List[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__7307cab90bb30ab2bbf1dc059b7b95c966a910face5ad14eef616d19fe73f5af)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "subnets", value)

    @builtins.property
    @jsii.member(jsii_name="type")
    def type(self) -> builtins.str:
        '''The type of the proxy.'''
        return typing.cast(builtins.str, jsii.get(self, "type"))

    @type.setter
    def type(self, value: builtins.str) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__5226e0fa4086e713ae54f6c8c6625584cef0e18f358fa127de70599fd5d707e4)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "type", value)

    @builtins.property
    @jsii.member(jsii_name="attributes")
    def attributes(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.AttributeProperty"]]]]:
        '''The configurable attributes of the proxy, as a list of key-value pairs.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.AttributeProperty"]]]], jsii.get(self, "attributes"))

    @attributes.setter
    def attributes(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.AttributeProperty"]]]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__a599091770d185825467a0f25bf61e5e3182e5ae32bdd50d91f727db91b64adb)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "attributes", value)

    @builtins.property
    @jsii.member(jsii_name="configurationArchive")
    def configuration_archive(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationArchiveProperty"]]:
        '''The configuration archive for the proxy.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationArchiveProperty"]], jsii.get(self, "configurationArchive"))

    @configuration_archive.setter
    def configuration_archive(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationArchiveProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__180cc1e92a1d8db40944cf98753d59b9a5ace7df12849b9837a73381f38fa269)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "configurationArchive", value)

    @builtins.property
    @jsii.member(jsii_name="configurationFile")
    def configuration_file(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationFileProperty"]]:
        '''The configuration file for the proxy.'''
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationFileProperty"]], jsii.get(self, "configurationFile"))

    @configuration_file.setter
    def configuration_file(
        self,
        value: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationFileProperty"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__14edc0e0f62560bc9e9f143fc5547183c95431dd2432d2f9e88109d4616f3e64)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "configurationFile", value)

    @builtins.property
    @jsii.member(jsii_name="customerKmsKeyArn")
    def customer_kms_key_arn(self) -> typing.Optional[builtins.str]:
        '''The ARN of a customer managed AWS KMS key used to encrypt the proxy's configuration.'''
        return typing.cast(typing.Optional[builtins.str], jsii.get(self, "customerKmsKeyArn"))

    @customer_kms_key_arn.setter
    def customer_kms_key_arn(self, value: typing.Optional[builtins.str]) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__eecbdc1fb235b65feab07de287f3aadde81ca17f6561185c12502a546dc36144)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "customerKmsKeyArn", value)

    @builtins.property
    @jsii.member(jsii_name="tags")
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags assigned to the proxy.'''
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], jsii.get(self, "tags"))

    @tags.setter
    def tags(
        self,
        value: typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]],
    ) -> None:
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__c6b1eba6c18893dede30679395ef929659508f4ebd5a6e274fc0a9cd3f655f2a)
            check_type(argname="argument value", value=value, expected_type=type_hints["value"])
        jsii.set(self, "tags", value)

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.AttributeProperty",
        jsii_struct_bases=[],
        name_mapping={"key": "key", "value": "value"},
    )
    class AttributeProperty:
        def __init__(self, *, key: builtins.str, value: builtins.str) -> None:
            '''A configurable proxy attribute.

            Attributes you do not specify are set to their service-assigned default values.

            :param key: The name of the attribute.
            :param value: The value of the attribute.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-attribute.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                attribute_property = elasticloadbalancingproxy.CfnProxy.AttributeProperty(
                    key="key",
                    value="value"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__9010348609e3f8eefe0563228a08bdb741d6cff53ecb5e17dd53c92934446012)
                check_type(argname="argument key", value=key, expected_type=type_hints["key"])
                check_type(argname="argument value", value=value, expected_type=type_hints["value"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "key": key,
                "value": value,
            }

        @builtins.property
        def key(self) -> builtins.str:
            '''The name of the attribute.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-attribute.html#cfn-elasticloadbalancingproxy-proxy-attribute-key
            '''
            result = self._values.get("key")
            assert result is not None, "Required property 'key' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def value(self) -> builtins.str:
            '''The value of the attribute.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-attribute.html#cfn-elasticloadbalancingproxy-proxy-attribute-value
            '''
            result = self._values.get("value")
            assert result is not None, "Required property 'value' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "AttributeProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.ConfigurationArchiveProperty",
        jsii_struct_bases=[],
        name_mapping={"configuration_bytes": "configurationBytes"},
    )
    class ConfigurationArchiveProperty:
        def __init__(self, *, configuration_bytes: builtins.str) -> None:
            '''The configuration archive for the proxy.

            This is a bundle of the files referenced by the configuration file.

            :param configuration_bytes: The base64-encoded contents of the proxy configuration archive. The decoded contents must be a valid ZIP archive with at least one entry. The archive can be at most 10 MB (10,485,760 bytes), with at most 50 entries and at most 50 MB (52,428,800 bytes) of uncompressed content.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationarchive.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                configuration_archive_property = elasticloadbalancingproxy.CfnProxy.ConfigurationArchiveProperty(
                    configuration_bytes="configurationBytes"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__cbc684b5b006ba778cd1a44a53a263935e5f3424da4f456007e339806e3c9fad)
                check_type(argname="argument configuration_bytes", value=configuration_bytes, expected_type=type_hints["configuration_bytes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "configuration_bytes": configuration_bytes,
            }

        @builtins.property
        def configuration_bytes(self) -> builtins.str:
            '''The base64-encoded contents of the proxy configuration archive.

            The decoded contents must be a valid ZIP archive with at least one entry. The archive can be at most 10 MB (10,485,760 bytes), with at most 50 entries and at most 50 MB (52,428,800 bytes) of uncompressed content.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationarchive.html#cfn-elasticloadbalancingproxy-proxy-configurationarchive-configurationbytes
            '''
            result = self._values.get("configuration_bytes")
            assert result is not None, "Required property 'configuration_bytes' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ConfigurationArchiveProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.ConfigurationFileProperty",
        jsii_struct_bases=[],
        name_mapping={"configuration_bytes": "configurationBytes"},
    )
    class ConfigurationFileProperty:
        def __init__(self, *, configuration_bytes: builtins.str) -> None:
            '''The configuration file for the proxy.

            :param configuration_bytes: The base64-encoded contents of the proxy configuration file. The decoded contents must be a valid Envoy bootstrap configuration for the requested proxy version, and can be at most 128 KB (131,072 bytes).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationfile.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                configuration_file_property = elasticloadbalancingproxy.CfnProxy.ConfigurationFileProperty(
                    configuration_bytes="configurationBytes"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0f41f7f58acffbd3afee5161d33d5b57184bc8fe65b2385f4116a29cae7f1a3a)
                check_type(argname="argument configuration_bytes", value=configuration_bytes, expected_type=type_hints["configuration_bytes"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "configuration_bytes": configuration_bytes,
            }

        @builtins.property
        def configuration_bytes(self) -> builtins.str:
            '''The base64-encoded contents of the proxy configuration file.

            The decoded contents must be a valid Envoy bootstrap configuration for the requested proxy version, and can be at most 128 KB (131,072 bytes).

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationfile.html#cfn-elasticloadbalancingproxy-proxy-configurationfile-configurationbytes
            '''
            result = self._values.get("configuration_bytes")
            assert result is not None, "Required property 'configuration_bytes' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ConfigurationFileProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.ConfigurationMetadataProperty",
        jsii_struct_bases=[],
        name_mapping={
            "config_archive_hash": "configArchiveHash",
            "config_archive_last_updated_at": "configArchiveLastUpdatedAt",
            "config_file_hash": "configFileHash",
            "config_file_last_updated_at": "configFileLastUpdatedAt",
        },
    )
    class ConfigurationMetadataProperty:
        def __init__(
            self,
            *,
            config_archive_hash: typing.Optional[builtins.str] = None,
            config_archive_last_updated_at: typing.Optional[builtins.str] = None,
            config_file_hash: typing.Optional[builtins.str] = None,
            config_file_last_updated_at: typing.Optional[builtins.str] = None,
        ) -> None:
            '''Metadata describing the currently applied proxy configuration.

            :param config_archive_hash: The hash of the currently applied configuration archive. Absent when the proxy does not have a configuration archive.
            :param config_archive_last_updated_at: The time when the configuration archive was last updated.
            :param config_file_hash: The hash of the currently applied configuration file.
            :param config_file_last_updated_at: The time when the configuration file was last updated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationmetadata.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                configuration_metadata_property = elasticloadbalancingproxy.CfnProxy.ConfigurationMetadataProperty(
                    config_archive_hash="configArchiveHash",
                    config_archive_last_updated_at="configArchiveLastUpdatedAt",
                    config_file_hash="configFileHash",
                    config_file_last_updated_at="configFileLastUpdatedAt"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__f452b803b42ebc7badecc417d110884d5bc506629df1753ce149d8e01d67c2e6)
                check_type(argname="argument config_archive_hash", value=config_archive_hash, expected_type=type_hints["config_archive_hash"])
                check_type(argname="argument config_archive_last_updated_at", value=config_archive_last_updated_at, expected_type=type_hints["config_archive_last_updated_at"])
                check_type(argname="argument config_file_hash", value=config_file_hash, expected_type=type_hints["config_file_hash"])
                check_type(argname="argument config_file_last_updated_at", value=config_file_last_updated_at, expected_type=type_hints["config_file_last_updated_at"])
            self._values: typing.Dict[builtins.str, typing.Any] = {}
            if config_archive_hash is not None:
                self._values["config_archive_hash"] = config_archive_hash
            if config_archive_last_updated_at is not None:
                self._values["config_archive_last_updated_at"] = config_archive_last_updated_at
            if config_file_hash is not None:
                self._values["config_file_hash"] = config_file_hash
            if config_file_last_updated_at is not None:
                self._values["config_file_last_updated_at"] = config_file_last_updated_at

        @builtins.property
        def config_archive_hash(self) -> typing.Optional[builtins.str]:
            '''The hash of the currently applied configuration archive.

            Absent when the proxy does not have a configuration archive.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationmetadata.html#cfn-elasticloadbalancingproxy-proxy-configurationmetadata-configarchivehash
            '''
            result = self._values.get("config_archive_hash")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def config_archive_last_updated_at(self) -> typing.Optional[builtins.str]:
            '''The time when the configuration archive was last updated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationmetadata.html#cfn-elasticloadbalancingproxy-proxy-configurationmetadata-configarchivelastupdatedat
            '''
            result = self._values.get("config_archive_last_updated_at")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def config_file_hash(self) -> typing.Optional[builtins.str]:
            '''The hash of the currently applied configuration file.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationmetadata.html#cfn-elasticloadbalancingproxy-proxy-configurationmetadata-configfilehash
            '''
            result = self._values.get("config_file_hash")
            return typing.cast(typing.Optional[builtins.str], result)

        @builtins.property
        def config_file_last_updated_at(self) -> typing.Optional[builtins.str]:
            '''The time when the configuration file was last updated.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-configurationmetadata.html#cfn-elasticloadbalancingproxy-proxy-configurationmetadata-configfilelastupdatedat
            '''
            result = self._values.get("config_file_last_updated_at")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "ConfigurationMetadataProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.IpAddressingConfigurationProperty",
        jsii_struct_bases=[],
        name_mapping={
            "ipv4_addressability": "ipv4Addressability",
            "ipv6_addressability": "ipv6Addressability",
        },
    )
    class IpAddressingConfigurationProperty:
        def __init__(
            self,
            *,
            ipv4_addressability: builtins.str,
            ipv6_addressability: builtins.str,
        ) -> None:
            '''The IP addressing configuration of the proxy.

            This configuration cannot be changed after the proxy is created.

            :param ipv4_addressability: The IPv4 addressability of the proxy.
            :param ipv6_addressability: The IPv6 addressability of the proxy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-ipaddressingconfiguration.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                ip_addressing_configuration_property = elasticloadbalancingproxy.CfnProxy.IpAddressingConfigurationProperty(
                    ipv4_addressability="ipv4Addressability",
                    ipv6_addressability="ipv6Addressability"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__0d3e6d9bcb83e77c6d6fe02a159fb6129e9065d001523b5f428d75e723be6f94)
                check_type(argname="argument ipv4_addressability", value=ipv4_addressability, expected_type=type_hints["ipv4_addressability"])
                check_type(argname="argument ipv6_addressability", value=ipv6_addressability, expected_type=type_hints["ipv6_addressability"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "ipv4_addressability": ipv4_addressability,
                "ipv6_addressability": ipv6_addressability,
            }

        @builtins.property
        def ipv4_addressability(self) -> builtins.str:
            '''The IPv4 addressability of the proxy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-ipaddressingconfiguration.html#cfn-elasticloadbalancingproxy-proxy-ipaddressingconfiguration-ipv4addressability
            '''
            result = self._values.get("ipv4_addressability")
            assert result is not None, "Required property 'ipv4_addressability' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def ipv6_addressability(self) -> builtins.str:
            '''The IPv6 addressability of the proxy.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-ipaddressingconfiguration.html#cfn-elasticloadbalancingproxy-proxy-ipaddressingconfiguration-ipv6addressability
            '''
            result = self._values.get("ipv6_addressability")
            assert result is not None, "Required property 'ipv6_addressability' is missing"
            return typing.cast(builtins.str, result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "IpAddressingConfigurationProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )

    @jsii.data_type(
        jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxy.SubnetAndZoneProperty",
        jsii_struct_bases=[],
        name_mapping={
            "subnet_id": "subnetId",
            "zone_id": "zoneId",
            "zone_name": "zoneName",
        },
    )
    class SubnetAndZoneProperty:
        def __init__(
            self,
            *,
            subnet_id: builtins.str,
            zone_id: builtins.str,
            zone_name: typing.Optional[builtins.str] = None,
        ) -> None:
            '''A subnet the proxy is deployed into, together with the Availability Zone that contains it.

            :param subnet_id: The ID of the subnet.
            :param zone_id: The ID of the Availability Zone that contains the subnet.
            :param zone_name: The name of the Availability Zone that contains the subnet.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-subnetandzone.html
            :exampleMetadata: fixture=_generated

            Example::

                # The code below shows an example of how to instantiate this type.
                # The values are placeholders you should change.
                from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
                
                subnet_and_zone_property = elasticloadbalancingproxy.CfnProxy.SubnetAndZoneProperty(
                    subnet_id="subnetId",
                    zone_id="zoneId",
                
                    # the properties below are optional
                    zone_name="zoneName"
                )
            '''
            if __debug__:
                type_hints = cached_type_hints(_typecheckingstub__2c6c30bdba5f5276d93460d53b2fb591ab3d8b065bec5049420ef52cb4aad720)
                check_type(argname="argument subnet_id", value=subnet_id, expected_type=type_hints["subnet_id"])
                check_type(argname="argument zone_id", value=zone_id, expected_type=type_hints["zone_id"])
                check_type(argname="argument zone_name", value=zone_name, expected_type=type_hints["zone_name"])
            self._values: typing.Dict[builtins.str, typing.Any] = {
                "subnet_id": subnet_id,
                "zone_id": zone_id,
            }
            if zone_name is not None:
                self._values["zone_name"] = zone_name

        @builtins.property
        def subnet_id(self) -> builtins.str:
            '''The ID of the subnet.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-subnetandzone.html#cfn-elasticloadbalancingproxy-proxy-subnetandzone-subnetid
            '''
            result = self._values.get("subnet_id")
            assert result is not None, "Required property 'subnet_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def zone_id(self) -> builtins.str:
            '''The ID of the Availability Zone that contains the subnet.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-subnetandzone.html#cfn-elasticloadbalancingproxy-proxy-subnetandzone-zoneid
            '''
            result = self._values.get("zone_id")
            assert result is not None, "Required property 'zone_id' is missing"
            return typing.cast(builtins.str, result)

        @builtins.property
        def zone_name(self) -> typing.Optional[builtins.str]:
            '''The name of the Availability Zone that contains the subnet.

            :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-elasticloadbalancingproxy-proxy-subnetandzone.html#cfn-elasticloadbalancingproxy-proxy-subnetandzone-zonename
            '''
            result = self._values.get("zone_name")
            return typing.cast(typing.Optional[builtins.str], result)

        def __eq__(self, rhs: typing.Any) -> builtins.bool:
            return isinstance(rhs, self.__class__) and rhs._values == self._values

        def __ne__(self, rhs: typing.Any) -> builtins.bool:
            return not (rhs == self)

        def __repr__(self) -> str:
            return "SubnetAndZoneProperty(%s)" % ", ".join(
                k + "=" + repr(v) for k, v in self._values.items()
            )


@jsii.data_type(
    jsii_type="aws-cdk-lib.aws_elasticloadbalancingproxy.CfnProxyProps",
    jsii_struct_bases=[],
    name_mapping={
        "ip_addressing_configuration": "ipAddressingConfiguration",
        "name": "name",
        "proxy_version": "proxyVersion",
        "role_arn": "roleArn",
        "security_groups": "securityGroups",
        "subnets": "subnets",
        "type": "type",
        "attributes": "attributes",
        "configuration_archive": "configurationArchive",
        "configuration_file": "configurationFile",
        "customer_kms_key_arn": "customerKmsKeyArn",
        "tags": "tags",
    },
)
class CfnProxyProps:
    def __init__(
        self,
        *,
        ip_addressing_configuration: typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.IpAddressingConfigurationProperty", typing.Dict[builtins.str, typing.Any]]],
        name: builtins.str,
        proxy_version: builtins.str,
        role_arn: builtins.str,
        security_groups: typing.Sequence[builtins.str],
        subnets: typing.Sequence[builtins.str],
        type: builtins.str,
        attributes: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Sequence[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.AttributeProperty", typing.Dict[builtins.str, typing.Any]]]]]] = None,
        configuration_archive: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.ConfigurationArchiveProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        configuration_file: typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.Union["CfnProxy.ConfigurationFileProperty", typing.Dict[builtins.str, typing.Any]]]] = None,
        customer_kms_key_arn: typing.Optional[builtins.str] = None,
        tags: typing.Optional[typing.Sequence[typing.Union["_aws_cdk_0cae9daa.CfnTag", typing.Dict[builtins.str, typing.Any]]]] = None,
    ) -> None:
        '''Properties for defining a ``CfnProxy``.

        :param ip_addressing_configuration: The IP addressing configuration of the proxy. This configuration cannot be changed after the proxy is created.
        :param name: The name of the proxy. The name must be unique within your account for the Region.
        :param proxy_version: The version of the proxy software to run.
        :param role_arn: The Amazon Resource Name (ARN) of the IAM role whose permissions the proxy uses when it calls AWS services. The role's trust policy must allow the ELB for Envoy service to assume the role.
        :param security_groups: The IDs of the security groups associated with the proxy.
        :param subnets: The IDs of the subnets the proxy is deployed into. All subnets must belong to the same VPC and must be in distinct Availability Zones.
        :param type: The type of the proxy.
        :param attributes: The configurable attributes of the proxy, as a list of key-value pairs. Attributes you omit are set to their service-assigned defaults, and removing one from your template resets it to its default. Some attributes can be set only at creation; changing one afterward fails and leaves the proxy unchanged. The AWS WAF setup is one such create-time choice: no web ACL is attached unless you set waf.web_acl_arn at creation to a web ACL you own.
        :param configuration_archive: The configuration archive for the proxy. This is a bundle of the files referenced by the configuration file.
        :param configuration_file: The configuration file for the proxy.
        :param customer_kms_key_arn: The ARN of a customer managed AWS KMS key used to encrypt the proxy's configuration. Omit it to use a key owned by the service.
        :param tags: The tags assigned to the proxy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html
        :exampleMetadata: fixture=_generated

        Example::

            from aws_cdk import CfnTag
            # The code below shows an example of how to instantiate this type.
            # The values are placeholders you should change.
            from aws_cdk import aws_elasticloadbalancingproxy as elasticloadbalancingproxy
            
            cfn_proxy_props = elasticloadbalancingproxy.CfnProxyProps(
                ip_addressing_configuration=elasticloadbalancingproxy.CfnProxy.IpAddressingConfigurationProperty(
                    ipv4_addressability="ipv4Addressability",
                    ipv6_addressability="ipv6Addressability"
                ),
                name="name",
                proxy_version="proxyVersion",
                role_arn="roleArn",
                security_groups=["securityGroups"],
                subnets=["subnets"],
                type="type",
            
                # the properties below are optional
                attributes=[elasticloadbalancingproxy.CfnProxy.AttributeProperty(
                    key="key",
                    value="value"
                )],
                configuration_archive=elasticloadbalancingproxy.CfnProxy.ConfigurationArchiveProperty(
                    configuration_bytes="configurationBytes"
                ),
                configuration_file=elasticloadbalancingproxy.CfnProxy.ConfigurationFileProperty(
                    configuration_bytes="configurationBytes"
                ),
                customer_kms_key_arn="customerKmsKeyArn",
                tags=[CfnTag(
                    key="key",
                    value="value"
                )]
            )
        '''
        if __debug__:
            type_hints = cached_type_hints(_typecheckingstub__de47e0c041a36312e7ad720aeec02154b42585b95e13e43951ff5bc20a328826)
            check_type(argname="argument ip_addressing_configuration", value=ip_addressing_configuration, expected_type=type_hints["ip_addressing_configuration"])
            check_type(argname="argument name", value=name, expected_type=type_hints["name"])
            check_type(argname="argument proxy_version", value=proxy_version, expected_type=type_hints["proxy_version"])
            check_type(argname="argument role_arn", value=role_arn, expected_type=type_hints["role_arn"])
            check_type(argname="argument security_groups", value=security_groups, expected_type=type_hints["security_groups"])
            check_type(argname="argument subnets", value=subnets, expected_type=type_hints["subnets"])
            check_type(argname="argument type", value=type, expected_type=type_hints["type"])
            check_type(argname="argument attributes", value=attributes, expected_type=type_hints["attributes"])
            check_type(argname="argument configuration_archive", value=configuration_archive, expected_type=type_hints["configuration_archive"])
            check_type(argname="argument configuration_file", value=configuration_file, expected_type=type_hints["configuration_file"])
            check_type(argname="argument customer_kms_key_arn", value=customer_kms_key_arn, expected_type=type_hints["customer_kms_key_arn"])
            check_type(argname="argument tags", value=tags, expected_type=type_hints["tags"])
        self._values: typing.Dict[builtins.str, typing.Any] = {
            "ip_addressing_configuration": ip_addressing_configuration,
            "name": name,
            "proxy_version": proxy_version,
            "role_arn": role_arn,
            "security_groups": security_groups,
            "subnets": subnets,
            "type": type,
        }
        if attributes is not None:
            self._values["attributes"] = attributes
        if configuration_archive is not None:
            self._values["configuration_archive"] = configuration_archive
        if configuration_file is not None:
            self._values["configuration_file"] = configuration_file
        if customer_kms_key_arn is not None:
            self._values["customer_kms_key_arn"] = customer_kms_key_arn
        if tags is not None:
            self._values["tags"] = tags

    @builtins.property
    def ip_addressing_configuration(
        self,
    ) -> typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.IpAddressingConfigurationProperty"]:
        '''The IP addressing configuration of the proxy.

        This configuration cannot be changed after the proxy is created.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-ipaddressingconfiguration
        '''
        result = self._values.get("ip_addressing_configuration")
        assert result is not None, "Required property 'ip_addressing_configuration' is missing"
        return typing.cast(typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.IpAddressingConfigurationProperty"], result)

    @builtins.property
    def name(self) -> builtins.str:
        '''The name of the proxy.

        The name must be unique within your account for the Region.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-name
        '''
        result = self._values.get("name")
        assert result is not None, "Required property 'name' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def proxy_version(self) -> builtins.str:
        '''The version of the proxy software to run.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-proxyversion
        '''
        result = self._values.get("proxy_version")
        assert result is not None, "Required property 'proxy_version' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def role_arn(self) -> builtins.str:
        '''The Amazon Resource Name (ARN) of the IAM role whose permissions the proxy uses when it calls AWS services.

        The role's trust policy must allow the ELB for Envoy service to assume the role.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-rolearn
        '''
        result = self._values.get("role_arn")
        assert result is not None, "Required property 'role_arn' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def security_groups(self) -> typing.List[builtins.str]:
        '''The IDs of the security groups associated with the proxy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-securitygroups
        '''
        result = self._values.get("security_groups")
        assert result is not None, "Required property 'security_groups' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def subnets(self) -> typing.List[builtins.str]:
        '''The IDs of the subnets the proxy is deployed into.

        All subnets must belong to the same VPC and must be in distinct Availability Zones.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-subnets
        '''
        result = self._values.get("subnets")
        assert result is not None, "Required property 'subnets' is missing"
        return typing.cast(typing.List[builtins.str], result)

    @builtins.property
    def type(self) -> builtins.str:
        '''The type of the proxy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-type
        '''
        result = self._values.get("type")
        assert result is not None, "Required property 'type' is missing"
        return typing.cast(builtins.str, result)

    @builtins.property
    def attributes(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.AttributeProperty"]]]]:
        '''The configurable attributes of the proxy, as a list of key-value pairs.

        Attributes you omit are set to their service-assigned defaults, and removing one from your template resets it to its default. Some attributes can be set only at creation; changing one afterward fails and leaves the proxy unchanged. The AWS WAF setup is one such create-time choice: no web ACL is attached unless you set waf.web_acl_arn at creation to a web ACL you own.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-attributes
        '''
        result = self._values.get("attributes")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", typing.List[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.AttributeProperty"]]]], result)

    @builtins.property
    def configuration_archive(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationArchiveProperty"]]:
        '''The configuration archive for the proxy.

        This is a bundle of the files referenced by the configuration file.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-configurationarchive
        '''
        result = self._values.get("configuration_archive")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationArchiveProperty"]], result)

    @builtins.property
    def configuration_file(
        self,
    ) -> typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationFileProperty"]]:
        '''The configuration file for the proxy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-configurationfile
        '''
        result = self._values.get("configuration_file")
        return typing.cast(typing.Optional[typing.Union["_aws_cdk_0cae9daa.IResolvable", "CfnProxy.ConfigurationFileProperty"]], result)

    @builtins.property
    def customer_kms_key_arn(self) -> typing.Optional[builtins.str]:
        '''The ARN of a customer managed AWS KMS key used to encrypt the proxy's configuration.

        Omit it to use a key owned by the service.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-customerkmskeyarn
        '''
        result = self._values.get("customer_kms_key_arn")
        return typing.cast(typing.Optional[builtins.str], result)

    @builtins.property
    def tags(self) -> typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]]:
        '''The tags assigned to the proxy.

        :see: http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-elasticloadbalancingproxy-proxy.html#cfn-elasticloadbalancingproxy-proxy-tags
        '''
        result = self._values.get("tags")
        return typing.cast(typing.Optional[typing.List["_aws_cdk_0cae9daa.CfnTag"]], result)

    def __eq__(self, rhs: typing.Any) -> builtins.bool:
        return isinstance(rhs, self.__class__) and rhs._values == self._values

    def __ne__(self, rhs: typing.Any) -> builtins.bool:
        return not (rhs == self)

    def __repr__(self) -> str:
        return "CfnProxyProps(%s)" % ", ".join(
            k + "=" + repr(v) for k, v in self._values.items()
        )


__all__ = [
    "CfnCertificateAssociation",
    "CfnCertificateAssociationProps",
    "CfnProxy",
    "CfnProxyProps",
]

publication.publish()

def _typecheckingstub__b9ef4f82527978c211f4065c0ef012c39cea8a63e247dd830a26e43a9aaf0ace(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    certificate_arn: builtins.str,
    proxy_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2bd59c1380c4d9de4039042b4593752b8d57265134f7cf99a85f931836721aed(
    resource: _aws_elasticloadbalancingproxy_6dacb863.ICertificateAssociationRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5a10b6723e309f1a3e30b30e96e9eef471b60878436f448528117d47cbb75429(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__400da7f02fdf9f0f18b8c42ecdac69401e36af3d6ff8460d74ceeb6da6d601e7(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__db539743df89f7c4d8d0d1ee1600ce0b0e9a578ac05827fb250a4ef10c112f61(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3ba959e2c573d91a35869d3ea5a3dbc4161d96546e02daa76d9fc592c4e533df(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0b3c701fcfc388a18827c4b95e3ec39428f206ba3616674afa7825f62eee1de1(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__ae478289737b9818291529d1d30e63e6eeb508223fc03513e648b42b4eba90bf(
    *,
    certificate_arn: builtins.str,
    proxy_arn: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__44b04cfbee44c633b64cf07c7d8012615571f0690b7fab9b8af43d1a2298949d(
    scope: _constructs_77d1e7e8.Construct,
    id: builtins.str,
    *,
    ip_addressing_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.IpAddressingConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    name: builtins.str,
    proxy_version: builtins.str,
    role_arn: builtins.str,
    security_groups: typing.Sequence[builtins.str],
    subnets: typing.Sequence[builtins.str],
    type: builtins.str,
    attributes: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.AttributeProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    configuration_archive: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.ConfigurationArchiveProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    configuration_file: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.ConfigurationFileProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    customer_kms_key_arn: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__aa4dfa1b28f62cbd91648283bf3d0da987f0bc190f3e9c3d5b7a1f6813e0def2(
    resource: _aws_elasticloadbalancingproxy_6dacb863.IProxyRef,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3e3841bc0de60ae0520bc71cf170e0dc44a6bac37369459b784e4f623e26d007(
    x: typing.Any,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bbb0b550d679e44234341ac800c931c68eeba2cdd4c6f69ba076ecda9208c8a4(
    inspector: _aws_cdk_0cae9daa.TreeInspector,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__3e33c4c2ef64faf80c53eace85ce58952a3e1fdf6aec7eda837706cfd2a88158(
    props: typing.Mapping[builtins.str, typing.Any],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__bdbd9b4353e7975e5eaae94af26b41b5c8aed09d0a305e40033920944fc92dc5(
    value: typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProxy.IpAddressingConfigurationProperty],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e2a91a244f594e2988d0c9e9add9fa5989710f382dff5a5e43827ced6529355b(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e702d62e51c1cbae2c6611b4f9a862a4bf8273739e5f935f26a9575417221931(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__726328199e9d7a74c93f4a0c713d06d6074b712530e7a2d4f7ae78034d42a947(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__e33cd55cb460eb3195762d3f0e242807710d67cc84dd00f6788e80ce9995facd(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__7307cab90bb30ab2bbf1dc059b7b95c966a910face5ad14eef616d19fe73f5af(
    value: typing.List[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__5226e0fa4086e713ae54f6c8c6625584cef0e18f358fa127de70599fd5d707e4(
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__a599091770d185825467a0f25bf61e5e3182e5ae32bdd50d91f727db91b64adb(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.List[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProxy.AttributeProperty]]]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__180cc1e92a1d8db40944cf98753d59b9a5ace7df12849b9837a73381f38fa269(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProxy.ConfigurationArchiveProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__14edc0e0f62560bc9e9f143fc5547183c95431dd2432d2f9e88109d4616f3e64(
    value: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, CfnProxy.ConfigurationFileProperty]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__eecbdc1fb235b65feab07de287f3aadde81ca17f6561185c12502a546dc36144(
    value: typing.Optional[builtins.str],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__c6b1eba6c18893dede30679395ef929659508f4ebd5a6e274fc0a9cd3f655f2a(
    value: typing.Optional[typing.List[_aws_cdk_0cae9daa.CfnTag]],
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__9010348609e3f8eefe0563228a08bdb741d6cff53ecb5e17dd53c92934446012(
    *,
    key: builtins.str,
    value: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__cbc684b5b006ba778cd1a44a53a263935e5f3424da4f456007e339806e3c9fad(
    *,
    configuration_bytes: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0f41f7f58acffbd3afee5161d33d5b57184bc8fe65b2385f4116a29cae7f1a3a(
    *,
    configuration_bytes: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__f452b803b42ebc7badecc417d110884d5bc506629df1753ce149d8e01d67c2e6(
    *,
    config_archive_hash: typing.Optional[builtins.str] = None,
    config_archive_last_updated_at: typing.Optional[builtins.str] = None,
    config_file_hash: typing.Optional[builtins.str] = None,
    config_file_last_updated_at: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__0d3e6d9bcb83e77c6d6fe02a159fb6129e9065d001523b5f428d75e723be6f94(
    *,
    ipv4_addressability: builtins.str,
    ipv6_addressability: builtins.str,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__2c6c30bdba5f5276d93460d53b2fb591ab3d8b065bec5049420ef52cb4aad720(
    *,
    subnet_id: builtins.str,
    zone_id: builtins.str,
    zone_name: typing.Optional[builtins.str] = None,
) -> None:
    """Type checking stubs"""
    pass

def _typecheckingstub__de47e0c041a36312e7ad720aeec02154b42585b95e13e43951ff5bc20a328826(
    *,
    ip_addressing_configuration: typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.IpAddressingConfigurationProperty, typing.Dict[builtins.str, typing.Any]]],
    name: builtins.str,
    proxy_version: builtins.str,
    role_arn: builtins.str,
    security_groups: typing.Sequence[builtins.str],
    subnets: typing.Sequence[builtins.str],
    type: builtins.str,
    attributes: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Sequence[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.AttributeProperty, typing.Dict[builtins.str, typing.Any]]]]]] = None,
    configuration_archive: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.ConfigurationArchiveProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    configuration_file: typing.Optional[typing.Union[_aws_cdk_0cae9daa.IResolvable, typing.Union[CfnProxy.ConfigurationFileProperty, typing.Dict[builtins.str, typing.Any]]]] = None,
    customer_kms_key_arn: typing.Optional[builtins.str] = None,
    tags: typing.Optional[typing.Sequence[typing.Union[_aws_cdk_0cae9daa.CfnTag, typing.Dict[builtins.str, typing.Any]]]] = None,
) -> None:
    """Type checking stubs"""
    pass
