import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import AppConfigBackend, appconfig_backends


class AppConfigResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="appconfig")

    @property
    def appconfig_backend(self) -> AppConfigBackend:
        pass

    def create_application(self) -> str:
        pass

    def delete_application(self) -> str:
        pass

    def get_application(self) -> str:
        app_id = self._get_param("ApplicationId")
        app = self.appconfig_backend.get_application(app_id)
        return json.dumps(app.to_json())

    def update_application(self) -> str:
        pass

    def create_configuration_profile(self) -> str:
        pass

    def delete_configuration_profile(self) -> str:
        pass

    def get_configuration_profile(self) -> str:
        pass

    def update_configuration_profile(self) -> str:
        pass

    def list_configuration_profiles(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        arn = unquote(self.path.split("/tags/")[-1])
        tags = self.appconfig_backend.list_tags_for_resource(arn)
        return json.dumps({"Tags": tags})

    def tag_resource(self) -> str:
        arn = unquote(self.path.split("/tags/")[-1])
        tags = self._get_param("Tags")
        self.appconfig_backend.tag_resource(arn, tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    def create_hosted_configuration_version(self) -> tuple[str, dict[str, Any]]:
        pass

    def get_hosted_configuration_version(self) -> tuple[str, dict[str, Any]]:
        pass

    def delete_hosted_configuration_version(self) -> str:
        pass
