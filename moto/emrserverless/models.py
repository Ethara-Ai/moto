"""EMRServerlessBackend class with methods for supported APIs."""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any, Optional, Union

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import utcnow
from moto.utilities.utils import get_partition

from .exceptions import (
    AccessDeniedException,
    ResourceNotFoundException,
    ValidationException,
)
from .utils import (
    default_auto_start_configuration,
    default_auto_stop_configuration,
    random_appplication_id,
    random_job_id,
)

APPLICATION_ARN_TEMPLATE = "arn:{partition}:emr-serverless:{region}:{account_id}:/applications/{application_id}"
JOB_RUN_ARN_TEMPLATE = "arn:{partition}:emr-serverless:{region}:{account_id}:/applications/{application_id}/jobruns/{job_run_id}"

# Defaults used for creating an EMR Serverless application
APPLICATION_STATUS = "STARTED"
JOB_STATUS = "SUCCESS"


class Application(BaseModel):
    def __init__(
        self,
        name: str,
        release_label: str,
        application_type: str,
        client_token: str,
        account_id: str,
        region_name: str,
        initial_capacity: str,
        maximum_capacity: str,
        tags: dict[str, str],
        auto_start_configuration: str,
        auto_stop_configuration: str,
        network_configuration: Optional[dict[str, Any]],
    ):
        # Provided parameters
        self.name = name
        self.release_label = release_label
        self.type = application_type.capitalize()
        self.client_token = client_token
        self.initial_capacity = initial_capacity
        self.maximum_capacity = maximum_capacity
        self.auto_start_configuration = (
            auto_start_configuration or default_auto_start_configuration()
        )
        self.auto_stop_configuration = (
            auto_stop_configuration or default_auto_stop_configuration()
        )
        self.network_configuration = network_configuration
        self.tags: dict[str, str] = tags or {}

        # Service-generated-parameters
        self.id = random_appplication_id()
        self.arn = APPLICATION_ARN_TEMPLATE.format(
            partition="aws",
            region=region_name,
            account_id=account_id,
            application_id=self.id,
        )
        self.state = APPLICATION_STATUS
        self.state_details = ""
        self.created_at = utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        self.updated_at = self.created_at


class JobRun(BaseModel):
    def __init__(
        self,
        application_id: str,
        client_token: str,
        execution_role_arn: str,
        account_id: str,
        region_name: str,
        release_label: str,
        application_type: str,
        job_driver: Optional[dict[str, dict[str, Union[str, list[str]]]]],
        configuration_overrides: Optional[dict[str, Union[list[Any], dict[str, Any]]]],
        tags: Optional[dict[str, str]],
        network_configuration: Optional[dict[str, list[str]]],
        execution_timeout_minutes: Optional[int],
        name: Optional[str],
    ):
        self.name = name
        self.application_id = application_id
        self.client_token = client_token
        self.execution_role_arn = execution_role_arn
        self.job_driver = job_driver
        self.configuration_overrides = configuration_overrides
        self.network_configuration = network_configuration
        self.execution_timeout_minutes = execution_timeout_minutes or 720

        # Service-generated-parameters
        self.id = random_job_id()

        self.arn = JOB_RUN_ARN_TEMPLATE.format(
            partition="aws",
            account_id=account_id,
            application_id=self.application_id,
            region=region_name,
            job_run_id=self.id,
        )

        self.release_label = release_label
        self.application_type = application_type

        self.state = JOB_STATUS
        self.state_details: Optional[str] = None

        self.created_by: Optional[str] = None

        self.created_at = utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        self.updated_at = self.created_at

        self.total_execution_duration_seconds: int = 0
        self.billed_resource_utilization: dict[str, float] = {
            "vCPUHour": 0.0,
            "memoryGBHour": 0.0,
            "storageGBHour": 0.0,
        }

        self.tags = tags


class EMRServerlessBackend(BaseBackend):
    """Implementation of EMRServerless APIs."""

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.region_name = region_name
        self.partition = get_partition(region_name)
        self.applications: dict[str, Application] = {}
        self.job_runs: dict[
            str, list[JobRun]
        ] = {}  # {application_id: [job_run1, job_run2]}

    def create_application(
        self,
        name: str,
        release_label: str,
        application_type: str,
        client_token: str,
        initial_capacity: str,
        maximum_capacity: str,
        tags: dict[str, str],
        auto_start_configuration: str,
        auto_stop_configuration: str,
        network_configuration: Optional[dict[str, Any]],
    ) -> Application:
        pass

    def delete_application(self, application_id: str) -> None:
        pass

    def get_application(self, application_id: str) -> Application:
        if application_id not in self.applications.keys():
            raise ResourceNotFoundException(application_id)

        return self.applications[application_id]

    def list_applications(self, states: Optional[list[str]]) -> list[Application]:
        pass

    def start_application(self, application_id: str) -> None:
        pass

    def stop_application(self, application_id: str) -> None:
        pass

    def update_application(
        self,
        application_id: str,
        initial_capacity: Optional[str],
        maximum_capacity: Optional[str],
        auto_start_configuration: Optional[str],
        auto_stop_configuration: Optional[str],
        network_configuration: Optional[dict[str, Any]],
    ) -> Application:
        pass

    def start_job_run(
        self,
        application_id: str,
        client_token: str,
        execution_role_arn: str,
        job_driver: Optional[dict[str, dict[str, Union[str, list[str]]]]],
        configuration_overrides: Optional[dict[str, Union[list[Any], dict[str, Any]]]],
        tags: Optional[dict[str, str]],
        execution_timeout_minutes: Optional[int],
        name: Optional[str],
    ) -> JobRun:
        pass

    def get_job_run(self, application_id: str, job_run_id: str) -> JobRun:
        pass

    def cancel_job_run(self, application_id: str, job_run_id: str) -> tuple[str, str]:
        # implement here
        pass

    def list_job_runs(
        self,
        application_id: str,
        created_at_after: Optional[datetime],
        created_at_before: Optional[datetime],
        states: Optional[list[str]],
    ) -> list[JobRun]:
        pass


emrserverless_backends = BackendDict(EMRServerlessBackend, "emr-serverless")
