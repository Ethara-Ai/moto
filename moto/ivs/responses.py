"""Handles incoming ivs requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import IVSBackend, ivs_backends


class IVSResponse(BaseResponse):
    """Handler for IVS requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="ivs")

    @property
    def ivs_backend(self) -> IVSBackend:
        """Return backend instance specific for this region."""
        pass

    def create_channel(self) -> str:
        pass

    def list_channels(self) -> str:
        pass

    def get_channel(self) -> str:
        pass

    def batch_get_channel(self) -> str:
        pass

    def update_channel(self) -> str:
        pass

    def delete_channel(self) -> None:
        pass
