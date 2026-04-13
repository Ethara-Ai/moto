import json
import urllib

from moto.core.responses import BaseResponse

from .models import PanoramaBackend, panorama_backends


class PanoramaResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="panorama")

    @property
    def panorama_backend(self) -> PanoramaBackend:
        pass

    def provision_device(self) -> str:
        pass

    def describe_device(self) -> str:
        pass

    def list_devices(
        self,
    ) -> str:
        pass

    def update_device_metadata(self) -> str:
        pass

    def delete_device(self) -> str:
        pass

    def create_node_from_template_job(self) -> str:
        pass

    def describe_node_from_template_job(self) -> str:
        pass

    def list_nodes(self) -> str:
        pass

    def create_application_instance(self) -> str:
        pass

    def describe_application_instance(self) -> str:
        pass

    def describe_application_instance_details(self) -> str:
        pass

    def list_application_instances(self) -> str:
        pass
