from collections import OrderedDict
from datetime import date
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.utilities.utils import get_partition

from .exceptions import (
    ContainerNotFoundException,
    PolicyNotFoundException,
    ResourceNotFoundException,
)


class Container(BaseModel):
    def __init__(self, **kwargs: Any):
        self.arn = kwargs.get("arn")
        self.name = kwargs.get("name")
        self.endpoint = kwargs.get("endpoint")
        self.status = kwargs.get("status")
        self.creation_time = kwargs.get("creation_time")
        self.lifecycle_policy: Optional[str] = None
        self.policy: Optional[str] = None
        self.metric_policy: Optional[str] = None
        self.tags = kwargs.get("tags")

    def to_dict(self, exclude: Optional[list[str]] = None) -> dict[str, Any]:
        data = {
            "ARN": self.arn,
            "Name": self.name,
            "Endpoint": self.endpoint,
            "Status": self.status,
            "CreationTime": self.creation_time,
            "Tags": self.tags,
        }
        if exclude:
            for key in exclude:
                del data[key]
        return data


class MediaStoreBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self._containers: dict[str, Container] = OrderedDict()

    def create_container(self, name: str, tags: dict[str, str]) -> Container:
        pass

    def delete_container(self, name: str) -> None:
        pass

    def describe_container(self, name: str) -> Container:
        pass

    def list_containers(self) -> list[dict[str, Any]]:
        """
        Pagination is not yet implemented
        """
        pass

    def list_tags_for_resource(self, name: str) -> Optional[dict[str, str]]:
        if name not in self._containers:
            raise ContainerNotFoundException()
        tags = self._containers[name].tags
        return tags

    def put_lifecycle_policy(self, container_name: str, lifecycle_policy: str) -> None:
        pass

    def get_lifecycle_policy(self, container_name: str) -> str:
        pass

    def put_container_policy(self, container_name: str, policy: str) -> None:
        pass

    def get_container_policy(self, container_name: str) -> str:
        pass

    def put_metric_policy(self, container_name: str, metric_policy: str) -> None:
        pass

    def get_metric_policy(self, container_name: str) -> str:
        pass


mediastore_backends = BackendDict(MediaStoreBackend, "mediastore")
