import json
import re
from re import Pattern
from typing import Any, Optional

from .exceptions import (
    DisabledCompatibilityVersioningException,
    GeneralGSRAlreadyExistsException,
    GeneralResourceNumberLimitExceededException,
    InvalidCompatibilityException,
    InvalidDataFormatException,
    InvalidNumberOfTagsException,
    InvalidRegistryIdBothParamsProvidedException,
    InvalidSchemaDefinitionException,
    InvalidSchemaIdBothParamsProvidedException,
    InvalidSchemaIdNotProvidedException,
    InvalidSchemaVersionIdProvidedWithOtherParamsException,
    InvalidSchemaVersionNumberBothParamsProvidedException,
    InvalidSchemaVersionNumberNotProvidedException,
    ParamValueContainsInvalidCharactersException,
    RegistryNotFoundException,
    ResourceNameTooLongException,
    SchemaNotFoundException,
    SchemaVersionMetadataLimitExceededException,
)
from .glue_schema_registry_constants import (
    ARN_PATTERN,
    DEFAULT_REGISTRY_NAME,
    DESCRIPTION_PATTERN,
    LATEST_VERSION,
    MAX_ARN_LENGTH,
    MAX_DESCRIPTION_LENGTH,
    MAX_REGISTRIES_ALLOWED,
    MAX_REGISTRY_NAME_LENGTH,
    MAX_SCHEMA_DEFINITION_LENGTH,
    MAX_SCHEMA_NAME_LENGTH,
    MAX_SCHEMA_VERSION_METADATA_ALLOWED,
    MAX_SCHEMA_VERSION_METADATA_LENGTH,
    MAX_SCHEMA_VERSIONS_ALLOWED,
    MAX_SCHEMAS_ALLOWED,
    MAX_TAGS_ALLOWED,
    METADATA_KEY,
    METADATA_VALUE,
    REGISTRY_ARN,
    REGISTRY_NAME,
    RESOURCE_NAME_PATTERN,
    SCHEMA_ARN,
    SCHEMA_DEFINITION,
    SCHEMA_NAME,
    SCHEMA_VERSION_ID,
    SCHEMA_VERSION_ID_PATTERN,
    SCHEMA_VERSION_METADATA_PATTERN,
    VERSION_NUMBER,
)


def validate_registry_name_pattern_and_length(param_value: str) -> None:
    pass


def validate_arn_pattern_and_length(param_value: str) -> None:
    pass


def validate_description_pattern_and_length(param_value: str) -> None:
    pass


def validate_schema_name_pattern_and_length(param_value: str) -> None:
    pass


def validate_schema_version_metadata_key_pattern_and_length(param_value: str) -> None:
    pass


def validate_schema_version_metadata_value_pattern_and_length(param_value: str) -> None:
    pass


def validate_param_pattern_and_length(
    param_value: str, param_name: str, max_name_length: int, pattern: Pattern[str]
) -> None:
    pass


def validate_schema_definition(schema_definition: str, data_format: str) -> None:
    pass


def validate_schema_definition_length(schema_definition: str) -> None:
    pass


def validate_schema_version_id_pattern(schema_version_id: str) -> None:
    pass


def validate_number_of_tags(tags: dict[str, str]) -> None:
    pass


def validate_registry_id(
    registry_id: dict[str, Any], registries: dict[str, Any]
) -> str:
    pass


def validate_registry_params(
    registries: Any,
    registry_name: str,
    description: Optional[str] = None,
    tags: Optional[dict[str, str]] = None,
) -> None:
    pass


def validate_schema_id(
    schema_id: dict[str, str], registries: dict[str, Any]
) -> tuple[str, str, Optional[str]]:
    pass


def validate_schema_params(
    registry: Any,
    schema_name: str,
    data_format: str,
    compatibility: str,
    schema_definition: str,
    num_schemas: int,
    description: Optional[str] = None,
    tags: Optional[dict[str, str]] = None,
) -> None:
    pass


def validate_register_schema_version_params(
    registry_name: str,
    schema_name: str,
    schema_arn: Optional[str],
    num_schema_versions: int,
    schema_definition: str,
    compatibility: str,
    data_format: str,
) -> None:
    pass


def validate_schema_version_params(  # type: ignore[return]
    registries: dict[str, Any],
    schema_id: Optional[dict[str, Any]],
    schema_version_id: Optional[str],
    schema_version_number: Optional[dict[str, Any]],
) -> tuple[
    Optional[str],
    Optional[str],
    Optional[str],
    Optional[str],
    Optional[str],
    Optional[str],
]:
    pass


def validate_schema_version_number(
    registries: dict[str, Any],
    registry_name: str,
    schema_name: str,
    schema_version_number: dict[str, str],
) -> tuple[str, str]:
    pass


def validate_schema_version_metadata_pattern_and_length(
    metadata_key_value: dict[str, str],
) -> tuple[str, str]:
    pass


def validate_number_of_schema_version_metadata_allowed(
    metadata: dict[str, Any],
) -> None:
    pass


def get_schema_version_if_definition_exists(
    schema_versions: Any, data_format: str, schema_definition: str
) -> Optional[dict[str, Any]]:
    pass


def get_put_schema_version_metadata_response(
    schema_id: dict[str, Any],
    schema_version_number: Optional[dict[str, str]],
    schema_version_id: str,
    metadata_key_value: dict[str, str],
) -> dict[str, Any]:
    pass


def delete_schema_response(
    schema_name: str, schema_arn: str, status: str
) -> dict[str, Any]:
    pass
