import json
from typing import Any

from moto.core.responses import BaseResponse

from .exceptions import SWFSerializationException, SWFValidationException
from .models import GenericType, SWFBackend, swf_backends


class SWFResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="swf")

    @property
    def swf_backend(self) -> SWFBackend:
        pass

    # SWF parameters are passed through a JSON body, so let's ease retrieval
    @property
    def _params(self) -> Any:  # type: ignore[misc]
        pass

    def _check_int(self, parameter: Any) -> None:
        pass

    def _check_float_or_int(self, parameter: Any) -> None:
        pass

    def _check_none_or_string(self, parameter: Any) -> None:
        pass

    def _check_string(self, parameter: Any) -> None:
        pass

    def _check_none_or_list_of_strings(self, parameter: Any) -> None:
        pass

    def _check_list_of_strings(self, parameter: Any) -> None:
        pass

    def _check_exclusivity(self, **kwargs: Any) -> None:
        pass

    def _list_types(self, kind: str) -> str:
        pass

    def _describe_type(self, kind: str) -> str:
        pass

    def _deprecate_type(self, kind: str) -> str:
        pass

    def _undeprecate_type(self, kind: str) -> str:
        pass

    # TODO: implement pagination
    def list_domains(self) -> str:
        pass

    def list_closed_workflow_executions(self) -> str:
        pass

    def list_open_workflow_executions(self) -> str:
        pass

    def register_domain(self) -> str:
        pass

    def deprecate_domain(self) -> str:
        pass

    def undeprecate_domain(self) -> str:
        pass

    def describe_domain(self) -> str:
        pass

    # TODO: implement pagination
    def list_activity_types(self) -> str:
        pass

    def register_activity_type(self) -> str:
        pass

    def deprecate_activity_type(self) -> str:
        pass

    def undeprecate_activity_type(self) -> str:
        pass

    def describe_activity_type(self) -> str:
        pass

    def list_workflow_types(self) -> str:
        pass

    def register_workflow_type(self) -> str:
        pass

    def deprecate_workflow_type(self) -> str:
        pass

    def undeprecate_workflow_type(self) -> str:
        pass

    def describe_workflow_type(self) -> str:
        pass

    def start_workflow_execution(self) -> str:
        pass

    def describe_workflow_execution(self) -> str:
        pass

    def get_workflow_execution_history(self) -> str:
        pass

    def poll_for_decision_task(self) -> str:
        pass

    def count_pending_decision_tasks(self) -> str:
        pass

    def respond_decision_task_completed(self) -> str:
        pass

    def poll_for_activity_task(self) -> str:
        pass

    def count_pending_activity_tasks(self) -> str:
        pass

    def respond_activity_task_completed(self) -> str:
        pass

    def respond_activity_task_failed(self) -> str:
        pass

    def terminate_workflow_execution(self) -> str:
        pass

    def record_activity_task_heartbeat(self) -> str:
        pass

    def signal_workflow_execution(self) -> str:
        pass
