import io
from typing import Optional

import multipart


def get_body_from_form_data(
    body: bytes, boundary: str
) -> tuple[Optional[bytes], dict[str, str]]:
    pass
