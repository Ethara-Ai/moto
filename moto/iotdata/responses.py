import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import IoTDataPlaneBackend, iotdata_backends


class IoTDataPlaneResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="iot-data")

    def setup_class(
        self, request: Any, full_url: str, headers: Any, use_raw_body: bool = False
    ) -> None:
        pass

    @property
    def iotdata_backend(self) -> IoTDataPlaneBackend:
        pass

    def update_thing_shadow(self) -> str:
        pass

    def get_thing_shadow(self) -> str:
        pass

    def delete_thing_shadow(self) -> str:
        pass

    def publish(self) -> str:
        topic = self.path.split("/topics/")[-1]
        # a uri parameter containing forward slashes is not correctly url encoded when we're running in server mode.
        # https://github.com/pallets/flask/issues/900
        topic = unquote(topic) if "%" in topic else topic
        self.iotdata_backend.publish(topic=topic, payload=self.body)
        return json.dumps({})

    def list_named_shadows_for_thing(self) -> str:
        pass
