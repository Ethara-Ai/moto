"""Handles incoming workspacesweb requests, invokes methods, returns responses."""

import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import TYPE_RESPONSE, BaseResponse

from .models import WorkSpacesWebBackend, workspacesweb_backends


class WorkSpacesWebResponse(BaseResponse):
    """Handler for WorkSpacesWeb requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="workspaces-web")

    @property
    def workspacesweb_backend(self) -> WorkSpacesWebBackend:
        """Return backend instance specific for this region."""
        pass

    @staticmethod
    def network_settings(request: Any, full_url: str, headers: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        pass

    @staticmethod
    def browser_settings(request: Any, full_url: str, headers: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        pass

    @staticmethod
    def user_settings(request: Any, full_url: str, headers: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        pass

    @staticmethod
    def user_access_logging_settings(  # type: ignore[misc]
        request: Any, full_url: str, headers: Any
    ) -> TYPE_RESPONSE:
        pass

    @staticmethod
    def portal(request: Any, full_url: str, headers: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        pass

    def create_browser_settings(self) -> str:
        pass

    def create_network_settings(self) -> str:
        pass

    def get_network_settings(self) -> TYPE_RESPONSE:
        pass

    def create_portal(self) -> str:
        pass

    def list_browser_settings(self) -> str:
        pass

    def list_network_settings(self) -> str:
        pass

    def list_portals(self) -> str:
        pass

    def get_browser_settings(self) -> TYPE_RESPONSE:
        pass

    def delete_browser_settings(self) -> TYPE_RESPONSE:
        pass

    def delete_network_settings(self) -> TYPE_RESPONSE:
        pass

    def get_portal(self) -> TYPE_RESPONSE:
        pass

    def delete_portal(self) -> TYPE_RESPONSE:
        pass

    def associate_browser_settings(self) -> str:
        pass

    def associate_network_settings(self) -> str:
        pass

    def create_user_settings(self) -> str:
        pass

    def get_user_settings(self) -> TYPE_RESPONSE:
        pass

    def delete_user_settings(self) -> TYPE_RESPONSE:
        pass

    def create_user_access_logging_settings(self) -> str:
        pass

    def get_user_access_logging_settings(self) -> TYPE_RESPONSE:
        pass

    def delete_user_access_logging_settings(self) -> TYPE_RESPONSE:
        pass

    def associate_user_settings(self) -> str:
        pass

    def associate_user_access_logging_settings(self) -> str:
        pass

    def list_user_settings(self) -> str:
        pass

    def list_user_access_logging_settings(self) -> str:
        pass

    def tag_resource(self) -> str:
        client_token = self._get_param("clientToken")
        resource_arn = unquote(self._get_param("resourceArn"))
        tags = self._get_param("tags")
        self.workspacesweb_backend.tag_resource(
            client_token=client_token,
            resource_arn=resource_arn,
            tags=tags,
        )
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.parsed_url.path.split("/tags/")[-1])
        tags = self.workspacesweb_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"tags": tags})
