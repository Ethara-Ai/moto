import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import GuardDutyBackend, guardduty_backends


class GuardDutyResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="guardduty")

    @property
    def guardduty_backend(self) -> GuardDutyBackend:
        pass

    def create_filter(self) -> str:
        pass

    def create_detector(self) -> str:
        pass

    def delete_detector(self) -> str:
        pass

    def delete_filter(self) -> str:
        pass

    def enable_organization_admin_account(self) -> str:
        pass

    def list_organization_admin_accounts(self) -> str:
        pass

    def list_detectors(self) -> str:
        pass

    def get_detector(self) -> str:
        pass

    def get_filter(self) -> str:
        pass

    def update_detector(self) -> str:
        pass

    def update_filter(self) -> str:
        pass

    def get_administrator_account(self) -> str:
        """Get administrator account details."""
        pass
