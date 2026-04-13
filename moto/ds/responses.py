"""Handles Directory Service requests, invokes methods, returns responses."""

import json

from moto.core.exceptions import InvalidToken
from moto.core.responses import BaseResponse
from moto.ds.exceptions import InvalidNextTokenException
from moto.ds.models import DirectoryServiceBackend, ds_backends


class DirectoryServiceResponse(BaseResponse):
    """Handler for DirectoryService requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="ds")

    @property
    def ds_backend(self) -> DirectoryServiceBackend:
        """Return backend instance specific for this region."""
        pass

    def connect_directory(self) -> str:
        """Create an AD Connector to connect to a self-managed directory."""
        pass

    def create_directory(self) -> str:
        """Create a Simple AD directory."""
        pass

    def create_alias(self) -> str:
        """Create an alias and assign the alias to the directory."""
        directory_id = self._get_param("DirectoryId")
        alias = self._get_param("Alias")
        response = self.ds_backend.create_alias(directory_id, alias)
        return json.dumps(response)

    def create_microsoft_ad(self) -> str:
        """Create a Microsoft AD directory."""
        pass

    def delete_directory(self) -> str:
        """Delete a Directory Service directory."""
        pass

    def describe_directories(self) -> str:
        """Return directory info for the given IDs or all IDs."""
        pass

    def disable_sso(self) -> str:
        """Disable single-sign on for a directory."""
        pass

    def enable_sso(self) -> str:
        """Enable single-sign on for a directory."""
        pass

    def get_directory_limits(self) -> str:
        """Return directory limit information for the current region."""
        pass

    def add_tags_to_resource(self) -> str:
        """Add or overwrite on or more tags for specified directory."""
        resource_id = self._get_param("ResourceId")
        tags = self._get_param("Tags")
        self.ds_backend.add_tags_to_resource(resource_id=resource_id, tags=tags)
        return ""

    def remove_tags_from_resource(self) -> str:
        """Removes tags from a directory."""
        pass

    def list_tags_for_resource(self) -> str:
        """Lists all tags on a directory."""
        resource_id = self._get_param("ResourceId")
        next_token = self._get_param("NextToken")
        limit = self._get_param("Limit")
        try:
            tags, next_token = self.ds_backend.list_tags_for_resource(
                resource_id=resource_id, next_token=next_token, limit=limit
            )
        except InvalidToken as exc:
            raise InvalidNextTokenException() from exc

        response = {"Tags": tags, "NextToken": next_token}
        return json.dumps(response)

    def create_trust(self) -> str:
        pass

    def describe_trusts(self) -> str:
        pass

    def delete_trust(self) -> str:
        pass

    def describe_ldaps_settings(self) -> str:
        pass

    def enable_ldaps(self) -> str:
        pass

    def disable_ldaps(self) -> str:
        pass

    def describe_settings(self) -> str:
        pass

    def update_settings(self) -> str:
        pass

    def create_log_subscription(self) -> str:
        pass

    def list_log_subscriptions(self) -> str:
        pass

    def delete_log_subscription(self) -> str:
        pass
