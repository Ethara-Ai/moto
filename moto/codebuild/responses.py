import json
import re
from typing import Any

from moto.core.responses import BaseResponse
from moto.utilities.utils import get_partition

from .exceptions import (
    InvalidInputException,
    ResourceAlreadyExistsException,
    ResourceNotFoundException,
)
from .models import CodeBuildBackend, codebuild_backends


def _validate_required_params_source(source: dict[str, Any]) -> None:
    pass


def _validate_required_params_service_role(
    account_id: str, region_name: str, service_role: str
) -> None:
    pass


def _validate_required_params_artifacts(artifacts: dict[str, Any]) -> None:
    pass


def _validate_required_params_environment(environment: dict[str, Any]) -> None:
    pass


def _validate_required_params_project_name(name: str) -> None:
    pass


def _validate_required_params_id(build_id: str, build_ids: list[str]) -> None:
    pass


class CodeBuildResponse(BaseResponse):
    @property
    def codebuild_backend(self) -> CodeBuildBackend:
        pass

    def list_builds_for_project(self) -> str:
        pass

    def create_project(self) -> str:
        pass

    def list_projects(self) -> str:
        pass

    def batch_get_projects(self) -> str:
        pass

    def start_build(self) -> str:
        pass

    def batch_get_builds(self) -> str:
        pass

    def list_builds(self) -> str:
        pass

    def delete_project(self) -> str:
        pass

    def stop_build(self) -> str:
        pass
