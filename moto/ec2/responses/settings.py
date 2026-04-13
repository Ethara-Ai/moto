from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class Settings(EC2BaseResponse):
    def disable_ebs_encryption_by_default(self) -> ActionResult:
        pass

    def enable_ebs_encryption_by_default(self) -> ActionResult:
        pass

    def get_ebs_encryption_by_default(self) -> ActionResult:
        pass
