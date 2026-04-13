"""Handles incoming bedrock requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import BedrockBackend, bedrock_backends


class BedrockResponse(BaseResponse):
    """Handler for Bedrock requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="bedrock")

    @property
    def bedrock_backend(self) -> BedrockBackend:
        """Return backend instance specific for this region."""
        pass

    def create_model_customization_job(self) -> str:
        pass

    def get_model_customization_job(self) -> str:
        pass

    def get_model_invocation_logging_configuration(self) -> str:
        pass

    def put_model_invocation_logging_configuration(self) -> None:
        pass

    def tag_resource(self) -> None:
        params = json.loads(self.body)
        resource_arn = params.get("resourceARN")
        tags = params.get("tags")
        self.bedrock_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("resourceARN")
        tags = self.bedrock_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"tags": tags})

    def get_custom_model(self) -> str:
        pass

    def list_custom_models(self) -> str:
        pass

    def list_model_customization_jobs(self) -> str:
        pass

    def delete_custom_model(self) -> str:
        pass

    def stop_model_customization_job(self) -> str:
        pass

    def delete_model_invocation_logging_configuration(self) -> str:
        pass
