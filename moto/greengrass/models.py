import json
import re
from collections import OrderedDict
from collections.abc import Iterable
from datetime import datetime
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import iso_8601_datetime_with_milliseconds, utcnow
from moto.moto_api._internal import mock_random
from moto.utilities.utils import get_partition

from .exceptions import (
    GreengrassClientError,
    IdNotFoundException,
    InvalidContainerDefinitionException,
    InvalidInputException,
    MissingCoreException,
    ResourceNotFoundException,
    VersionNotFoundException,
)


class FakeCoreDefinition(BaseModel):
    def __init__(self, account_id: str, region_name: str, name: str):
        self.region_name = region_name
        self.name = name
        self.id = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/cores/{self.id}"
        self.created_at_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
            "Name": self.name,
        }


class FakeCoreDefinitionVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        core_definition_id: str,
        definition: dict[str, Any],
    ):
        self.region_name = region_name
        self.core_definition_id = core_definition_id
        self.definition = definition
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/cores/{self.core_definition_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()

    def to_dict(self, include_detail: bool = False) -> dict[str, Any]:
        obj: dict[str, Any] = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.core_definition_id,
            "Version": self.version,
        }

        if include_detail:
            obj["Definition"] = self.definition

        return obj


class FakeDeviceDefinition(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        name: str,
        initial_version: dict[str, Any],
    ):
        self.region_name = region_name
        self.id = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/devices/{self.id}"
        self.created_at_datetime = utcnow()
        self.update_at_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""
        self.name = name
        self.initial_version = initial_version

    def to_dict(self) -> dict[str, Any]:
        res = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.update_at_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
        }
        if self.name is not None:
            res["Name"] = self.name
        return res


class FakeDeviceDefinitionVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        device_definition_id: str,
        devices: list[dict[str, Any]],
    ):
        self.region_name = region_name
        self.device_definition_id = device_definition_id
        self.devices = devices
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/devices/{self.device_definition_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()

    def to_dict(self, include_detail: bool = False) -> dict[str, Any]:
        obj: dict[str, Any] = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.device_definition_id,
            "Version": self.version,
        }

        if include_detail:
            obj["Definition"] = {"Devices": self.devices}

        return obj


class FakeResourceDefinition(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        name: str,
        initial_version: dict[str, Any],
    ):
        self.region_name = region_name
        self.id = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/resources/{self.id}"
        self.created_at_datetime = utcnow()
        self.update_at_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""
        self.name = name
        self.initial_version = initial_version

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.update_at_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
            "Name": self.name,
        }


class FakeResourceDefinitionVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        resource_definition_id: str,
        resources: list[dict[str, Any]],
    ):
        self.region_name = region_name
        self.resource_definition_id = resource_definition_id
        self.resources = resources
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(region_name)}:greengrass:{region_name}:{account_id}:greengrass/definition/resources/{self.resource_definition_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Definition": {"Resources": self.resources},
            "Id": self.resource_definition_id,
            "Version": self.version,
        }


class FakeFunctionDefinition(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        name: str,
        initial_version: dict[str, Any],
    ):
        self.region_name = region_name
        self.id = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/definition/functions/{self.id}"
        self.created_at_datetime = utcnow()
        self.update_at_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""
        self.name = name
        self.initial_version = initial_version

    def to_dict(self) -> dict[str, Any]:
        res = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.update_at_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
        }
        if self.name is not None:
            res["Name"] = self.name
        return res


class FakeFunctionDefinitionVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        function_definition_id: str,
        functions: list[dict[str, Any]],
        default_config: dict[str, Any],
    ):
        self.region_name = region_name
        self.function_definition_id = function_definition_id
        self.functions = functions
        self.default_config = default_config
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/definition/functions/{self.function_definition_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Definition": {"Functions": self.functions},
            "Id": self.function_definition_id,
            "Version": self.version,
        }


