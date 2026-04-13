import weakref
from collections import defaultdict
from collections.abc import Iterator
from typing import TYPE_CHECKING, Any, Optional

from moto.core.utils import iso_8601_datetime_with_milliseconds, utcnow
from moto.utilities.utils import filter_resources, merge_multiple_dicts

from ..exceptions import (
    DuplicateTransitGatewayAttachmentError,
    InvalidParameterValueErrorPeeringAttachment,
    InvalidTransitGatewayID,
)
from ..utils import describe_tag_filter, random_transit_gateway_attachment_id
from .core import TaggedEC2Resource
from .vpc_peering_connections import PeeringConnectionStatus

if TYPE_CHECKING:
    from .transit_gateway import TransitGateway
    from .transit_gateway_route_tables import TransitGatewayRouteTable


class TransitGatewayAttachment(TaggedEC2Resource):
    def __init__(
        self,
        backend: Any,
        resource_id: str,
        resource_type: str,
        transit_gateway: "TransitGateway",
        tags: Optional[dict[str, str]] = None,
    ):
        self.ec2_backend = backend
        self._association_data: dict[str, str] = {}
        self.propagation: dict[str, str] = {}
        self.resource_id = resource_id
        self.resource_type = resource_type

        self.id = random_transit_gateway_attachment_id()
        self.transit_gateway_id = transit_gateway.id
        # Attachments are attached to the default RouteTable by default
        self.transit_gateway_route_table = transit_gateway.default_route_table

        self.state = "available"
        self.add_tags(tags or {})

        self._created_at = utcnow()
        self.resource_owner_id = backend.account_id
        self.owner_id = backend.account_id

    @property
    def transit_gateway_attachment_id(self) -> str:
        pass

    @property
    def create_time(self) -> str:
        pass

    @property
    def creation_time(self) -> str:
        pass

    @property
    def transit_gateway_owner_id(self) -> str:
        pass

    @property
    def association(self) -> Optional[dict[str, str]]:
        pass


class TransitGatewayVpcAttachment(TransitGatewayAttachment):
    DEFAULT_OPTIONS = {
        "ApplianceModeSupport": "disable",
        "DnsSupport": "enable",
        "Ipv6Support": "disable",
        "SecurityGroupReferencingSupport": "enable",
    }

    def __init__(
        self,
        backend: Any,
        transit_gateway: "TransitGateway",
        vpc_id: str,
        subnet_ids: list[str],
        tags: Optional[dict[str, str]] = None,
        options: Optional[dict[str, str]] = None,
    ):
        super().__init__(
            backend=backend,
            transit_gateway=transit_gateway,
            resource_id=vpc_id,
            resource_type="vpc",
            tags=tags,
        )

        self.vpc_id = vpc_id
        self.subnet_ids = subnet_ids
        self.options = merge_multiple_dicts(self.DEFAULT_OPTIONS, options or {})

    @property
    def vpc_owner_id(self) -> str:
        pass


class TransitGatewayPeeringAttachment(TransitGatewayAttachment):
    def __init__(
        self,
        backend: Any,
        transit_gateway: "TransitGateway",
        peer_transit_gateway_id: str,
        peer_region: str,
        peer_account_id: str,
        tags: dict[str, str],
        region_name: str,
    ):
        super().__init__(
            backend=backend,
            transit_gateway=transit_gateway,
            resource_id=peer_transit_gateway_id,
            resource_type="peering",
            tags=tags,
        )

        self.accepter_tgw_info = {
            "OwnerId": peer_account_id,
            "Region": peer_region,
            "TransitGatewayId": peer_transit_gateway_id,
        }
        self.requester_tgw_info = {
            "OwnerId": self.owner_id,
            "Region": region_name,
            "TransitGatewayId": transit_gateway.id,
        }
        self._peering_status = PeeringConnectionStatus(accepter_id=peer_account_id)

    @property
    def status(self) -> dict[str, str]:
        pass


