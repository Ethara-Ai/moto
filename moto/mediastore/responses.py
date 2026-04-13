import json

from moto.core.responses import BaseResponse

from .models import MediaStoreBackend, mediastore_backends


class MediaStoreResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="mediastore")

    @property
    def mediastore_backend(self) -> MediaStoreBackend:
        pass

    def create_container(self) -> str:
        pass

    def delete_container(self) -> str:
        pass

    def describe_container(self) -> str:
        pass

    def list_containers(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        name = self._get_param("Resource")
        tags = self.mediastore_backend.list_tags_for_resource(name)
        return json.dumps({"Tags": tags})

    def put_lifecycle_policy(self) -> str:
        pass

    def get_lifecycle_policy(self) -> str:
        pass

    def put_container_policy(self) -> str:
        pass

    def get_container_policy(self) -> str:
        pass

    def put_metric_policy(self) -> str:
        pass

    def get_metric_policy(self) -> str:
        pass
