"""Handles incoming workspaces requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import WorkSpacesBackend, workspaces_backends


class WorkSpacesResponse(BaseResponse):
    """Handler for WorkSpaces requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="workspaces")

    @property
    def workspaces_backend(self) -> WorkSpacesBackend:
        """Return backend instance specific for this region."""
        pass

    def create_workspaces(self) -> str:
        pass

    def describe_workspaces(self) -> str:
        pass

    def describe_workspace_directories(self) -> str:
        pass

    def terminate_workspaces(self) -> str:
        pass

    def register_workspace_directory(self) -> str:
        pass

    def modify_workspace_creation_properties(self) -> str:
        pass

    def create_tags(self) -> str:
        params = json.loads(self.body)
        resource_id = params.get("ResourceId")
        tags = params.get("Tags")
        self.workspaces_backend.create_tags(
            resource_id=resource_id,
            tags=tags,
        )
        return "{}"

    def describe_tags(self) -> str:
        params = json.loads(self.body)
        resource_id = params.get("ResourceId")
        tag_list = self.workspaces_backend.describe_tags(
            resource_id=resource_id,
        )
        return json.dumps({"TagList": tag_list})

    def describe_client_properties(self) -> str:
        pass

    def modify_client_properties(self) -> str:
        pass

    def create_workspace_image(self) -> str:
        pass

    def describe_workspace_images(self) -> str:
        pass

    def update_workspace_image_permission(self) -> str:
        pass

    def describe_workspace_image_permissions(self) -> str:
        pass

    def deregister_workspace_directory(self) -> str:
        pass

    def modify_selfservice_permissions(self) -> str:
        pass
