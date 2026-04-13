import json

from moto.core.responses import BaseResponse

from .models import KinesisVideoArchivedMediaBackend, kinesisvideoarchivedmedia_backends


class KinesisVideoArchivedMediaResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="kinesis-video-archived-media")

    @property
    def kinesisvideoarchivedmedia_backend(self) -> KinesisVideoArchivedMediaBackend:
        pass

    def get_hls_streaming_session_url(self) -> str:
        pass

    def get_dash_streaming_session_url(self) -> str:
        pass

    def get_clip(self) -> tuple[bytes, dict[str, str]]:
        pass
