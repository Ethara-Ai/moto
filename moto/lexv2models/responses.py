"""Handles incoming lexv2models requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import LexModelsV2Backend, lexv2models_backends


class LexModelsV2Response(BaseResponse):
    """Handler for LexModelsV2 requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="lexv2-models")

    @property
    def lexv2models_backend(self) -> LexModelsV2Backend:
        """Return backend instance specific for this region."""
        pass

    def create_bot(self) -> str:
        pass

    def describe_bot(self) -> str:
        pass

    def update_bot(self) -> str:
        pass

    def list_bots(self) -> str:
        pass

    def delete_bot(self) -> str:
        pass

    def create_bot_alias(self) -> str:
        pass

    def describe_bot_alias(self) -> str:
        pass

    def update_bot_alias(self) -> str:
        pass

    def list_bot_aliases(self) -> str:
        pass

    def delete_bot_alias(self) -> str:
        pass

    def create_resource_policy(self) -> str:
        pass

    def describe_resource_policy(self) -> str:
        pass

    def update_resource_policy(self) -> str:
        pass

    def delete_resource_policy(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))
        expected_revision_id = self._get_param("expectedRevisionId")
        resource_arn, revision_id = self.lexv2models_backend.delete_resource_policy(
            resource_arn=resource_arn,
            expected_revision_id=expected_revision_id,
        )
        return json.dumps({"resourceArn": resource_arn, "revisionId": revision_id})

    def tag_resource(self) -> str:
        resource_arn = unquote(self.parsed_url.path.split("/tags/")[-1])
        tags = self._get_param("tags")
        self.lexv2models_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.parsed_url.path.split("/tags/")[-1])
        tags = self.lexv2models_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"tags": tags})
