"""Handles incoming scheduler requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import EventBridgeSchedulerBackend, scheduler_backends


class EventBridgeSchedulerResponse(BaseResponse):
    """Handler for EventBridgeScheduler requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="scheduler")

    @property
    def scheduler_backend(self) -> EventBridgeSchedulerBackend:
        """Return backend instance specific for this region."""
        pass

    def create_schedule(self) -> str:
        pass

    def get_schedule(self) -> str:
        pass

    def delete_schedule(self) -> str:
        pass

    def update_schedule(self) -> str:
        pass

    def list_schedules(self) -> str:
        pass

    def create_schedule_group(self) -> str:
        pass

    def get_schedule_group(self) -> str:
        pass

    def delete_schedule_group(self) -> str:
        pass

    def list_schedule_groups(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.uri.split("/tags/")[-1])
        tags = self.scheduler_backend.list_tags_for_resource(resource_arn)
        return json.dumps(tags)

    def tag_resource(self) -> str:
        resource_arn = unquote(self.uri.split("/tags/")[-1])
        tags = json.loads(self.body)["Tags"]
        self.scheduler_backend.tag_resource(resource_arn, tags)
        return "{}"

    def untag_resource(self) -> str:
        pass
