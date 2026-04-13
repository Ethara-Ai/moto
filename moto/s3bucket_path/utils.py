from typing import Optional
from urllib.parse import urlparse


def bucket_name_from_url(url: str) -> Optional[str]:
    pass


def parse_key_name(path: str) -> str:
    return "/".join(path.split("/")[2:])
