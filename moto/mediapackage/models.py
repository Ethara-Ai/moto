from collections import OrderedDict
from typing import Any

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.utilities.utils import get_partition

from .exceptions import ClientError


class Channel(BaseModel):
    def __init__(self, **kwargs: Any):
        self.arn = kwargs.get("arn")
        self.channel_id = kwargs.get("channel_id")
        self.description = kwargs.get("description")
        self.tags = kwargs.get("tags")

    def to_dict(self) -> dict[str, Any]:
        return {
            "arn": self.arn,
            "id": self.channel_id,
            "description": self.description,
            "tags": self.tags,
        }


class OriginEndpoint(BaseModel):
    def __init__(self, **kwargs: Any):
        self.arn = kwargs.get("arn")
        self.authorization = kwargs.get("authorization")
        self.channel_id = kwargs.get("channel_id")
        self.cmaf_package = kwargs.get("cmaf_package")
        self.dash_package = kwargs.get("dash_package")
        self.description = kwargs.get("description")
        self.hls_package = kwargs.get("hls_package")
        self.id = kwargs.get("endpoint_id")
        self.manifest_name = kwargs.get("manifest_name")
        self.mss_package = kwargs.get("mss_package")
        self.origination = kwargs.get("origination")
        self.startover_window_seconds = kwargs.get("startover_window_seconds")
        self.tags = kwargs.get("tags")
        self.time_delay_seconds = kwargs.get("time_delay_seconds")
        self.url = kwargs.get("url")
        self.whitelist = kwargs.get("whitelist")

    def to_dict(self) -> dict[str, Any]:
        return {
            "arn": self.arn,
            "authorization": self.authorization,
            "channelId": self.channel_id,
            "cmafPackage": self.cmaf_package,
            "dashPackage": self.dash_package,
            "description": self.description,
            "hlsPackage": self.hls_package,
            "id": self.id,
            "manifestName": self.manifest_name,
            "mssPackage": self.mss_package,
            "origination": self.origination,
            "startoverWindowSeconds": self.startover_window_seconds,
            "tags": self.tags,
            "timeDelaySeconds": self.time_delay_seconds,
            "url": self.url,
            "whitelist": self.whitelist,
        }


class MediaPackageBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self._channels: dict[str, Channel] = OrderedDict()
        self._origin_endpoints: dict[str, OriginEndpoint] = OrderedDict()

    def create_channel(
        self, description: str, channel_id: str, tags: dict[str, str]
    ) -> Channel:
        pass

    def list_channels(self) -> list[dict[str, Any]]:
        pass

    def describe_channel(self, channel_id: str) -> Channel:
        pass

    def delete_channel(self, channel_id: str) -> Channel:
        pass

    def create_origin_endpoint(
        self,
        authorization: dict[str, str],
        channel_id: str,
        cmaf_package: dict[str, Any],
        dash_package: dict[str, Any],
        description: str,
        hls_package: dict[str, Any],
        endpoint_id: str,
        manifest_name: str,
        mss_package: dict[str, Any],
        origination: str,
        startover_window_seconds: int,
        tags: dict[str, str],
        time_delay_seconds: int,
        whitelist: list[str],
    ) -> OriginEndpoint:
        pass

    def describe_origin_endpoint(self, endpoint_id: str) -> OriginEndpoint:
        pass

    def list_origin_endpoints(self) -> list[dict[str, Any]]:
        pass

    def delete_origin_endpoint(self, endpoint_id: str) -> OriginEndpoint:
        pass

    def update_origin_endpoint(
        self,
        authorization: dict[str, str],
        cmaf_package: dict[str, Any],
        dash_package: dict[str, Any],
        description: str,
        hls_package: dict[str, Any],
        endpoint_id: str,
        manifest_name: str,
        mss_package: dict[str, Any],
        origination: str,
        startover_window_seconds: int,
        time_delay_seconds: int,
        whitelist: list[str],
    ) -> OriginEndpoint:
        pass


mediapackage_backends = BackendDict(MediaPackageBackend, "mediapackage")
