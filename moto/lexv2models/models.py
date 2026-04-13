"""LexModelsV2Backend class with methods for supported APIs."""

import uuid
from datetime import datetime
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend

from ..utilities.tagging_service import TaggingService


class FakeBot:
    failure_reasons: list[str]

    def __init__(
        self,
        account_id: str,
        region_name: str,
        bot_name: str,
        description: str,
        role_arn: str,
        data_privacy: Optional[dict[str, Any]],
        idle_session_ttl_in_seconds: int,
        bot_type: str,
        bot_members: Optional[dict[str, Any]],
    ):
        self.account_id = account_id
        self.region_name = region_name

        self.id = str(uuid.uuid4())
        self.bot_name = bot_name
        self.description = description
        self.role_arn = role_arn
        self.data_privacy = data_privacy
        self.idle_session_ttl_in_seconds = idle_session_ttl_in_seconds
        self.bot_type = bot_type
        self.bot_members = bot_members
        self.status = "CREATING"
        self.creation_date_time = datetime.now().isoformat()
        self.last_updated_date_time = datetime.now().isoformat()
        self.failure_reasons = []

        self.arn = self._generate_arn()

    def _generate_arn(self) -> str:
        return f"arn:aws:lex:{self.region_name}:{self.account_id}:bot/{self.id}"


class FakeBotAlias:
    parent_bot_networks: list[str]
    history_events: list[str]

    def __init__(
        self,
        account_id: str,
        region_name: str,
        bot_alias_name: str,
        description: str,
        bot_version: str,
        bot_alias_locale_settings: Optional[dict[str, Any]],
        conversation_log_settings: Optional[dict[str, Any]],
        sentiment_analysis_settings: Optional[dict[str, Any]],
        bot_id: str,
    ):
        self.account_id = account_id
        self.region_name = region_name

        self.id = str(uuid.uuid4())
        self.bot_alias_name = bot_alias_name
        self.description = description
        self.bot_version = bot_version
        self.bot_alias_locale_settings = bot_alias_locale_settings
        self.conversation_log_settings = conversation_log_settings
        self.sentiment_analysis_settings = sentiment_analysis_settings
        self.status = "CREATING"
        self.bot_id = bot_id
        self.creation_date_time = datetime.now().isoformat()
        self.last_updated_date_time = datetime.now().isoformat()
        self.parent_bot_networks = []
        self.history_events = []

        self.arn = self._generate_arn()

    def _generate_arn(self) -> str:
        return f"arn:aws:lex:{self.region_name}:{self.account_id}:bot-alias/${self.bot_id}/${self.id}"


class FakeResourcePolicy:
    def __init__(self, resource_arn: str, policy: str):
        self.resource_arn = resource_arn
        self.policy = policy
        self.revision_id = str(uuid.uuid4())


class LexModelsV2Backend(BaseBackend):
    """Implementation of LexModelsV2 APIs."""

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.bots: dict[str, FakeBot] = {}
        self.bot_aliases: dict[str, FakeBotAlias] = {}
        self.resource_policies: dict[str, FakeResourcePolicy] = {}
        self.tagger = TaggingService()

    def create_bot(
        self,
        bot_name: str,
        description: str,
        role_arn: str,
        data_privacy: Optional[dict[str, Any]],
        idle_session_ttl_in_seconds: int,
        bot_tags: Optional[dict[str, str]],
        test_bot_alias_tags: Optional[dict[str, str]],
        bot_type: str,
        bot_members: Optional[dict[str, Any]],
    ) -> dict[str, Any]:
        pass

    def describe_bot(self, bot_id: str) -> dict[str, Any]:
        pass

    def update_bot(
        self,
        bot_id: str,
        bot_name: str,
        description: str,
        role_arn: str,
        data_privacy: Optional[dict[str, Any]],
        idle_session_ttl_in_seconds: int,
        bot_type: str,
        bot_members: Optional[dict[str, Any]],
    ) -> dict[str, Any]:
        pass

    def list_bots(self) -> list[dict[str, Any]]:
        pass

    def delete_bot(
        self, bot_id: str, skip_resource_in_use_check: bool
    ) -> tuple[str, str]:
        pass

    def create_bot_alias(
        self,
        bot_alias_name: str,
        description: str,
        bot_version: str,
        bot_alias_locale_settings: Optional[dict[str, Any]],
        conversation_log_settings: Optional[dict[str, Any]],
        sentiment_analysis_settings: Optional[dict[str, Any]],
        bot_id: str,
        tags: Optional[dict[str, str]],
    ) -> dict[str, Any]:
        pass

    def describe_bot_alias(self, bot_alias_id: str, bot_id: str) -> dict[str, Any]:
        pass

    def update_bot_alias(
        self,
        bot_alias_id: str,
        bot_alias_name: str,
        description: str,
        bot_version: str,
        bot_alias_locale_settings: Optional[dict[str, Any]],
        conversation_log_settings: Optional[dict[str, Any]],
        sentiment_analysis_settings: Optional[dict[str, Any]],
        bot_id: str,
    ) -> dict[str, Any]:
        pass

    def list_bot_aliases(
        self, bot_id: str, max_results: int
    ) -> tuple[list[dict[str, Any]], Optional[str]]:
        pass

    def delete_bot_alias(
        self, bot_alias_id: str, bot_id: str, skip_resource_in_use_check: bool
    ) -> tuple[str, str, str]:
        pass

    def create_resource_policy(self, resource_arn: str, policy: str) -> tuple[str, str]:
        pass

    def describe_resource_policy(self, resource_arn: str) -> tuple[str, str, str]:
        pass

    def update_resource_policy(
        self, resource_arn: str, policy: str, expected_revision_id: str
    ) -> tuple[str, str]:
        pass

    def delete_resource_policy(
        self, resource_arn: str, expected_revision_id: str
    ) -> tuple[str, str]:
        rp = self.resource_policies[resource_arn]
        if expected_revision_id != rp.revision_id:
            raise Exception("Revision ID mismatch")
        rp = self.resource_policies.pop(resource_arn)
        return rp.resource_arn, rp.revision_id

    def tag_resource(self, resource_arn: str, tags: dict[str, str]) -> None:
        tags_list = [{"Key": k, "Value": v} for k, v in tags.items()]
        self.tagger.tag_resource(resource_arn, tags_list)

    def untag_resource(self, resource_arn: str, tag_keys: list[str]) -> None:
        pass

    def list_tags_for_resource(self, resource_arn: str) -> dict[str, str]:
        return self.tagger.get_tag_dict_for_resource(resource_arn)


lexv2models_backends = BackendDict(LexModelsV2Backend, "lexv2-models")
