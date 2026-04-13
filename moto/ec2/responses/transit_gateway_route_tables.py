from moto.core.responses import ActionResult
from moto.utilities.utils import str2bool

from ._base_response import EC2BaseResponse


class TransitGatewayRouteTable(EC2BaseResponse):
    def create_transit_gateway_route_table(self) -> ActionResult:
        transit_gateway_id = self._get_param("TransitGatewayId")
        tags = self._parse_tag_specification().get("transit-gateway-route-table", {})

        transit_gateway_route_table = (
            self.ec2_backend.create_transit_gateway_route_table(
                transit_gateway_id=transit_gateway_id, tags=tags
            )
        )
        return ActionResult({"transitGatewayRouteTable": transit_gateway_route_table})

    def describe_transit_gateway_route_tables(self) -> ActionResult:
        filters = self._filters_from_querystring()
        transit_gateway_route_table_ids = self._get_param("TransitGatewayRouteTableIds")
        transit_gateway_route_tables = (
            self.ec2_backend.get_all_transit_gateway_route_tables(
                transit_gateway_route_table_ids, filters
            )
        )
        return ActionResult({"transitGatewayRouteTables": transit_gateway_route_tables})

    def delete_transit_gateway_route_table(self) -> ActionResult:
        transit_gateway_route_table_id = self._get_param("TransitGatewayRouteTableId")
        transit_gateway_route_table = (
            self.ec2_backend.delete_transit_gateway_route_table(
                transit_gateway_route_table_id
            )
        )
        return ActionResult({"transitGatewayRouteTable": transit_gateway_route_table})

    def create_transit_gateway_route(self) -> ActionResult:
        pass

    def delete_transit_gateway_route(self) -> ActionResult:
        pass

    def search_transit_gateway_routes(self) -> ActionResult:
        pass

    def get_transit_gateway_route_table_associations(self) -> ActionResult:
        pass

    def get_transit_gateway_route_table_propagations(self) -> ActionResult:
        pass
