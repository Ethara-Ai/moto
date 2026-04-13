"""Handles incoming connect requests, invokes methods, returns responses."""

import json
from typing import Any, Optional
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import ConnectBackend, connect_backends


class ConnectResponse(BaseResponse):
    """Handler for Connect requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="connect")

    @property
    def connect_backend(self) -> ConnectBackend:
        """Return backend instance specific for this region."""
        pass

    def _get_instance_id(self) -> str:
        """Extract instance_id from request path params."""
        pass

    def associate_analytics_data_set(self) -> str:
        pass

    def disassociate_analytics_data_set(self) -> str:
        pass

    def list_analytics_data_associations(self) -> str:
        pass

    def create_instance(self) -> str:
        pass

    def describe_instance(self) -> str:
        pass

    def list_instances(self) -> str:
        max_results = self._get_int_param("maxResults")
        next_token = self._get_param("nextToken")

        results: list[dict[str, Any]]
        token: Optional[str]
        results, token = self.connect_backend.list_instances(
            max_results=max_results,
            next_token=next_token,
        )

        response: dict[str, Any] = {"InstanceSummaryList": results}
        if token:
            response["NextToken"] = token

        return json.dumps(response)

    def delete_instance(self) -> str:
        pass

    def _get_resource_arn(self) -> str:
        """Extract resourceArn from request path params."""
        resource_arn = self._get_param("resourceArn")
        return unquote(resource_arn) if resource_arn else ""

    def tag_resource(self) -> str:
        resource_arn = self._get_resource_arn()
        params = json.loads(self.body) if self.body else {}
        tags = params.get("tags", {})

        self.connect_backend.tag_resource(resource_arn=resource_arn, tags=tags)

        return "{}"

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = self._get_resource_arn()

        tags = self.connect_backend.list_tags_for_resource(resource_arn=resource_arn)

        return json.dumps({"tags": tags})
