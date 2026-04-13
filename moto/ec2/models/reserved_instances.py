from __future__ import annotations

import itertools
import random
from typing import Any, cast


class ReservedInstancesOffering(dict[str, Any]):
    """Lightweight container for a Reserved Instance Offering.

    This is a simplified representation that captures commonly-used fields
    for testing without modeling full AWS behavior.
    """

    _filter_attributes = {
        "availability-zone": ["AvailabilityZone"],
        "instance-type": ["InstanceType"],
        "product-description": ["ProductDescription"],
        "offering-type": ["OfferingType"],
    }

    def __init__(self, **kwargs: Any):
        super().__init__(**kwargs)

    def get_filter_value(self, filter_name: str) -> Any:
        path = self._filter_attributes.get(filter_name)
        value: Any = self
        if not path:
            # Unknown filter -> don't match
            return None
        for key in path:
            value = (value or {}).get(key)
        return value


class ReservedInstancesBackend:
    """Backend mixin to support DescribeReservedInstancesOfferings.

    We generate a small, static set of offerings per region/zone to make
    local tests useful while keeping scope limited.
    """

    _ri_offerings_generated: bool = False
    _ri_offerings: dict[str, list[ReservedInstancesOffering]]

    def _ensure_reserved_offerings(self) -> None:
        pass

    def describe_reserved_instances_offerings(
        self, filters: dict[str, list[str]] | None = None
    ) -> list[dict[str, Any]]:
        pass
