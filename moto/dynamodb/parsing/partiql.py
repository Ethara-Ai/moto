from typing import TYPE_CHECKING, Any, Optional

from moto.dynamodb.exceptions import MockValidationException, ResourceNotFoundException

if TYPE_CHECKING:
    from py_partiql_parser import QueryMetadata


def query(
    statement: str, source_data: dict[str, list[Any]], parameters: list[dict[str, Any]]
) -> tuple[
    list[dict[str, Any]],
    dict[str, list[tuple[Optional[dict[str, Any]], Optional[dict[str, Any]]]]],
]:
    pass


def get_query_metadata(statement: str) -> "QueryMetadata":
    pass
