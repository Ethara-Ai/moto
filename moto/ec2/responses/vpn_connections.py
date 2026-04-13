from moto.core.responses import ActionResult, EmptyResult
from moto.ec2.utils import add_tag_specification

from ._base_response import EC2BaseResponse


class VPNConnections(EC2BaseResponse):
    def create_vpn_connection(self) -> ActionResult:
        pass

    def delete_vpn_connection(self) -> ActionResult:
        pass

    def describe_vpn_connections(self) -> ActionResult:
        vpn_connection_ids = self._get_param("VpnConnectionIds", [])
        filters = self._filters_from_querystring()
        vpn_connections = self.ec2_backend.describe_vpn_connections(
            vpn_connection_ids=vpn_connection_ids, filters=filters
        )
        return ActionResult({"VpnConnections": vpn_connections})
