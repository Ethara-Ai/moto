"""Handles incoming apigatewaymanagementapi requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import TYPE_RESPONSE, BaseResponse

from .models import ApiGatewayManagementApiBackend, apigatewaymanagementapi_backends


class ApiGatewayManagementApiResponse(BaseResponse):
    """Handler for ApiGatewayManagementApi requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="apigatewaymanagementapi")

    def setup_class(
        self, request: Any, full_url: str, headers: Any, use_raw_body: bool = False
    ) -> None:
        pass

    @property
    def apigatewaymanagementapi_backend(self) -> ApiGatewayManagementApiBackend:
        """Return backend instance specific for this region."""
        pass

    def delete_connection(self) -> str:
        pass

    def get_connection(self) -> str:
        pass

    def post_to_connection(self) -> str:
        pass

    @staticmethod
    def connect_to_apigateway(  # type: ignore[misc]
        request: Any, full_url: str, headers: Any
    ) -> TYPE_RESPONSE:
        pass
