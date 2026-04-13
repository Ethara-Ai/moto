from collections.abc import Iterable
from typing import Any

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import unix_time
from moto.utilities.utils import get_partition

from .exceptions import ResourceNotFoundException


class Schema(BaseModel):
    def __init__(
        self,
        account_id: str,
        region: str,
        name: str,
        schema: dict[str, Any],
        domain: str,
    ):
        self.name = name
        self.schema = schema
        self.domain = domain
        self.arn = f"arn:{get_partition(region)}:personalize:{region}:{account_id}:schema/{name}"
        self.created = unix_time()

    def to_dict(self, full: bool = True) -> dict[str, Any]:
        d: dict[str, Any] = {
            "name": self.name,
            "schemaArn": self.arn,
            "domain": self.domain,
            "creationDateTime": self.created,
            "lastUpdatedDateTime": self.created,
        }
        if full:
            d["schema"] = self.schema
        return d


class PersonalizeBackend(BaseBackend):
    """Implementation of Personalize APIs."""

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.schemas: dict[str, Schema] = {}

    def create_schema(self, name: str, schema_dict: dict[str, Any], domain: str) -> str:
        pass

    def delete_schema(self, schema_arn: str) -> None:
        pass

    def describe_schema(self, schema_arn: str) -> Schema:
        pass

    def list_schemas(self) -> Iterable[Schema]:
        """
        Pagination is not yet implemented
        """
        pass


personalize_backends = BackendDict(PersonalizeBackend, "personalize")
