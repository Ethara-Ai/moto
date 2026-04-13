from moto.core.responses import ActionResult
from moto.ec2.utils import add_tag_specification

from ._base_response import EC2BaseResponse


class CarrierGateway(EC2BaseResponse):
    def create_carrier_gateway(self) -> ActionResult:
        pass

    def delete_carrier_gateway(self) -> ActionResult:
        pass

    def describe_carrier_gateways(self) -> ActionResult:
        pass
