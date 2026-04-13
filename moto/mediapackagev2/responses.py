from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.core.serialize import never_return

from .models import MediaPackagev2Backend, mediapackagev2_backends


class mediapackagev2Response(BaseResponse):
    """Handler for mediapackagev2 requests and responses."""

    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        # InputType is only returned on GET
        "CreateChannel.CreateChannelResponse.InputType": never_return
    }

    def __init__(self) -> None:
        super().__init__(service_name="mediapackagev2")

    @property
    def mediapackagev2_backend(self) -> MediaPackagev2Backend:
        pass

    def create_channel_group(self) -> ActionResult:
        pass

    def create_channel(self) -> ActionResult:
        pass

    def get_channel_group(self) -> ActionResult:
        pass

    def list_channel_groups(self) -> ActionResult:
        pass

    def get_channel(self) -> ActionResult:
        pass

    def delete_channel_group(self) -> ActionResult:
        pass

    def delete_channel(self) -> ActionResult:
        pass
