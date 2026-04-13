from moto.core.responses import ActionResult
from moto.ec2.utils import add_tag_specification

from ._base_response import EC2BaseResponse


class EgressOnlyInternetGateway(EC2BaseResponse):
    def create_egress_only_internet_gateway(self) -> ActionResult:
        pass

    def describe_egress_only_internet_gateways(self) -> ActionResult:
        pass

    def delete_egress_only_internet_gateway(self) -> ActionResult:
        pass
