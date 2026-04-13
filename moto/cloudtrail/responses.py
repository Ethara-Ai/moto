"""Handles incoming cloudtrail requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import BaseResponse

from .exceptions import InvalidParameterCombinationException
from .models import CloudTrailBackend, cloudtrail_backends


class CloudTrailResponse(BaseResponse):
    """Handler for CloudTrail requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="cloudtrail")

    @property
    def cloudtrail_backend(self) -> CloudTrailBackend:
        """Return backend instance specific for this region."""
        pass

    def create_trail(self) -> str:
        pass

    def get_trail(self) -> str:
        pass

    def get_trail_status(self) -> str:
        pass

    def describe_trails(self) -> str:
        pass

    def list_trails(self) -> str:
        pass

    def start_logging(self) -> str:
        pass

    def stop_logging(self) -> str:
        pass

    def delete_trail(self) -> str:
        pass

    def update_trail(self) -> str:
        pass

    def put_event_selectors(self) -> str:
        pass

    def get_event_selectors(self) -> str:
        pass

    def add_tags(self) -> str:
        params = json.loads(self.body)
        resource_id = params.get("ResourceId")
        tags_list = params.get("TagsList")
        self.cloudtrail_backend.add_tags(resource_id=resource_id, tags_list=tags_list)
        return json.dumps({})

    def remove_tags(self) -> str:
        pass

    def list_tags(self) -> str:
        params = json.loads(self.body)
        resource_id_list = params.get("ResourceIdList")
        resource_tag_list = self.cloudtrail_backend.list_tags(
            resource_id_list=resource_id_list
        )
        return json.dumps({"ResourceTagList": resource_tag_list})

    def put_insight_selectors(self) -> str:
        pass

    def get_insight_selectors(self) -> str:
        pass
