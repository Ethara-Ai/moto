from moto.core.responses import ActionResult
from moto.core.utils import get_value

from ._base_response import EC2BaseResponse


class Fleets(EC2BaseResponse):
    def delete_fleets(self) -> ActionResult:
        pass

    def describe_fleet_instances(self) -> ActionResult:
        pass

    def describe_fleets(self) -> ActionResult:
        pass

    def create_fleet(self) -> ActionResult:
        pass
