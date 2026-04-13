from moto.core.responses import ActionResult, EmptyResult
from moto.ec2.exceptions import InvalidParameterValueErrorUnknownAttribute
from moto.ec2.utils import add_tag_specification

from ._base_response import EC2BaseResponse


class ElasticNetworkInterfaces(EC2BaseResponse):
    def create_network_interface(self) -> ActionResult:
        subnet_id = self._get_param("SubnetId")
        private_ip_address = self._get_param("PrivateIpAddress")
        private_ip_addresses = self._get_param("PrivateIpAddresses", [])
        ipv6_addresses = self._get_param("Ipv6Addresses", [])
        ipv6_addresses = [i["Ipv6Address"] for i in ipv6_addresses]
        ipv6_address_count = self._get_int_param("Ipv6AddressCount", 0)
        secondary_ips_count = self._get_param("SecondaryPrivateIpAddressCount")
        groups = self._get_param("Groups", [])
        subnet = self.ec2_backend.get_subnet(subnet_id)
        description = self._get_param("Description")
        tags = add_tag_specification(self._get_param("TagSpecifications", []))

        self.error_on_dryrun()

        eni = self.ec2_backend.create_network_interface(
            subnet,
            private_ip_address,
            private_ip_addresses,
            groups,
            description,
            tags,
            secondary_ips_count=secondary_ips_count,
            ipv6_addresses=ipv6_addresses,
            ipv6_address_count=ipv6_address_count,
        )
        result = {"NetworkInterface": eni}
        return ActionResult(result)

    def delete_network_interface(self) -> ActionResult:
        eni_id = self._get_param("NetworkInterfaceId")

        self.error_on_dryrun()

        self.ec2_backend.delete_network_interface(eni_id)
        return EmptyResult()

    def describe_network_interface_attribute(self) -> ActionResult:
        pass

    def describe_network_interfaces(self) -> ActionResult:
        eni_ids = self._get_param("NetworkInterfaceIds", [])
        filters = self._filters_from_querystring()

        self.error_on_dryrun()

        enis = self.ec2_backend.get_all_network_interfaces(eni_ids, filters)
        result = {"NetworkInterfaces": enis}
        return ActionResult(result)

    def attach_network_interface(self) -> ActionResult:
        pass

    def detach_network_interface(self) -> ActionResult:
        pass

    def modify_network_interface_attribute(self) -> ActionResult:
        pass

    def reset_network_interface_attribute(self) -> str:
        pass

    def assign_private_ip_addresses(self) -> ActionResult:
        pass

    def unassign_private_ip_addresses(self) -> ActionResult:
        pass

    def assign_ipv6_addresses(self) -> ActionResult:
        pass

    def unassign_ipv6_addresses(self) -> ActionResult:
        pass
