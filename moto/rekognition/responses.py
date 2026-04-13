import json

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import RekognitionBackend, rekognition_backends


class RekognitionResponse(BaseResponse):
    """Handler for Rekognition requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="rekognition")

    @property
    def rekognition_backend(self) -> RekognitionBackend:
        pass

    def get_face_search(self) -> str:
        pass

    def get_text_detection(self) -> str:
        pass

    def compare_faces(self) -> str:
        pass

    def detect_labels(self) -> str:
        pass

    def detect_text(self) -> str:
        pass

    def detect_custom_labels(self) -> str:
        pass

    def start_face_search(self) -> TYPE_RESPONSE:
        pass

    def start_text_detection(self) -> TYPE_RESPONSE:
        pass
