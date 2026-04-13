import json

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse
from moto.core.utils import iso_8601_datetime_with_milliseconds

from .models import GreengrassBackend, greengrass_backends


class GreengrassResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="greengrass")

    @property
    def greengrass_backend(self) -> GreengrassBackend:
        pass

    def list_core_definitions(self) -> str:
        pass

    def create_core_definition(self) -> TYPE_RESPONSE:
        pass

    def get_core_definition(self) -> str:
        pass

    def delete_core_definition(self) -> str:
        pass

    def update_core_definition(self) -> str:
        pass

    def create_core_definition_version(self) -> TYPE_RESPONSE:
        pass

    def list_core_definition_versions(self) -> str:
        pass

    def get_core_definition_version(self) -> str:
        pass

    def create_device_definition(self) -> TYPE_RESPONSE:
        pass

    def list_device_definitions(self) -> str:
        pass

    def create_device_definition_version(self) -> TYPE_RESPONSE:
        pass

    def list_device_definition_versions(self) -> str:
        pass

    def get_device_definition(self) -> str:
        pass

    def delete_device_definition(self) -> str:
        pass

    def update_device_definition(self) -> str:
        pass

    def get_device_definition_version(self) -> str:
        pass

    def create_resource_definition(self) -> TYPE_RESPONSE:
        pass

    def list_resource_definitions(self) -> str:
        pass

    def get_resource_definition(self) -> str:
        pass

    def delete_resource_definition(self) -> str:
        pass

    def update_resource_definition(self) -> str:
        pass

    def create_resource_definition_version(self) -> TYPE_RESPONSE:
        pass

    def list_resource_definition_versions(self) -> str:
        pass

    def get_resource_definition_version(self) -> str:
        pass

    def create_function_definition(self) -> TYPE_RESPONSE:
        pass

    def list_function_definitions(self) -> str:
        pass

    def get_function_definition(self) -> str:
        pass

    def delete_function_definition(self) -> str:
        pass

    def update_function_definition(self) -> str:
        pass

    def create_function_definition_version(self) -> TYPE_RESPONSE:
        pass

    def list_function_definition_versions(self) -> str:
        pass

    def get_function_definition_version(self) -> str:
        pass

    def create_subscription_definition(self) -> TYPE_RESPONSE:
        pass

    def list_subscription_definitions(self) -> str:
        pass

    def get_subscription_definition(self) -> str:
        pass

    def delete_subscription_definition(self) -> str:
        pass

    def update_subscription_definition(self) -> str:
        pass

    def create_subscription_definition_version(self) -> TYPE_RESPONSE:
        pass

    def list_subscription_definition_versions(self) -> str:
        pass

    def get_subscription_definition_version(self) -> str:
        pass

    def create_group(self) -> TYPE_RESPONSE:
        pass

    def list_groups(self) -> str:
        pass

    def get_group(self) -> str:
        group_id = self.path.split("/")[-1]
        res = self.greengrass_backend.get_group(group_id=group_id)
        return json.dumps(res.to_dict())  # type: ignore

    def delete_group(self) -> str:
        pass

    def update_group(self) -> str:
        pass

    def create_group_version(self) -> TYPE_RESPONSE:
        pass

    def list_group_versions(self) -> str:
        pass

    def get_group_version(self) -> str:
        pass

    def create_deployment(self) -> str:
        group_id = self.path.split("/")[-2]
        group_version_id = self._get_param("GroupVersionId")
        deployment_type = self._get_param("DeploymentType")
        deployment_id = self._get_param("DeploymentId")

        res = self.greengrass_backend.create_deployment(
            group_id=group_id,
            group_version_id=group_version_id,
            deployment_type=deployment_type,
            deployment_id=deployment_id,
        )
        return json.dumps(res.to_dict())

    def list_deployments(self) -> str:
        pass

    def get_deployment_status(self) -> str:
        pass

    def reset_deployments(self) -> str:
        pass

    def associate_role_to_group(self) -> str:
        pass

    def get_associated_role(self) -> str:
        pass

    def disassociate_role_from_group(self) -> str:
        pass
