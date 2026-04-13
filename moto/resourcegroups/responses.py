import json
import re
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import ResourceGroupsBackend, resourcegroups_backends


class ResourceGroupsResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="resource-groups")

    @property
    def resourcegroups_backend(self) -> ResourceGroupsBackend:
        pass

    def create_group(self) -> str:
        pass

    def delete_group(self) -> str:
        pass

    def get_group(self) -> str:
        group_name = self._get_param("GroupName")
        group = self.resourcegroups_backend.get_group(group_name=group_name)
        return json.dumps(
            {
                "Group": {
                    "GroupArn": group.arn,
                    "Name": group.name,
                    "Description": group.description,
                }
            }
        )

    def get_group_query(self) -> str:
        pass

    def get_tags(self) -> str:
        arn = unquote(self._get_param("Arn"))
        return json.dumps(
            {"Arn": arn, "Tags": self.resourcegroups_backend.get_tags(arn=arn)}
        )

    def list_group_resources(self) -> None:
        raise NotImplementedError(
            "ResourceGroups.list_group_resources is not yet implemented"
        )

    def list_groups(self) -> str:
        pass

    def search_resources(self) -> None:
        raise NotImplementedError(
            "ResourceGroups.search_resources is not yet implemented"
        )

    def tag(self) -> str:
        pass

    def untag(self) -> str:
        pass

    def update_group(self) -> str:
        pass

    def update_group_query(self) -> str:
        pass

    def get_group_configuration(self) -> str:
        pass

    def put_group_configuration(self) -> str:
        pass

    def get_tag_sync_task(self) -> str:
        pass

    def cancel_tag_sync_task(self) -> None:
        pass

    def list_tag_sync_tasks(self) -> str:
        pass

    def start_tag_sync_task(self) -> str:
        pass
