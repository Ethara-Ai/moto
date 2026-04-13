from moto.core.responses import ActionResult

from ..exceptions import NoLoadBalancersProvided
from ._base_response import EC2BaseResponse


class VPCEndpointServiceConfiguration(EC2BaseResponse):
    def create_vpc_endpoint_service_configuration(self) -> ActionResult:
        pass

    def describe_vpc_endpoint_service_configurations(self) -> ActionResult:
        pass

    def delete_vpc_endpoint_service_configurations(self) -> ActionResult:
        pass

    def describe_vpc_endpoint_service_permissions(self) -> ActionResult:
        pass

    def modify_vpc_endpoint_service_configuration(self) -> ActionResult:
        pass

    def modify_vpc_endpoint_service_permissions(self) -> ActionResult:
        pass