class TransitGatewayAttachmentBackend:
    backend_refs = defaultdict(set)  # type: ignore

    def __init__(self) -> None:
        self.transit_gateway_attachments: dict[str, TransitGatewayAttachment] = {}
        self.backend_refs[self.__class__].add(weakref.ref(self))

    @classmethod
    def _get_peering_attachment_backend_refs(
        cls,
    ) -> Iterator["TransitGatewayAttachmentBackend"]:
        pass

    def create_transit_gateway_vpn_attachment(
        self,
        vpn_id: str,
        transit_gateway_id: str,
        tags: Optional[dict[str, str]] = None,
    ) -> TransitGatewayAttachment:
        pass

    def create_transit_gateway_vpc_attachment(
        self,
        transit_gateway_id: str,
        vpc_id: str,
        subnet_ids: list[str],
        tags: Optional[dict[str, str]] = None,
        options: Optional[dict[str, str]] = None,
    ) -> TransitGatewayVpcAttachment:
        # Validate that the TransitGateway exists
        pass

    def describe_transit_gateway_attachments(
        self,
        transit_gateways_attachment_ids: Optional[list[str]] = None,
        filters: Any = None,
    ) -> list[TransitGatewayAttachment]:
        transit_gateway_attachments = list(self.transit_gateway_attachments.values())

        attr_pairs = (
            ("resource-id", "resource_id"),
            ("resource-type", "resource_type"),
            ("transit-gateway-id", "transit_gateway_id"),
        )

        if (
            not transit_gateways_attachment_ids == []
            and transit_gateways_attachment_ids is not None
        ):
            transit_gateway_attachments = [
                transit_gateways_attachment
                for transit_gateways_attachment in transit_gateway_attachments
                if transit_gateways_attachment.id in transit_gateways_attachment_ids
            ]

        result = transit_gateway_attachments
        if filters:
            result = filter_resources(transit_gateway_attachments, filters, attr_pairs)
        return result

    def describe_transit_gateway_vpc_attachments(
        self,
        transit_gateways_attachment_ids: Optional[list[str]] = None,
        filters: Any = None,
    ) -> list[TransitGatewayAttachment]:
        pass

    def delete_transit_gateway_vpc_attachment(
        self, transit_gateway_attachment_id: str
    ) -> TransitGatewayAttachment:
        transit_gateway_attachment = self.transit_gateway_attachments.pop(
            transit_gateway_attachment_id
        )
        transit_gateway_attachment.state = "deleted"
        try:
            route_table_id = transit_gateway_attachment.propagation.get(
                "transitGatewayRouteTableId"
            )
            route_table: TransitGatewayRouteTable = (
                self.transit_gateways_route_tables[route_table_id]  # type: ignore[attr-defined]
            )
            route_table.route_table_propagation = [
                prop
                for prop in route_table.route_table_propagation
                if prop.transitGatewayAttachmentId != transit_gateway_attachment_id
            ]
        except (AttributeError, KeyError, IndexError):
            pass
        return transit_gateway_attachment

    def modify_transit_gateway_vpc_attachment(
        self,
        transit_gateway_attachment_id: str,
        add_subnet_ids: Optional[list[str]] = None,
        options: Optional[dict[str, str]] = None,
        remove_subnet_ids: Optional[list[str]] = None,
    ) -> TransitGatewayAttachment:
        pass

    def set_attachment_association(
        self, transit_gateway_attachment_id: str, transit_gateway_route_table_id: str
    ) -> None:
        pass

    def unset_attachment_association(self, tgw_attach_id: str) -> None:
        pass

    def set_attachment_propagation(
        self, transit_gateway_attachment_id: str, transit_gateway_route_table_id: str
    ) -> None:
        pass

    def unset_attachment_propagation(self, tgw_attach_id: str) -> None:
        pass

    def disable_attachment_propagation(
        self, transit_gateway_attachment_id: str
    ) -> None:
        pass

    def create_transit_gateway_peering_attachment(
        self,
        transit_gateway_id: str,
        peer_transit_gateway_id: str,
        peer_region: str,
        peer_account_id: str,
        tags: dict[str, str],
    ) -> TransitGatewayPeeringAttachment:
        pass

    def describe_transit_gateway_peering_attachments(
        self,
        transit_gateways_attachment_ids: Optional[list[str]] = None,
        filters: Any = None,
    ) -> list[TransitGatewayAttachment]:
        pass

    def accept_transit_gateway_peering_attachment(
        self, transit_gateway_attachment_id: str
    ) -> TransitGatewayAttachment:
        pass

    def reject_transit_gateway_peering_attachment(
        self, transit_gateway_attachment_id: str
    ) -> TransitGatewayAttachment:
        pass

    def delete_transit_gateway_peering_attachment(
        self, transit_gateway_attachment_id: str
    ) -> TransitGatewayAttachment:
        pass
