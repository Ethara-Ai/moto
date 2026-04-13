"""SecurityHubBackend class with methods for supported APIs."""

import datetime
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.organizations.exceptions import (
    AWSOrganizationsNotInUseException,
    OrganizationsClientError,
)
from moto.organizations.models import organizations_backends
from moto.securityhub.exceptions import InvalidInputException
from moto.securityhub.exceptions import SecurityHubClientError as RESTError
from moto.utilities.paginator import paginate


class Finding(BaseModel):
    def __init__(self, finding_id: str, finding_data: dict[str, Any]):
        self.id = finding_id
        self.data = finding_data

    def as_dict(self) -> dict[str, Any]:
        return self.data


class SecurityHubBackend(BaseBackend):
    """Implementation of SecurityHub APIs."""

    PAGINATION_MODEL = {
        "get_findings": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "Id",
            "fail_on_invalid_token": True,
        },
        "list_members": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 50,
            "unique_attribute": "AccountId",
            "fail_on_invalid_token": False,
        },
    }

    _org_configs: dict[str, dict[str, Any]] = {}

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.findings: list[Finding] = []
        self.region_name = region_name
        self.org_backend = organizations_backends[self.account_id]["aws"]
        self.enabled_at: Optional[str] = None
        self.enabled = False
        self.members: dict[str, dict[str, str]] = {}

    def _get_org_config(self) -> dict[str, Any]:
        """Get organization config for the current account."""
        pass

    def enable_security_hub(
        self,
        enable_default_standards: bool = True,
        tags: Optional[dict[str, str]] = None,
    ) -> dict[str, Any]:
        pass

    def disable_security_hub(self) -> dict[str, Any]:
        pass

    def describe_hub(self, hub_arn: Optional[str] = None) -> dict[str, Any]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_findings(
        self,
        filters: Optional[dict[str, Any]] = None,
        sort_criteria: Optional[list[dict[str, str]]] = None,
        max_results: Optional[int] = None,
    ) -> list[dict[str, str]]:
        """
        Filters and SortCriteria is not yet implemented
        """
        pass

    def batch_import_findings(
        self, findings: list[dict[str, Any]]
    ) -> tuple[int, int, list[dict[str, Any]]]:
        pass

    def enable_organization_admin_account(self, admin_account_id: str) -> None:
        pass

    def update_organization_configuration(
        self,
        auto_enable: bool,
        auto_enable_standards: Optional[str] = None,
        organization_configuration: Optional[dict[str, Any]] = None,
    ) -> None:
        pass

    def get_administrator_account(self) -> dict[str, Any]:
        pass

    def describe_organization_configuration(self) -> dict[str, Any]:
        pass

    def create_members(
        self, account_details: list[dict[str, str]]
    ) -> list[dict[str, str]]:
        pass

    def get_members(
        self, account_ids: list[str]
    ) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)  # type: ignore[misc]
    def list_members(
        self, only_associated: Optional[bool] = None
    ) -> list[dict[str, str]]:
        pass

    def get_master_account(self) -> dict[str, Any]:
        pass


securityhub_backends = BackendDict(SecurityHubBackend, "securityhub")