class FakeSubscriptionDefinition(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        name: str,
        initial_version: dict[str, Any],
    ):
        self.region_name = region_name
        self.id = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/definition/subscriptions/{self.id}"
        self.created_at_datetime = utcnow()
        self.update_at_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""
        self.name = name
        self.initial_version = initial_version

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.update_at_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
            "Name": self.name,
        }


class FakeSubscriptionDefinitionVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        subscription_definition_id: str,
        subscriptions: list[dict[str, Any]],
    ):
        self.region_name = region_name
        self.subscription_definition_id = subscription_definition_id
        self.subscriptions = subscriptions
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/definition/subscriptions/{self.subscription_definition_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()

    def to_dict(self) -> dict[str, Any]:
        return {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Definition": {"Subscriptions": self.subscriptions},
            "Id": self.subscription_definition_id,
            "Version": self.version,
        }


class FakeGroup(BaseModel):
    def __init__(self, account_id: str, region_name: str, name: str):
        self.region_name = region_name
        self.group_id = str(mock_random.uuid4())
        self.name = name
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/groups/{self.group_id}"
        self.created_at_datetime = utcnow()
        self.last_updated_datetime = utcnow()
        self.latest_version = ""
        self.latest_version_arn = ""

    def to_dict(self) -> dict[str, Any]:
        obj = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.group_id,
            "LastUpdatedTimestamp": iso_8601_datetime_with_milliseconds(
                self.last_updated_datetime
            ),
            "LatestVersion": self.latest_version,
            "LatestVersionArn": self.latest_version_arn,
            "Name": self.name,
        }
        return obj


class FakeGroupVersion(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        group_id: str,
        core_definition_version_arn: Optional[str],
        device_definition_version_arn: Optional[str],
        function_definition_version_arn: Optional[str],
        resource_definition_version_arn: Optional[str],
        subscription_definition_version_arn: Optional[str],
    ):
        self.region_name = region_name
        self.group_id = group_id
        self.version = str(mock_random.uuid4())
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:greengrass/groups/{self.group_id}/versions/{self.version}"
        self.created_at_datetime = utcnow()
        self.core_definition_version_arn = core_definition_version_arn
        self.device_definition_version_arn = device_definition_version_arn
        self.function_definition_version_arn = function_definition_version_arn
        self.resource_definition_version_arn = resource_definition_version_arn
        self.subscription_definition_version_arn = subscription_definition_version_arn

    def to_dict(self, include_detail: bool = False) -> dict[str, Any]:
        definition = {}
        if self.core_definition_version_arn:
            definition["CoreDefinitionVersionArn"] = self.core_definition_version_arn

        if self.device_definition_version_arn:
            definition["DeviceDefinitionVersionArn"] = (
                self.device_definition_version_arn
            )

        if self.function_definition_version_arn:
            definition["FunctionDefinitionVersionArn"] = (
                self.function_definition_version_arn
            )

        if self.resource_definition_version_arn:
            definition["ResourceDefinitionVersionArn"] = (
                self.resource_definition_version_arn
            )

        if self.subscription_definition_version_arn:
            definition["SubscriptionDefinitionVersionArn"] = (
                self.subscription_definition_version_arn
            )

        obj: dict[str, Any] = {
            "Arn": self.arn,
            "CreationTimestamp": iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            ),
            "Id": self.group_id,
            "Version": self.version,
        }

        if include_detail:
            obj["Definition"] = definition

        return obj


class FakeDeployment(BaseModel):
    def __init__(
        self,
        account_id: str,
        region_name: str,
        group_id: str,
        group_arn: str,
        deployment_type: str,
    ):
        self.region_name = region_name
        self.id = str(mock_random.uuid4())
        self.group_id = group_id
        self.group_arn = group_arn
        self.created_at_datetime = utcnow()
        self.update_at_datetime = utcnow()
        self.deployment_status = "InProgress"
        self.deployment_type = deployment_type
        self.arn = f"arn:{get_partition(self.region_name)}:greengrass:{self.region_name}:{account_id}:/greengrass/groups/{self.group_id}/deployments/{self.id}"

    def to_dict(self, include_detail: bool = False) -> dict[str, Any]:
        obj = {"DeploymentId": self.id, "DeploymentArn": self.arn}

        if include_detail:
            obj["CreatedAt"] = iso_8601_datetime_with_milliseconds(
                self.created_at_datetime
            )
            obj["DeploymentType"] = self.deployment_type
            obj["GroupArn"] = self.group_arn

        return obj


