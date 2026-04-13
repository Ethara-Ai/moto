import datetime
import json
from typing import Any
from urllib.parse import urlparse

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse
from moto.core.utils import utcnow

INSTANCE_METADATA = {
    "ami-id": "ami-moto-virtual",
    "ami-launch-index": "0",
    "ami-manifest-path": "(unknown)",
    "hostname": "moto-instance.ec2.internal",
    "instance-action": "none",
    "instance-id": "i-fake",
    "instance-life-cycle": "on-demand",
    "instance-type": "moto.virtual",
    "local-hostname": "moto-instance.ec2.internal",
    "local-ipv4": "127.0.0.1",
    "mac": "00:de:ad:be:ef:00",
    "placement/availability-zone": "us-east-1a",
    "placement/availability-zone-id": "use1-az1",
    "placement/region": "us-east-1",
    "profile": "default-hvm",
    "public-hostname": "moto-instance.compute-1.amazonaws.com",
    "public-ipv4": "198.51.100.1",
    "reservation-id": "r-moto-virtual",
    "security-groups": "moto-default",
}


class InstanceMetadataResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name=None)

    def backends(self) -> None:
        pass

    @staticmethod
    def metadata_response(  # type: ignore
        request: Any,
        full_url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        """
        Mock response for localhost metadata

        http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AESDG-chapter-instancedata.html
        """
        pass
