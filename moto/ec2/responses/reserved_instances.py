from typing import Any

from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class ReservedInstances(EC2BaseResponse):
    def cancel_reserved_instances_listing(self) -> None:
        pass

    def create_reserved_instances_listing(self) -> None:
        pass

    def describe_reserved_instances(self) -> None:
        raise NotImplementedError(
            "ReservedInstances.describe_reserved_instances is not yet implemented"
        )

    def describe_reserved_instances_listings(self) -> None:
        raise NotImplementedError(
            "ReservedInstances.describe_reserved_instances_listings is not yet implemented"
        )

    def describe_reserved_instances_offerings(self) -> ActionResult:
        pass

    def purchase_reserved_instances_offering(self) -> None:
        pass
