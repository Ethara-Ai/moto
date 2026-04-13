"""RekognitionBackend class with methods for supported APIs."""

import string
from typing import Any

from moto.core.base_backend import BackendDict, BaseBackend
from moto.moto_api._internal import mock_random as random


class RekognitionBackend(BaseBackend):
    """Implementation of Rekognition APIs."""

    def start_face_search(self) -> str:
        pass

    def start_text_detection(self) -> str:
        pass

    def get_face_search(
        self,
    ) -> tuple[str, str, dict[str, Any], list[dict[str, Any]], str, str]:
        """
        This returns hardcoded values and none of the parameters are taken into account.
        """
        pass

    def get_text_detection(
        self,
    ) -> tuple[str, str, dict[str, Any], list[dict[str, Any]], str, str]:
        """
        This returns hardcoded values and none of the parameters are taken into account.
        """
        pass

    def compare_faces(
        self,
    ) -> tuple[
        list[dict[str, Any]],
        str,
        str,
        list[dict[str, Any]],
        dict[str, Any],
    ]:
        pass

    def detect_labels(self) -> tuple[list[dict[str, Any]], dict[str, Any], str]:
        pass

    def detect_text(self) -> tuple[list[dict[str, Any]], str]:
        pass

    def detect_custom_labels(self) -> tuple[list[dict[str, Any]]]:
        pass

    # private

    def _job_id(self) -> str:
        pass

    def _job_status(self) -> str:
        pass

    def _next_token(self) -> str:
        pass

    def _status_message(self) -> str:
        pass

    def _text_model_version(self) -> str:
        pass

    def _video_metadata(self) -> dict[str, Any]:
        pass

    def _persons(self) -> list[dict[str, Any]]:
        pass

    def _text_detections(self) -> list[dict[str, Any]]:
        pass

    def _face_matches(self) -> list[dict[str, Any]]:
        pass

    def _unmatched_faces(self) -> list[dict[str, Any]]:
        pass

    def source_image_face(self) -> dict[str, Any]:
        pass

    def _mobile_phone_label(self) -> list[dict[str, Any]]:
        pass

    def _image_properties(self) -> dict[str, Any]:
        pass

    def _detect_text_text_detections(self) -> list[dict[str, Any]]:
        pass

    def _detect_custom_labels_detections(self) -> list[dict[str, Any]]:
        pass


rekognition_backends = BackendDict(RekognitionBackend, "rekognition")
