from moto.core.responses import ActionResult, EmptyResult

from ._base_response import EC2BaseResponse


class DHCPOptions(EC2BaseResponse):
    def associate_dhcp_options(self) -> ActionResult:
        pass

    def create_dhcp_options(self) -> ActionResult:
        pass

    def delete_dhcp_options(self) -> ActionResult:
        pass

    def describe_dhcp_options(self) -> ActionResult:
        dhcp_opt_ids = self._get_param("DhcpOptionsIds", [])
        filters = self._filters_from_querystring()
        dhcp_opts = self.ec2_backend.describe_dhcp_options(dhcp_opt_ids, filters)
        result = {"DhcpOptions": dhcp_opts}
        return ActionResult(result)
