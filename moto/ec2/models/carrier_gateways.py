from typing import Any, Optional

from moto.utilities.utils import filter_resources

from ..exceptions import InvalidCarrierGatewayID, InvalidVPCIdError
from ..utils import random_carrier_gateway_id
from .core import TaggedEC2Resource


class CarrierGateway(TaggedEC2Resource):
    def __init__(
        self, ec2_backend: Any, vpc_id: str, tags: Optional[dict[str, str]] = None
    ):
        self.id = random_carrier_gateway_id()
        self.ec2_backend = ec2_backend
        self.vpc_id = vpc_id
        self.state = "available"
        self.add_tags(tags or {})

    @property
    def physical_resource_id(self) -> str:
        pass

    @property
    def owner_id(self) -> str:
        pass


class CarrierGatewayBackend:
    def __init__(self) -> None:
        self.carrier_gateways: dict[str, CarrierGateway] = {}

    def create_carrier_gateway(
        self, vpc_id: str, tags: Optional[dict[str, str]] = None
    ) -> CarrierGateway:
        pass

    def delete_carrier_gateway(self, gateway_id: str) -> CarrierGateway:
        pass

    def describe_carrier_gateways(
        self, ids: Optional[list[str]] = None, filters: Any = None
    ) -> list[CarrierGateway]:
        pass
