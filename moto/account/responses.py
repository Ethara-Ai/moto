"""Handles incoming account requests, invokes methods, returns responses."""

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import UnknownContactType
from .models import ALLOWED_CONTACT_TYPES, account_backends


class AccountResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="account")

    def put_alternate_contact(self) -> ActionResult:
        pass

    def get_alternate_contact(self) -> ActionResult:
        pass

    def delete_alternate_contact(self) -> EmptyResult:
        pass

    def _get_account_id(self) -> str:
        pass

    def _get_contact_type(self, account_id: str) -> str:
        pass
