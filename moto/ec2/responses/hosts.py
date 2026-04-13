from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class HostsResponse(EC2BaseResponse):
    def allocate_hosts(self) -> ActionResult:
        pass

    def describe_hosts(self) -> ActionResult:
        pass

    def modify_hosts(self) -> ActionResult:
        pass

    def release_hosts(self) -> ActionResult:
        pass
