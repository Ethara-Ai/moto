"""Handles incoming connectcampaigns requests, invokes methods, returns responses."""

import json
from typing import Optional

from moto.core.responses import BaseResponse

from .models import ConnectCampaignServiceBackend, connectcampaigns_backends


class ConnectCampaignServiceResponse(BaseResponse):
    """Handler for ConnectCampaignService requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="connectcampaigns")

    @property
    def connectcampaigns_backend(self) -> ConnectCampaignServiceBackend:
        """Return backend instance specific for this region."""
        pass

    def create_campaign(self) -> str:
        pass

    def delete_campaign(self) -> str:
        pass

    def describe_campaign(self) -> str:
        pass

    def get_connect_instance_config(self) -> str:
        pass

    def start_instance_onboarding_job(self) -> str:
        pass

    def start_campaign(self) -> str:
        pass

    def stop_campaign(self) -> str:
        pass

    def pause_campaign(self) -> str:
        pass

    def resume_campaign(self) -> str:
        pass

    def get_campaign_state(self) -> str:
        pass

    def list_campaigns(self) -> str:
        pass

    def tag_resource(self) -> str:
        arn = self._get_param("arn")
        tags = self._get_param("tags")
        self.connectcampaigns_backend.tag_resource(
            arn=arn,
            tags=tags,
        )
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        arn = self._get_param("arn")
        tags = self.connectcampaigns_backend.list_tags_for_resource(
            arn=arn,
        )
        return json.dumps({"tags": tags})
