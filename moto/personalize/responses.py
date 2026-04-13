"""Handles incoming personalize requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import PersonalizeBackend, personalize_backends


class PersonalizeResponse(BaseResponse):
    """Handler for Personalize requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="personalize")

    @property
    def personalize_backend(self) -> PersonalizeBackend:
        """Return backend instance specific for this region."""
        pass

    def create_schema(self) -> str:
        pass

    def delete_schema(self) -> str:
        pass

    def describe_schema(self) -> str:
        pass

    def list_schemas(self) -> str:
        pass
