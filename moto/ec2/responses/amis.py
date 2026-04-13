from moto.core.responses import ActionResult, EmptyResult

from ..exceptions import AuthFailureRestricted, InvalidRequest
from ._base_response import EC2BaseResponse


class AmisResponse(EC2BaseResponse):
    def create_image(self) -> ActionResult:
        pass

    def copy_image(self) -> ActionResult:
        pass

    def deregister_image(self) -> ActionResult:
        pass

    def describe_images(self) -> ActionResult:
        self.error_on_dryrun()
        ami_ids = self._get_param("ImageIds", [])
        filters = self._filters_from_querystring()
        owners = self._get_param("Owners", [])
        exec_users = self._get_param("ExecutableUsers", [])
        images = self.ec2_backend.describe_images(
            ami_ids=ami_ids, filters=filters, exec_users=exec_users, owners=owners
        )
        result = {"Images": images}
        return ActionResult(result)

    def describe_image_attribute(self) -> ActionResult:
        pass

    def modify_image_attribute(self) -> ActionResult:
        pass

    def register_image(self) -> ActionResult:
        pass

    def reset_image_attribute(self) -> str:
        pass
