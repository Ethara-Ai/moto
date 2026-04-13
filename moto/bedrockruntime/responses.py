"""Handles incoming bedrockruntime requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import ActionResult, BaseResponse
from moto.utilities.constants import APPLICATION_JSON

from .models import BedrockRuntimeBackend, bedrockruntime_backends


class BedrockRuntimeResponse(BaseResponse):
    """Handler for BedrockRuntime requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="bedrock-runtime")
        self.automated_parameter_parsing = True

    @property
    def bedrockruntime_backend(self) -> BedrockRuntimeBackend:
        """Return backend instance specific for this region."""
        pass

    def invoke_model(self) -> ActionResult:
        pass
