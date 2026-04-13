import json
from typing import Any

from moto.core.responses import BaseResponse

from .models import ResourceAccessManagerBackend, ram_backends


class ResourceAccessManagerResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="ram")

    @property
    def ram_backend(self) -> ResourceAccessManagerBackend:
        pass

    @property
    def request_params(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def create_resource_share(self) -> str:
        pass

    def get_resource_shares(self) -> str:
        pass

    def update_resource_share(self) -> str:
        pass

    def delete_resource_share(self) -> str:
        pass

    def enable_sharing_with_aws_organization(self) -> str:
        pass

    def get_resource_share_associations(self) -> str:
        pass

    def list_resource_types(self) -> str:
        pass

    def list_permissions(self) -> str:
        pass
