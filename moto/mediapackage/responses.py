import json

from moto.core.responses import BaseResponse

from .models import MediaPackageBackend, mediapackage_backends


class MediaPackageResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="mediapackage")

    @property
    def mediapackage_backend(self) -> MediaPackageBackend:
        pass

    def create_channel(self) -> str:
        pass

    def list_channels(self) -> str:
        pass

    def describe_channel(self) -> str:
        pass

    def delete_channel(self) -> str:
        pass

    def create_origin_endpoint(self) -> str:
        pass

    def list_origin_endpoints(self) -> str:
        pass

    def describe_origin_endpoint(self) -> str:
        pass

    def delete_origin_endpoint(self) -> str:
        pass

    def update_origin_endpoint(self) -> str:
        pass
