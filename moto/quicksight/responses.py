"""Handles incoming quicksight requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import QuickSightBackend, quicksight_backends


class QuickSightResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="quicksight")

    @property
    def quicksight_backend(self) -> QuickSightBackend:
        """Return backend instance specific for this region."""
        pass

    def create_data_set(self) -> str:
        pass

    def create_group(self) -> str:
        pass

    def create_group_membership(self) -> str:
        pass

    def create_ingestion(self) -> str:
        pass

    def describe_group_membership(self) -> str:
        pass

    def list_groups(self) -> str:
        pass

    def list_group_memberships(self) -> str:
        pass

    def list_users(self) -> str:
        max_results = self._get_int_param("max-results")
        next_token = self._get_param("next-token")
        aws_account_id = self._get_param("AwsAccountId")
        namespace = self._get_param("Namespace")
        users, next_token = self.quicksight_backend.list_users(
            aws_account_id, namespace, max_results=max_results, next_token=next_token
        )
        return json.dumps(
            {"NextToken": next_token, "UserList": [u.to_json() for u in users]}
        )

    def list_user_groups(self) -> str:
        pass

    def register_user(self) -> str:
        pass

    def update_user(self) -> str:
        pass

    def describe_group(self) -> str:
        pass

    def describe_user(self) -> str:
        pass

    def delete_group(self) -> TYPE_RESPONSE:
        pass

    def delete_user(self) -> TYPE_RESPONSE:
        aws_account_id = self._get_param("AwsAccountId")
        namespace = self._get_param("Namespace")
        user_name = unquote(self._get_param("UserName"))

        self.quicksight_backend.delete_user(aws_account_id, namespace, user_name)
        return 204, {"status": 204}, json.dumps({"Status": 204})

    def update_group(self) -> str:
        pass

    def search_groups(self) -> str:
        pass

    def create_dashboard(self) -> str:
        pass

    def describe_dashboard(self) -> str:
        pass

    def list_dashboards(self) -> str:
        pass

    def describe_account_settings(self) -> str:
        pass

    def update_account_settings(self) -> str:
        pass

    def update_public_sharing_settings(self) -> str:
        pass

    def create_data_source(self) -> str:
        pass

    def delete_data_source(self) -> str:
        pass

    def describe_data_source(self) -> str:
        pass

    def list_data_sources(self) -> str:
        pass

    def update_data_source(self) -> str:
        pass

    def tag_resource(self) -> str:
        resource_arn = unquote(self._get_param("ResourceArn"))
        tags = self._get_param("Tags")

        self.quicksight_backend.tag_resource(resource_arn, tags)

        return json.dumps({"RequestId": "request_id", "Status": 200})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self._get_param("ResourceArn"))
        tags = self.quicksight_backend.list_tags_for_resource(arn=resource_arn)

        return json.dumps({"Tags": tags, "RequestId": "request_id", "Status": 200})
