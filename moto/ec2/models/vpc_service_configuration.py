from typing import Any, Optional

from moto.core.common_models import CloudFormationModel
from moto.moto_api._internal import mock_random

from ..exceptions import UnknownVpcEndpointService
from .core import TaggedEC2Resource


class VPCServiceConfiguration(TaggedEC2Resource, CloudFormationModel):
    def __init__(
        self,
        load_balancers: list[Any],
        region: str,
        acceptance_required: bool,
        private_dns_name: str,
        supported_regions: list[str],
        ec2_backend: Any,
    ):
        self.id = f"vpce-svc-{mock_random.get_random_hex(length=8)}"
        self.service_name = f"com.amazonaws.vpce.{region}.{self.id}"
        self.service_state = "Available"

        self.availability_zones = []
        for lb in load_balancers:
            for subnet in lb.subnets:
                self.availability_zones.append(subnet.availability_zone)

        self.gateway_load_balancer_arns = []
        self.network_load_balancer_arns = []
        self._service_type_name = "Interface"
        for lb in load_balancers:
            if lb.type == "network":
                self._service_type_name = "Interface"
                self.network_load_balancer_arns.append(lb.arn)
            else:
                self._service_type_name = "Gateway"
                self.gateway_load_balancer_arns.append(lb.arn)

        self.acceptance_required = acceptance_required
        self.manages_vpc_endpoints = False
        self.private_dns_name = private_dns_name
        self.endpoint_dns_name = f"{self.id}.{region}.vpce.amazonaws.com"
        self._supported_region_names = supported_regions

        self.principals: list[str] = []
        self.ec2_backend = ec2_backend

    @property
    def service_id(self) -> str:
        pass

    @property
    def service_type(self) -> list[dict[str, str]]:
        pass

    @property
    def base_endpoint_dns_names(self) -> list[str]:
        pass

    @property
    def private_dns_name_configuration(self) -> dict[str, str]:
        pass

    @property
    def supported_regions(self) -> list[dict[str, str]]:
        pass

    def to_dict(self) -> dict[str, Any]:
        return {
            "AcceptanceRequired": self.acceptance_required,
            "AvailabilityZones": self.availability_zones,
            "BaseEndpointDnsNames": [self.endpoint_dns_name],
            "ManagesVpcEndpoints": self.manages_vpc_endpoints,
            "Owner": self.ec2_backend.account_id,
            "PrivateDnsName": self.private_dns_name,
            "PrivateDnsNames": [{"PrivateDnsName": self.private_dns_name}],
            "ServiceId": self.id,
            "ServiceName": self.service_name,
            "ServiceType": [{"ServiceType": self._service_type_name}],
            "VpcEndpointPolicySupported": True,
        }


class VPCServiceConfigurationBackend:
    def __init__(self) -> None:
        self.configurations: dict[str, VPCServiceConfiguration] = {}

    @property
    def elbv2_backend(self) -> Any:  # type: ignore[misc]
        pass

    def get_vpc_endpoint_service(
        self, resource_id: str
    ) -> Optional[VPCServiceConfiguration]:
        return self.configurations.get(resource_id)

    def create_vpc_endpoint_service_configuration(
        self,
        lb_arns: list[Any],
        acceptance_required: bool,
        private_dns_name: str,
        tags: list[dict[str, str]],
        supported_regions: list[str],
    ) -> VPCServiceConfiguration:
        pass

    def describe_vpc_endpoint_service_configurations(
        self, service_ids: Optional[list[str]]
    ) -> list[VPCServiceConfiguration]:
        """
        The Filters, MaxResults, NextToken parameters are not yet implemented
        """
        pass

    def delete_vpc_endpoint_service_configurations(
        self, service_ids: list[str]
    ) -> list[str]:
        pass

    def describe_vpc_endpoint_service_permissions(self, service_id: str) -> list[str]:
        """
        The Filters, MaxResults, NextToken parameters are not yet implemented
        """
        pass

    def modify_vpc_endpoint_service_permissions(
        self, service_id: str, add_principals: list[str], remove_principals: list[str]
    ) -> None:
        pass

    def modify_vpc_endpoint_service_configuration(
        self,
        service_id: str,
        acceptance_required: Optional[str],
        private_dns_name: Optional[str],
        add_network_lbs: list[str],
        remove_network_lbs: list[str],
        add_gateway_lbs: list[str],
        remove_gateway_lbs: list[str],
        add_supported_regions: list[str],
        remove_supported_regions: list[str],
    ) -> None:
        """
        The following parameters are not yet implemented: RemovePrivateDnsName
        """
        pass
