from moto.core.responses import ActionResult
from moto.ec2.utils import add_tag_specification

from ._base_response import EC2BaseResponse


class TransitGatewayAttachment(EC2BaseResponse):
    def create_transit_gateway_vpc_attachment(self) -> ActionResult:
        pass

    def describe_transit_gateway_vpc_attachments(self) -> ActionResult:
        pass

    def modify_transit_gateway_vpc_attachment(self) -> ActionResult:
        pass

    def describe_transit_gateway_attachments(self) -> ActionResult:
        transit_gateways_attachment_ids = self._get_param(
            "TransitGatewayAttachmentIds", []
        )
        filters = self._filters_from_querystring()
        transit_gateway_attachments = (
            self.ec2_backend.describe_transit_gateway_attachments(
                transit_gateways_attachment_ids=transit_gateways_attachment_ids,
                filters=filters,
            )
        )
        return ActionResult({"TransitGatewayAttachments": transit_gateway_attachments})

    def delete_transit_gateway_vpc_attachment(self) -> ActionResult:
        transit_gateway_attachment_id = self._get_param("TransitGatewayAttachmentId")
        transit_gateway_attachment = (
            self.ec2_backend.delete_transit_gateway_vpc_attachment(
                transit_gateway_attachment_id=transit_gateway_attachment_id
            )
        )
        return ActionResult({"TransitGatewayVpcAttachment": transit_gateway_attachment})

    def associate_transit_gateway_route_table(self) -> ActionResult:
        pass

    def disassociate_transit_gateway_route_table(self) -> ActionResult:
        pass

    def enable_transit_gateway_route_table_propagation(self) -> ActionResult:
        pass

    def disable_transit_gateway_route_table_propagation(self) -> ActionResult:
        pass

    def create_transit_gateway_peering_attachment(self) -> ActionResult:
        pass

    def describe_transit_gateway_peering_attachments(self) -> ActionResult:
        pass

    def accept_transit_gateway_peering_attachment(self) -> ActionResult:
        pass

    def delete_transit_gateway_peering_attachment(self) -> ActionResult:
        pass

    def reject_transit_gateway_peering_attachment(self) -> ActionResult:
        pass
