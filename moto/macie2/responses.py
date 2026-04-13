import json

from moto.core.responses import BaseResponse

from .models import MacieBackend, macie2_backends


class MacieResponse(BaseResponse):
    """Handles API requests for the Macie service."""

    def __init__(self) -> None:
        super().__init__(service_name="macie2")

    @property
    def macie_backend(self) -> MacieBackend:
        pass

    def create_invitations(self) -> str:
        pass

    def list_invitations(self) -> str:
        pass

    def decline_invitations(self) -> str:
        pass

    def accept_invitation(self) -> str:
        pass

    def list_members(self) -> str:
        pass

    def get_administrator_account(self) -> str:
        pass

    def delete_member(self) -> str:
        member_account_id = self.path.split("/")[-1]
        self.macie_backend.delete_member(member_account_id)
        return "{}"

    def disassociate_member(self) -> str:
        pass

    def get_macie_session(self) -> str:
        pass

    def enable_macie(self) -> str:
        pass

    def disable_macie(self) -> str:
        pass

    def enable_organization_admin_account(self) -> str:
        pass

    def list_organization_admin_accounts(self) -> str:
        pass
