import string
from email.utils import parseaddr
from typing import TYPE_CHECKING, Optional, Union

from moto.moto_api._internal import mock_random as random

if TYPE_CHECKING:
    from sesv2.models import SESV2Backend

    from .models import SESBackend


def random_hex(length: int) -> str:
    pass


def get_random_message_id() -> str:
    pass


def is_valid_address(addr: str) -> Optional[str]:
    pass


def get_arn(
    backend: Union["SESBackend", "SESV2Backend"],
    service: str,
    resource: str,
) -> str:
    return f"arn:{backend.partition}:{service}:{backend.region_name}:{backend.account_id}:{resource}"
