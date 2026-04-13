"""Handles incoming ebs requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import EBSBackend, ebs_backends


class EBSResponse(BaseResponse):
    """Handler for EBS requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="ebs")

    def setup_class(self, request: Any, full_url: str, headers: Any) -> None:  # type: ignore
        pass

    @property
    def ebs_backend(self) -> EBSBackend:
        """Return backend instance specific for this region."""
        pass

    def start_snapshot(self) -> str:
        pass

    def complete_snapshot(self) -> TYPE_RESPONSE:
        pass

    def put_snapshot_block(self) -> TYPE_RESPONSE:
        pass

    def get_snapshot_block(self) -> TYPE_RESPONSE:
        pass

    def list_changed_blocks(self) -> str:
        pass

    def list_snapshot_blocks(self) -> str:
        pass
