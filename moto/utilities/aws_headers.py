from collections.abc import Callable
from functools import wraps
from typing import TYPE_CHECKING, Any, Optional, TypeVar

if TYPE_CHECKING:
    from typing_extensions import Protocol
else:
    Protocol = object

import binascii

TypeDec = TypeVar("TypeDec", bound=Callable[..., Any])


class GenericFunction(Protocol):
    def __call__(self, *args: Any, **kwargs: Any) -> Any: ...


def gen_amz_crc32(response: Any, headerdict: Optional[dict[str, Any]] = None) -> int:
    pass


def gen_amzn_requestid_long(headerdict: Optional[dict[str, Any]] = None) -> str:
    pass


def amz_crc32(f: TypeDec) -> GenericFunction:
    @wraps(f)
    pass