class FakeAssociatedRole(BaseModel):
    def __init__(self, role_arn: str):
        self.role_arn = role_arn
        self.associated_at = utcnow()

    def to_dict(self, include_detail: bool = False) -> dict[str, Any]:
        obj = {"AssociatedAt": iso_8601_datetime_with_milliseconds(self.associated_at)}
        if include_detail:
            obj["RoleArn"] = self.role_arn

        return obj


class FakeDeploymentStatus(BaseModel):
    def __init__(
        self,
        deployment_type: str,
        updated_at: datetime,
        deployment_status: str = "InProgress",
    ):
        self.deployment_type = deployment_type
        self.update_at_datetime = updated_at
        self.deployment_status = deployment_status

    def to_dict(self) -> dict[str, Any]:
        return {
            "DeploymentStatus": self.deployment_status,
            "DeploymentType": self.deployment_type,
            "UpdatedAt": iso_8601_datetime_with_milliseconds(self.update_at_datetime),
        }


class GreengrassBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.groups: dict[str, FakeGroup] = OrderedDict()
        self.group_role_associations: dict[str, FakeAssociatedRole] = OrderedDict()
        self.group_versions: dict[str, dict[str, FakeGroupVersion]] = OrderedDict()
        self.core_definitions: dict[str, FakeCoreDefinition] = OrderedDict()
        self.core_definition_versions: dict[
            str, dict[str, FakeCoreDefinitionVersion]
        ] = OrderedDict()
        self.device_definitions: dict[str, FakeDeviceDefinition] = OrderedDict()
        self.device_definition_versions: dict[
            str, dict[str, FakeDeviceDefinitionVersion]
        ] = OrderedDict()
        self.function_definitions: dict[str, FakeFunctionDefinition] = OrderedDict()
        self.function_definition_versions: dict[
            str, dict[str, FakeFunctionDefinitionVersion]
        ] = OrderedDict()
        self.resource_definitions: dict[str, FakeResourceDefinition] = OrderedDict()
        self.resource_definition_versions: dict[
            str, dict[str, FakeResourceDefinitionVersion]
        ] = OrderedDict()
        self.subscription_definitions: dict[str, FakeSubscriptionDefinition] = (
            OrderedDict()
        )
        self.subscription_definition_versions: dict[
            str, dict[str, FakeSubscriptionDefinitionVersion]
        ] = OrderedDict()
        self.deployments: dict[str, FakeDeployment] = OrderedDict()

    def create_core_definition(
        self, name: str, initial_version: dict[str, Any]
    ) -> FakeCoreDefinition:
        pass

    def list_core_definitions(self) -> Iterable[FakeCoreDefinition]:
        pass

    def get_core_definition(self, core_definition_id: str) -> FakeCoreDefinition:
        pass

    def delete_core_definition(self, core_definition_id: str) -> None:
        pass

    def update_core_definition(self, core_definition_id: str, name: str) -> None:
        pass

    def create_core_definition_version(
        self, core_definition_id: str, cores: list[dict[str, Any]]
    ) -> FakeCoreDefinitionVersion:
        pass

    def list_core_definition_versions(
        self, core_definition_id: str
    ) -> Iterable[FakeCoreDefinitionVersion]:
        pass

    def get_core_definition_version(
        self, core_definition_id: str, core_definition_version_id: str
    ) -> FakeCoreDefinitionVersion:
        pass

    def create_device_definition(
        self, name: str, initial_version: dict[str, Any]
    ) -> FakeDeviceDefinition:
        pass

    def list_device_definitions(self) -> Iterable[FakeDeviceDefinition]:
        pass

    def create_device_definition_version(
        self, device_definition_id: str, devices: list[dict[str, Any]]
    ) -> FakeDeviceDefinitionVersion:
        pass

    def list_device_definition_versions(
        self, device_definition_id: str
    ) -> Iterable[FakeDeviceDefinitionVersion]:
        pass

    def get_device_definition(self, device_definition_id: str) -> FakeDeviceDefinition:
        pass

    def delete_device_definition(self, device_definition_id: str) -> None:
        pass

    def update_device_definition(self, device_definition_id: str, name: str) -> None:
        pass

    def get_device_definition_version(
        self, device_definition_id: str, device_definition_version_id: str
    ) -> FakeDeviceDefinitionVersion:
        pass

    def create_resource_definition(
        self, name: str, initial_version: dict[str, Any]
    ) -> FakeResourceDefinition:
        pass

    def list_resource_definitions(self) -> Iterable[FakeResourceDefinition]:
        pass

    def get_resource_definition(
        self, resource_definition_id: str
    ) -> FakeResourceDefinition:
        pass

    def delete_resource_definition(self, resource_definition_id: str) -> None:
        pass

    def update_resource_definition(
        self, resource_definition_id: str, name: str
    ) -> None:
        pass

    def create_resource_definition_version(
        self, resource_definition_id: str, resources: list[dict[str, Any]]
    ) -> FakeResourceDefinitionVersion:
        pass

    def list_resource_definition_versions(
        self, resource_definition_id: str
    ) -> Iterable[FakeResourceDefinitionVersion]:
        pass

    def get_resource_definition_version(
        self, resource_definition_id: str, resource_definition_version_id: str
    ) -> FakeResourceDefinitionVersion:
        pass

    @staticmethod
    def _validate_resources(resources: list[dict[str, Any]]) -> None:  # type: ignore[misc]
        pass

    def create_function_definition(
        self, name: str, initial_version: dict[str, Any]
    ) -> FakeFunctionDefinition:
        pass

    def list_function_definitions(self) -> list[FakeFunctionDefinition]:
        pass

    def get_function_definition(
        self, function_definition_id: str
    ) -> FakeFunctionDefinition:
        pass

    def delete_function_definition(self, function_definition_id: str) -> None:
        pass

    def update_function_definition(
        self, function_definition_id: str, name: str
    ) -> None:
        pass

    def create_function_definition_version(
        self,
        function_definition_id: str,
        functions: list[dict[str, Any]],
        default_config: dict[str, Any],
    ) -> FakeFunctionDefinitionVersion:
        pass

    def list_function_definition_versions(
        self, function_definition_id: str
    ) -> dict[str, FakeFunctionDefinitionVersion]:
        pass

    def get_function_definition_version(
        self, function_definition_id: str, function_definition_version_id: str
    ) -> FakeFunctionDefinitionVersion:
        pass

    @staticmethod
    def _is_valid_subscription_target_or_source(target_or_source: str) -> bool:
        pass

    @staticmethod
    def _validate_subscription_target_or_source(  # type: ignore[misc]
        subscriptions: list[dict[str, Any]],
    ) -> None:
        pass

    def create_subscription_definition(
        self, name: str, initial_version: dict[str, Any]
    ) -> FakeSubscriptionDefinition:
        pass

    def list_subscription_definitions(self) -> list[FakeSubscriptionDefinition]:
        pass

    def get_subscription_definition(
        self, subscription_definition_id: str
    ) -> FakeSubscriptionDefinition:
        pass

    def delete_subscription_definition(self, subscription_definition_id: str) -> None:
        pass

    def update_subscription_definition(
        self, subscription_definition_id: str, name: str
    ) -> None:
        pass

    def create_subscription_definition_version(
        self, subscription_definition_id: str, subscriptions: list[dict[str, Any]]
    ) -> FakeSubscriptionDefinitionVersion:
        pass

    def list_subscription_definition_versions(
        self, subscription_definition_id: str
    ) -> dict[str, FakeSubscriptionDefinitionVersion]:
        pass

    def get_subscription_definition_version(
        self, subscription_definition_id: str, subscription_definition_version_id: str
    ) -> FakeSubscriptionDefinitionVersion:
        pass

    def create_group(self, name: str, initial_version: dict[str, Any]) -> FakeGroup:
        pass

    def list_groups(self) -> list[FakeGroup]:
        pass

    def get_group(self, group_id: str) -> Optional[FakeGroup]:
        if group_id not in self.groups:
            raise IdNotFoundException("That Group Definition does not exist.")
        return self.groups.get(group_id)

    def delete_group(self, group_id: str) -> None:
        pass

    def update_group(self, group_id: str, name: str) -> None:
        pass

    def create_group_version(
        self,
        group_id: str,
        core_definition_version_arn: Optional[str],
        device_definition_version_arn: Optional[str],
        function_definition_version_arn: Optional[str],
        resource_definition_version_arn: Optional[str],
        subscription_definition_version_arn: Optional[str],
    ) -> FakeGroupVersion:
        pass

    def _validate_group_version_definitions(
        self,
        core_definition_version_arn: Optional[str] = None,
        device_definition_version_arn: Optional[str] = None,
        function_definition_version_arn: Optional[str] = None,
        resource_definition_version_arn: Optional[str] = None,
        subscription_definition_version_arn: Optional[str] = None,
    ) -> None:
        pass

    def list_group_versions(self, group_id: str) -> list[FakeGroupVersion]:
        pass

    def get_group_version(
        self, group_id: str, group_version_id: str
    ) -> FakeGroupVersion:
        pass

    def create_deployment(
        self,
        group_id: str,
        group_version_id: str,
        deployment_type: str,
        deployment_id: Optional[str] = None,
    ) -> FakeDeployment:
        deployment_types = (
            "NewDeployment",
            "Redeployment",
            "ResetDeployment",
            "ForceResetDeployment",
        )
        if deployment_type not in deployment_types:
            raise InvalidInputException(
                f"That deployment type is not valid.  Please specify one of the following types: {{{','.join(deployment_types)}}}."
            )
        if deployment_type == "Redeployment":
            if deployment_id is None:
                raise InvalidInputException(
                    "Your request is missing the following required parameter(s): {DeploymentId}."
                )
            if deployment_id not in self.deployments:
                raise InvalidInputException(
                    f"Deployment ID '{deployment_id}' is invalid."
                )

        if group_id not in self.groups:
            raise ResourceNotFoundException("That group definition does not exist.")

        if group_version_id not in self.group_versions[group_id]:
            raise ResourceNotFoundException(
                f"Version {group_version_id} of Group Definition {group_id} does not exist."
            )

        if (
            self.group_versions[group_id][group_version_id].core_definition_version_arn
            is None
        ):
            err = {
                "ErrorDetails": [
                    {
                        "DetailedErrorCode": "GG-303",
                        "DetailedErrorMessage": "You need a Greengrass Core in this Group before you can deploy.",
                    }
                ]
            }

            raise MissingCoreException(json.dumps(err))
        group_version_arn = self.group_versions[group_id][group_version_id].arn
        deployment = FakeDeployment(
            self.account_id,
            self.region_name,
            group_id,
            group_version_arn,
            deployment_type,
        )
        self.deployments[deployment.id] = deployment
        return deployment

    def list_deployments(self, group_id: str) -> list[FakeDeployment]:
        # ListDeployments API does not check specified group is exists
        pass

    def get_deployment_status(
        self, group_id: str, deployment_id: str
    ) -> FakeDeploymentStatus:
        pass

    def reset_deployments(self, group_id: str, force: bool = False) -> FakeDeployment:
        pass

    def associate_role_to_group(
        self, group_id: str, role_arn: str
    ) -> FakeAssociatedRole:
        # I don't know why, AssociateRoleToGroup does not check specified group is exists
        # So, this API allows any group id such as "a"

        pass

    def get_associated_role(self, group_id: str) -> FakeAssociatedRole:
        pass

    def disassociate_role_from_group(self, group_id: str) -> None:
        pass


greengrass_backends = BackendDict(GreengrassBackend, "greengrass")
