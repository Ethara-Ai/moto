"""Handles incoming lakeformation requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import BaseResponse

from .exceptions import InvalidInput
from .models import (
    LakeFormationBackend,
    ListPermissionsResource,
    ListPermissionsResourceDatabase,
    ListPermissionsResourceDataLocation,
    ListPermissionsResourceTable,
    RessourceType,
    lakeformation_backends,
)


class LakeFormationResponse(BaseResponse):
    """Handler for LakeFormation requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="lakeformation")

    @property
    def lakeformation_backend(self) -> LakeFormationBackend:
        """Return backend instance specific for this region."""
        pass

    def describe_resource(self) -> str:
        pass

    def deregister_resource(self) -> str:
        pass

    def register_resource(self) -> str:
        pass

    def list_resources(self) -> str:
        pass

    def get_data_lake_settings(self) -> str:
        pass

    def put_data_lake_settings(self) -> str:
        pass

    def grant_permissions(self) -> str:
        pass

    def revoke_permissions(self) -> str:
        pass

    def list_permissions(self) -> str:
        pass

    def create_lf_tag(self) -> str:
        pass

    def get_lf_tag(self) -> str:
        pass

    def delete_lf_tag(self) -> str:
        pass

    def list_lf_tags(self) -> str:
        pass

    def update_lf_tag(self) -> str:
        pass

    def list_data_cells_filter(self) -> str:
        pass

    def batch_grant_permissions(self) -> str:
        pass

    def batch_revoke_permissions(self) -> str:
        pass

    def add_lf_tags_to_resource(self) -> str:
        pass

    def get_resource_lf_tags(self) -> str:
        pass

    def remove_lf_tags_from_resource(self) -> str:
        pass
