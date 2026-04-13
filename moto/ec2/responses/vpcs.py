from moto.core.responses import ActionResult, EmptyResult
from moto.core.utils import camelcase_to_underscores
from moto.ec2.utils import add_tag_specification

from ..models.managed_prefixes import ManagedPrefixList
from ._base_response import EC2BaseResponse


class VPCs(EC2BaseResponse):
    def create_default_vpc(self) -> ActionResult:
        vpc = self.ec2_backend.create_default_vpc()
        result = {"Vpc": vpc}
        return ActionResult(result)

    def create_vpc(self) -> ActionResult:
        cidr_block = self._get_param("CidrBlock")
        tags = self._get_param("TagSpecifications", [])
        instance_tenancy = self._get_param("InstanceTenancy", if_none="default")
        amazon_provided_ipv6_cidr_block = self._get_param(
            "AmazonProvidedIpv6CidrBlock", False
        )
        ipv6_cidr_block_network_border_group = self._get_param(
            "Ipv6CidrBlockNetworkBorderGroup"
        )
        # if network group is not specified, use the region of the VPC
        if not ipv6_cidr_block_network_border_group:
            ipv6_cidr_block_network_border_group = self.region
        if tags:
            tags = tags[0].get("Tags")
        vpc = self.ec2_backend.create_vpc(
            cidr_block,
            instance_tenancy,
            amazon_provided_ipv6_cidr_block=amazon_provided_ipv6_cidr_block,
            ipv6_cidr_block_network_border_group=ipv6_cidr_block_network_border_group,
            tags=tags,
        )
        result = {"Vpc": vpc}
        return ActionResult(result)

    def delete_vpc(self) -> ActionResult:
        vpc_id = self._get_param("VpcId")
        self.ec2_backend.delete_vpc(vpc_id)
        return EmptyResult()

    def describe_vpcs(self) -> ActionResult:
        self.error_on_dryrun()
        vpc_ids = self._get_param("VpcIds", [])
        filters = self._filters_from_querystring()
        vpcs = self.ec2_backend.describe_vpcs(vpc_ids=vpc_ids, filters=filters)
        result = {"Vpcs": vpcs}
        return ActionResult(result)

    def modify_vpc_tenancy(self) -> ActionResult:
        pass

    def describe_vpc_attribute(self) -> ActionResult:
        pass

    def describe_vpc_classic_link_dns_support(self) -> ActionResult:
        pass

    def enable_vpc_classic_link_dns_support(self) -> ActionResult:
        pass

    def disable_vpc_classic_link_dns_support(self) -> ActionResult:
        pass

    def describe_vpc_classic_link(self) -> ActionResult:
        pass

    def enable_vpc_classic_link(self) -> ActionResult:
        pass

    def disable_vpc_classic_link(self) -> ActionResult:
        pass

    def modify_vpc_attribute(self) -> ActionResult:
        pass

    def associate_vpc_cidr_block(self) -> ActionResult:
        vpc_id = self._get_param("VpcId")
        amazon_provided_ipv6_cidr_blocks = self._get_param(
            "AmazonProvidedIpv6CidrBlock"
        )
        # todo test on AWS if can create an association for IPV4 and IPV6 in the same call?
        cidr_block = (
            self._get_param("CidrBlock")
            if not amazon_provided_ipv6_cidr_blocks
            else None
        )
        association = self.ec2_backend.associate_vpc_cidr_block(
            vpc_id, cidr_block, amazon_provided_ipv6_cidr_blocks
        )
        result = {"VpcId": vpc_id}
        if not amazon_provided_ipv6_cidr_blocks:
            result["CidrBlockAssociation"] = {
                "AssociationId": association["association_id"],
                "CidrBlock": association["cidr_block"],
                "CidrBlockState": {"State": "associating"},
            }
        else:
            result["Ipv6CidrBlockAssociation"] = {
                "AssociationId": association["association_id"],
                "Ipv6CidrBlock": association["cidr_block"],
                "Ipv6CidrBlockState": {"State": "associating"},
                "NetworkBorderGroup": association.get(
                    "ipv6_cidr_block_network_border_group"
                ),
                "Ipv6Pool": association.get("ipv6_pool"),
            }
        return ActionResult(result)

    def disassociate_vpc_cidr_block(self) -> ActionResult:
        pass

    def create_vpc_endpoint(self) -> ActionResult:
        vpc_id = self._get_param("VpcId")
        service_name = self._get_param("ServiceName")
        route_table_ids = self._get_param("RouteTableIds", [])
        subnet_ids = self._get_param("SubnetIds", [])
        endpoint_type = self._get_param("VpcEndpointType")
        policy_document = self._get_param("PolicyDocument")
        client_token = self._get_param("ClientToken")
        private_dns_enabled = self._get_bool_param("PrivateDnsEnabled", if_none=True)
        security_group_ids = self._get_param("SecurityGroupIds", [])

        tags = add_tag_specification(self._get_param("TagSpecifications", []))
        vpc_end_point = self.ec2_backend.create_vpc_endpoint(
            vpc_id=vpc_id,
            service_name=service_name,
            endpoint_type=endpoint_type,
            policy_document=policy_document,
            route_table_ids=route_table_ids,
            subnet_ids=subnet_ids,
            client_token=client_token,
            security_group_ids=security_group_ids,
            tags=tags,
            private_dns_enabled=private_dns_enabled,
        )
        result = {"VpcEndpoint": vpc_end_point}
        return ActionResult(result)

    def modify_vpc_endpoint(self) -> ActionResult:
        pass

    def describe_vpc_endpoint_services(self) -> ActionResult:
        pass

    def describe_vpc_endpoints(self) -> ActionResult:
        vpc_end_points_ids = self._get_param("VpcEndpointIds", [])
        filters = self._filters_from_querystring()
        vpc_end_points = self.ec2_backend.describe_vpc_endpoints(
            vpc_end_point_ids=vpc_end_points_ids, filters=filters
        )
        result = {"VpcEndpoints": vpc_end_points}
        return ActionResult(result)

    def delete_vpc_endpoints(self) -> ActionResult:
        pass

    def create_managed_prefix_list(self) -> ActionResult:
        address_family = self._get_param("AddressFamily")
        max_entries = self._get_param("MaxEntries")
        prefix_list_name = self._get_param("PrefixListName")
        entry = self._get_param("Entries", [])

        tags = self._parse_tag_specification().get("prefix-list", {})

        managed_prefix_list = self.ec2_backend.create_managed_prefix_list(
            address_family=address_family,
            entry=entry,
            max_entries=max_entries,
            prefix_list_name=prefix_list_name,
            tags=tags,
        )
        result = {"PrefixList": managed_prefix_list}
        return ActionResult(result)

    def describe_managed_prefix_lists(self) -> ActionResult:
        pass

    def get_managed_prefix_list_entries(self) -> ActionResult:
        pass

    def delete_managed_prefix_list(self) -> ActionResult:
        pass

    def describe_prefix_lists(self) -> ActionResult:
        pass

    def modify_managed_prefix_list(self) -> ActionResult:
        pass
