"""Handles incoming pipes requests, invokes methods, returns responses."""

import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import ValidationException
from .models import EventBridgePipesBackend, pipes_backends


class EventBridgePipesResponse(BaseResponse):
    """Handler for EventBridgePipes requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="pipes")

    @property
    def pipes_backend(self) -> EventBridgePipesBackend:
        pass

    def create_pipe(self) -> ActionResult:
        pass

    def describe_pipe(self) -> ActionResult:
        pass

    def delete_pipe(self) -> ActionResult:
        pass

    def tag_resource(self) -> ActionResult:
        resource_arn = unquote(self.uri.split("/tags/")[-1])
        body_params = json.loads(self.body) if self.body else {}
        tags = body_params.get("Tags") or body_params.get("tags")
        if not tags:
            raise ValidationException("Tags is a required parameter")

        self.pipes_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_arn = unquote(self.uri.split("/tags/")[-1])
        tags = self.pipes_backend.list_tags_for_resource(resource_arn)
        return ActionResult({"tags": tags})

    def list_pipes(self) -> ActionResult:
        pass

    def start_pipe(self) -> ActionResult:
        pass

    def stop_pipe(self) -> ActionResult:
        pass
