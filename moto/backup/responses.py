"""Handles incoming backup requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import BackupBackend, backup_backends


class BackupResponse(BaseResponse):
    """Handler for Backup requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="backup")

    @property
    def backup_backend(self) -> BackupBackend:
        """Return backend instance specific for this region."""
        pass

    def create_backup_plan(self) -> str:
        pass

    def get_backup_plan(self) -> str:
        pass

    def delete_backup_plan(self) -> str:
        pass

    def list_backup_plans(self) -> str:
        pass

    def create_backup_vault(self) -> str:
        pass

    def delete_backup_vault(self) -> EmptyResult:
        pass

    def describe_backup_vault(self) -> ActionResult:
        pass

    def list_backup_vaults(self) -> str:
        pass

    def list_tags(self) -> str:
        resource_arn = unquote(self.path.split("/")[-2])
        tags = self.backup_backend.list_tags(
            resource_arn=resource_arn,
        )
        return json.dumps({"Tags": tags})

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = unquote(self.path.split("/")[-1])
        tags = params.get("Tags")
        self.backup_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return "{}"

    def untag_resource(self) -> str:
        pass

    def put_backup_vault_lock_configuration(self) -> str:
        pass

    def delete_backup_vault_lock_configuration(self) -> str:
        pass

    def list_report_plans(self) -> ActionResult:
        pass

    def create_report_plan(self) -> ActionResult:
        pass

    def describe_report_plan(self) -> ActionResult:
        pass

    def delete_report_plan(self) -> EmptyResult:
        pass
