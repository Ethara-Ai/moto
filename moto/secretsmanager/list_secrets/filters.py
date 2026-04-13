import re
from collections.abc import Iterator
from typing import TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ..models import FakeSecret, ReplicaSecret


def name_filter(secret: "FakeSecret", names: list[str]) -> bool:
    pass


def description_filter(secret: "FakeSecret", descriptions: list[str]) -> bool:
    pass


def owning_service_filter(secret: "FakeSecret", owning_services: list[str]) -> bool:
    pass


def tag_key(secret: Union["FakeSecret", "ReplicaSecret"], tag_keys: list[str]) -> bool:
    pass


def tag_value(
    secret: Union["FakeSecret", "ReplicaSecret"], tag_values: list[str]
) -> bool:
    pass


def filter_all(secret: Union["FakeSecret", "ReplicaSecret"], values: list[str]) -> bool:
    pass


def _matcher(
    patterns: list[str],
    strings: list[str],
    match_prefix: bool = True,
    case_sensitive: bool = True,
) -> bool:
    pass


def _match_pattern(
    pattern: str, value: str, match_prefix: bool = True, case_sensitive: bool = True
) -> bool:
    pass


def split_words(s: str) -> list[str]:
    """
    Secrets are split by special characters first (/, +, _, etc)
    Partial results are then split again by UpperCasing
    """
    pass


def split_by_uppercase(s: Union[str, list[str]]) -> Iterator[str]:
    """
    Split a string into words. Words are recognized by upper case letters, i.e.:
    test   -> [test]
    MyTest -> [My, Test]
    """
    pass
