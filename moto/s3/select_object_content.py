import binascii
import struct
from typing import Any, Optional


def parse_query(text_input: str, query: str) -> tuple[list[dict[str, Any]], int]:
    from py_partiql_parser import S3SelectParser

    parser = S3SelectParser(source_data=text_input)
    result = parser.parse(query)
    return result, parser.bytes_scanned


def _create_header(key: bytes, value: bytes) -> bytes:
    pass


def _create_message(
    content_type: Optional[bytes], event_type: bytes, payload: bytes
) -> bytes:
    pass


def _create_stats_message(bytes_scanned: int, bytes_returned: int) -> bytes:
    pass


def _create_data_message(payload: bytes) -> bytes:
    # https://docs.aws.amazon.com/AmazonS3/latest/API/RESTSelectObjectAppendix.html
    pass


def _create_end_message() -> bytes:
    pass


def serialize_select(data_list: list[bytes], bytes_scanned: int) -> bytes:
    pass
