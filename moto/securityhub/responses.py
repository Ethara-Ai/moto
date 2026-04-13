"""Handles incoming securityhub requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import BaseResponse

from .models import SecurityHubBackend, securityhub_backends


class SecurityHubResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="securityhub")

    @property
    def securityhub_backend(self) -> SecurityHubBackend:
        pass

    def enable_security_hub(self) -> str:
        pass

    def disable_security_hub(self) -> str:
        pass

    def describe_hub(self) -> str:
        pass

    def get_findings(self) -> str:
        pass

    def batch_import_findings(self) -> str:
        pass

    def enable_organization_admin_account(self) -> str:
        pass

    def update_organization_configuration(self) -> str:
        pass

    def get_administrator_account(self) -> str:
        pass

    def describe_organization_configuration(self) -> str:
        pass

    def create_members(self) -> str:
        pass

    def get_members(self) -> str:
        pass

    def list_members(self) -> str:
        pass

    def get_master_account(self) -> str:
        pass
