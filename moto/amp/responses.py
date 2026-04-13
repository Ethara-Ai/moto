"""Handles incoming amp requests, invokes methods, returns responses."""

import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import PrometheusServiceBackend, amp_backends


class PrometheusServiceResponse(BaseResponse):
    """Handler for PrometheusService requests and responses."""

    def tags(self, request: Any, full_url: str, headers: Any) -> str:  # type: ignore[return]
        pass

    def __init__(self) -> None:
        super().__init__(service_name="amp")

    @property
    def amp_backend(self) -> PrometheusServiceBackend:
        """Return backend instance specific for this region."""
        pass

    def create_workspace(self) -> str:
        pass

    def describe_workspace(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.path).split("tags/")[-1]
        tags = self.amp_backend.list_tags_for_resource(resource_arn=resource_arn)
        return json.dumps({"tags": tags})

    def update_workspace_alias(self) -> str:
        pass

    def delete_workspace(self) -> str:
        pass

    def list_workspaces(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = unquote(self.path).split("tags/")[-1]
        tags = params.get("tags")
        self.amp_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def create_rule_groups_namespace(self) -> str:
        pass

    def delete_rule_groups_namespace(self) -> str:
        pass

    def describe_rule_groups_namespace(self) -> str:
        pass

    def put_rule_groups_namespace(self) -> str:
        pass

    def list_rule_groups_namespaces(self) -> str:
        pass

    def create_logging_configuration(self) -> str:
        pass

    def describe_logging_configuration(self) -> str:
        pass

    def update_logging_configuration(self) -> str:
        pass

    def delete_logging_configuration(self) -> str:
        pass
