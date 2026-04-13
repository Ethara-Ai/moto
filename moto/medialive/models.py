from collections import OrderedDict
from typing import Any

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.moto_api._internal import mock_random
from moto.utilities.utils import get_partition


class Input(BaseModel):
    def __init__(self, **kwargs: Any):
        self.arn = kwargs.get("arn")
        self.attached_channels = kwargs.get("attached_channels", [])
        self.destinations = kwargs.get("destinations", [])
        self.id = kwargs.get("input_id")
        self.input_class = kwargs.get("input_class", "STANDARD")
        self.input_devices = kwargs.get("input_devices", [])
        self.input_source_type = kwargs.get("input_source_type", "STATIC")
        self.media_connect_flows = kwargs.get("media_connect_flows", [])
        self.name = kwargs.get("name")
        self.role_arn = kwargs.get("role_arn")
        self.security_groups = kwargs.get("security_groups", [])
        self.sources = kwargs.get("sources", [])
        # Possible states: 'CREATING'|'DETACHED'|'ATTACHED'|'DELETING'|'DELETED'
        self.state = kwargs.get("state")
        self.tags = kwargs.get("tags")
        self.type = kwargs.get("input_type")

    def _resolve_transient_states(self) -> None:
        # Resolve transient states before second call
        # (to simulate AWS taking its sweet time with these things)
        pass


class Channel(BaseModel):
    def __init__(self, **kwargs: Any):
        self.arn = kwargs.get("arn")
        self.cdi_input_specification = kwargs.get("cdi_input_specification")
        self.channel_class = kwargs.get("channel_class", "STANDARD")
        self.destinations = kwargs.get("destinations")
        self.egress_endpoints = kwargs.get("egress_endpoints", [])
        self.encoder_settings = kwargs.get("encoder_settings")
        self.id = kwargs.get("channel_id")
        self.input_attachments = kwargs.get("input_attachments")
        self.input_specification = kwargs.get("input_specification")
        self.log_level = kwargs.get("log_level")
        self.name = kwargs.get("name")
        self.pipeline_details = kwargs.get("pipeline_details", [])
        self.role_arn = kwargs.get("role_arn")
        self.state = kwargs.get("state")
        self.tags = kwargs.get("tags")
        self._previous_state = None

    @property
    def pipelines_running_count(self) -> int:
        pass

    def _resolve_transient_states(self) -> None:
        # Resolve transient states before second call
        # (to simulate AWS taking its sweet time with these things)
        pass


class MediaLiveBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self._channels: dict[str, Channel] = OrderedDict()
        self._inputs: dict[str, Input] = OrderedDict()

    def create_channel(
        self,
        cdi_input_specification: dict[str, Any],
        channel_class: str,
        destinations: list[dict[str, Any]],
        encoder_settings: dict[str, Any],
        input_attachments: list[dict[str, Any]],
        input_specification: dict[str, str],
        log_level: str,
        name: str,
        role_arn: str,
        tags: dict[str, str],
    ) -> Channel:
        """
        The RequestID and Reserved parameters are not yet implemented
        """
        pass

    def list_channels(self) -> list[Channel]:
        pass

    def describe_channel(self, channel_id: str) -> Channel:
        pass

    def delete_channel(self, channel_id: str) -> Channel:
        pass

    def start_channel(self, channel_id: str) -> Channel:
        pass

    def stop_channel(self, channel_id: str) -> Channel:
        pass

    def update_channel(
        self,
        channel_id: str,
        cdi_input_specification: dict[str, str],
        destinations: list[dict[str, Any]],
        encoder_settings: dict[str, Any],
        input_attachments: list[dict[str, Any]],
        input_specification: dict[str, str],
        log_level: str,
        name: str,
        role_arn: str,
    ) -> Channel:
        pass

    def create_input(
        self,
        destinations: list[dict[str, str]],
        input_devices: list[dict[str, str]],
        input_security_groups: list[str],
        media_connect_flows: list[dict[str, str]],
        name: str,
        role_arn: str,
        sources: list[dict[str, str]],
        tags: dict[str, str],
        input_type: str,
    ) -> Input:
        """
        The VPC and RequestId parameters are not yet implemented
        """
        pass

    def describe_input(self, input_id: str) -> Input:
        pass

    def list_inputs(self) -> list[Input]:
        pass

    def delete_input(self, input_id: str) -> None:
        pass

    def update_input(
        self,
        destinations: list[dict[str, str]],
        input_devices: list[dict[str, str]],
        input_id: str,
        input_security_groups: list[str],
        media_connect_flows: list[dict[str, str]],
        name: str,
        role_arn: str,
        sources: list[dict[str, str]],
    ) -> Input:
        pass


medialive_backends = BackendDict(MediaLiveBackend, "medialive")
