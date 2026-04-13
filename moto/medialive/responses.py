from moto.core.responses import ActionResult, BaseResponse, EmptyResult, PaginatedResult

from .models import MediaLiveBackend, medialive_backends


class MediaLiveResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="medialive")
        self.automated_parameter_parsing = True

    @property
    def medialive_backend(self) -> MediaLiveBackend:
        pass

    def create_channel(self) -> ActionResult:
        pass

    def list_channels(self) -> ActionResult:
        pass

    def describe_channel(self) -> ActionResult:
        pass

    def delete_channel(self) -> ActionResult:
        pass

    def start_channel(self) -> ActionResult:
        pass

    def stop_channel(self) -> ActionResult:
        pass

    def update_channel(self) -> ActionResult:
        pass

    def create_input(self) -> ActionResult:
        pass

    def describe_input(self) -> ActionResult:
        pass

    def list_inputs(self) -> ActionResult:
        pass

    def delete_input(self) -> ActionResult:
        pass

    def update_input(self) -> ActionResult:
        pass
