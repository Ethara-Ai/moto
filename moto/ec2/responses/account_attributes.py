from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class AccountAttributes(EC2BaseResponse):
    def describe_account_attributes(self) -> ActionResult:
        pass
