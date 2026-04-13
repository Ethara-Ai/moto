"""Handles incoming identitystore requests, invokes methods, returns responses."""

import json
from typing import Any, NamedTuple, Optional

from moto.core.responses import BaseResponse

from .models import IdentityStoreBackend, identitystore_backends


class IdentityStoreResponse(BaseResponse):
    """Handler for IdentityStore requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="identitystore")

    @property
    def identitystore_backend(self) -> IdentityStoreBackend:
        """Return backend instance specific for this region."""
        pass

    def create_group(self) -> str:
        pass

    def create_group_membership(self) -> str:
        pass

    def create_user(self) -> str:
        user_id, identity_store_id = self.identitystore_backend.create_user(
            self._get_param("IdentityStoreId"),
            self._get_param("UserName"),
            self._get_param("Name"),
            self._get_param("DisplayName"),
            self._get_param("NickName"),
            self._get_param("ProfileUrl"),
            self._get_param("Emails"),
            self._get_param("Addresses"),
            self._get_param("PhoneNumbers"),
            self._get_param("UserType"),
            self._get_param("Title"),
            self._get_param("PreferredLanguage"),
            self._get_param("Locale"),
            self._get_param("Timezone"),
        )
        return json.dumps({"UserId": user_id, "IdentityStoreId": identity_store_id})

    def get_group_id(self) -> str:
        pass

    def get_user_id(self) -> str:
        pass

    def describe_user(self) -> str:
        pass

    def list_group_memberships(self) -> str:
        pass

    def list_group_memberships_for_member(self) -> str:
        pass

    def list_groups(self) -> str:
        pass

    def describe_group(self) -> str:
        pass

    def list_users(self) -> str:
        identity_store_id = self._get_param("IdentityStoreId")
        max_results = self._get_param("MaxResults")
        next_token = self._get_param("NextToken")
        filters = self._get_param("Filters")
        (
            users,
            next_token,
        ) = self.identitystore_backend.list_users(
            identity_store_id=identity_store_id,
            max_results=max_results,
            next_token=next_token,
            filters=filters,
        )

        return json.dumps({"Users": users, "NextToken": next_token})

    def delete_group(self) -> str:
        pass

    def delete_group_membership(self) -> str:
        pass

    def delete_user(self) -> str:
        identity_store_id = self._get_param("IdentityStoreId")
        user_id = self._get_param("UserId")
        self.identitystore_backend.delete_user(
            identity_store_id=identity_store_id,
            user_id=user_id,
        )
        return json.dumps({})

    def named_tuple_to_dict(
        self, value: Optional[NamedTuple]
    ) -> Optional[dict[str, Any]]:
        pass
