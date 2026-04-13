"""Handles incoming textract requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import TextractBackend, textract_backends


class TextractResponse(BaseResponse):
    """Handler for Textract requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="textract")

    @property
    def textract_backend(self) -> TextractBackend:
        """Return backend instance specific for this region."""
        pass

    def get_document_text_detection(self) -> str:
        pass

    def detect_document_text(self) -> str:
        pass

    def start_document_text_detection(self) -> str:
        pass

    def start_document_analysis(self) -> str:
        pass

    def get_document_analysis(self) -> str:
        pass
