"""Handles incoming appsync requests, invokes methods, returns responses."""

import json
import re
from typing import Any
from urllib.parse import unquote
from uuid import uuid4

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse
from moto.core.utils import unix_time

from .exceptions import ApiKeyValidityOutOfBoundsException, AWSValidationException
from .models import AppSyncBackend, appsync_backends


class AppSyncResponse(BaseResponse):
    """Handler for AppSync requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="appsync")

    @staticmethod
    def dns_event_response(request: Any, url: str, headers: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        pass

    @property
    def appsync_backend(self) -> AppSyncBackend:
        """Return backend instance specific for this region."""
        pass

    def create_graphql_api(self) -> str:
        pass

    def get_graphql_api(self) -> str:
        pass

    def delete_graphql_api(self) -> str:
        pass

    def update_graphql_api(self) -> str:
        pass

    def list_graphql_apis(self) -> str:
        pass

    def create_api_key(self) -> str:
        pass

    def delete_api_key(self) -> str:
        pass

    def list_api_keys(self) -> str:
        # /v1/apis/[api_id]/apikeys
        pass

    def update_api_key(self) -> str:
        pass

    def start_schema_creation(self) -> str:
        pass

    def get_schema_creation_status(self) -> str:
        pass

    def tag_resource(self) -> str:
        resource_arn = self._extract_arn_from_path()
        params = json.loads(self.body)
        tags = params.get("tags")
        self.appsync_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = self._extract_arn_from_path()
        tags = self.appsync_backend.list_tags_for_resource(resource_arn=resource_arn)
        return json.dumps({"tags": tags})

    def _extract_arn_from_path(self) -> str:
        # /v1/tags/arn_that_may_contain_a_slash
        path = unquote(self.path)
        return "/".join(path.split("/")[3:])

    def get_type(self) -> str:
        api_id = unquote(self.path.split("/")[-3])
        type_name = self.path.split("/")[-1]
        type_format = self.querystring.get("format")[0]  # type: ignore[index]
        graphql_type = self.appsync_backend.get_type(
            api_id=api_id, type_name=type_name, type_format=type_format
        )
        return json.dumps({"type": graphql_type})

    def get_introspection_schema(self) -> str:
        pass

    def get_api_cache(self) -> str:
        pass

    def delete_api_cache(self) -> str:
        pass

    def create_api_cache(self) -> str:
        pass

    def update_api_cache(self) -> str:
        pass

    def flush_api_cache(self) -> str:
        pass

    def create_api(self) -> str:
        pass

    def list_apis(self) -> str:
        pass

    def delete_api(self) -> str:
        pass

    def create_channel_namespace(self) -> str:
        pass

    def list_channel_namespaces(self) -> str:
        pass

    def delete_channel_namespace(self) -> str:
        pass

    def get_api(self) -> str:
        api_id = self.path.split("/")[-1]

        api = self.appsync_backend.get_api(api_id=api_id)
        response = api.to_json()
        response["tags"] = self.appsync_backend.list_tags_for_resource(api.api_arn)
        return json.dumps({"api": response})
