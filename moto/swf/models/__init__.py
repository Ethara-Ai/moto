from time import sleep
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend

from ..exceptions import (
    SWFDomainAlreadyExistsFault,
    SWFDomainDeprecatedFault,
    SWFTypeAlreadyExistsFault,
    SWFTypeDeprecatedFault,
    SWFUnknownResourceFault,
    SWFValidationException,
)
from .activity_task import ActivityTask  # noqa
from .activity_type import ActivityType  # noqa
from .decision_task import DecisionTask  # noqa
from .domain import Domain  # noqa
from .generic_type import GenericType, TGenericType  # noqa
from .history_event import HistoryEvent  # noqa
from .timeout import Timeout  # noqa
from .timer import Timer  # noqa
from .workflow_execution import WorkflowExecution  # noqa
from .workflow_type import WorkflowType  # noqa

KNOWN_SWF_TYPES = {"activity": ActivityType, "workflow": WorkflowType}


class SWFBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.domains: list[Domain] = []

    def _get_domain(self, name: str, ignore_empty: bool = False) -> Domain:
        matching = [domain for domain in self.domains if domain.name == name]
        if not matching and not ignore_empty:
            raise SWFUnknownResourceFault("domain", name)
        if matching:
            return matching[0]
        return None  # type: ignore

    def _process_timeouts(self) -> None:
        pass

    def list_domains(
        self, status: str, reverse_order: Optional[bool] = None
    ) -> list[Domain]:
        pass

    def list_open_workflow_executions(
        self,
        domain_name: str,
        maximum_page_size: int,
        tag_filter: dict[str, str],
        reverse_order: bool,
    ) -> list[WorkflowExecution]:
        pass

    def list_closed_workflow_executions(
        self,
        domain_name: str,
        tag_filter: dict[str, str],
        close_status_filter: dict[str, str],
        maximum_page_size: int,
        reverse_order: bool,
    ) -> list[WorkflowExecution]:
        pass

    def register_domain(
        self,
        name: str,
        workflow_execution_retention_period_in_days: int,
        description: Optional[str] = None,
    ) -> None:
        pass

    def deprecate_domain(self, name: str) -> None:
        pass

    def undeprecate_domain(self, name: str) -> None:
        pass

    def describe_domain(self, name: str) -> Optional[Domain]:
        pass

    def list_types(
        self,
        kind: str,
        domain_name: str,
        status: str,
        reverse_order: Optional[bool] = None,
    ) -> list[GenericType]:
        pass

    def register_type(
        self, kind: str, domain_name: str, name: str, version: str, **kwargs: Any
    ) -> None:
        pass

    def deprecate_type(
        self, kind: str, domain_name: str, name: str, version: str
    ) -> None:
        pass

    def undeprecate_type(
        self, kind: str, domain_name: str, name: str, version: str
    ) -> None:
        pass

    def describe_type(
        self, kind: str, domain_name: str, name: str, version: str
    ) -> GenericType:
        pass

    def start_workflow_execution(
        self,
        domain_name: str,
        workflow_id: str,
        workflow_name: str,
        workflow_version: str,
        tag_list: Optional[dict[str, str]] = None,
        workflow_input: Optional[str] = None,
        **kwargs: Any,
    ) -> WorkflowExecution:
        pass

    def describe_workflow_execution(
        self, domain_name: str, run_id: str, workflow_id: str
    ) -> Optional[WorkflowExecution]:
        # process timeouts on all objects
        pass

    def poll_for_decision_task(
        self, domain_name: str, task_list: list[str], identity: Optional[str] = None
    ) -> Optional[DecisionTask]:
        # process timeouts on all objects
        pass

    def count_pending_decision_tasks(
        self, domain_name: str, task_list: list[str]
    ) -> int:
        # process timeouts on all objects
        pass

    def respond_decision_task_completed(
        self,
        task_token: str,
        decisions: Optional[list[dict[str, Any]]] = None,
        execution_context: Optional[str] = None,
    ) -> None:
        # process timeouts on all objects
        pass

    def poll_for_activity_task(
        self, domain_name: str, task_list: list[str], identity: Optional[str] = None
    ) -> Optional[ActivityTask]:
        # process timeouts on all objects
        pass

    def count_pending_activity_tasks(
        self, domain_name: str, task_list: list[str]
    ) -> int:
        # process timeouts on all objects
        pass

    def _find_activity_task_from_token(self, task_token: str) -> ActivityTask:
        pass

    def respond_activity_task_completed(
        self, task_token: str, result: Any = None
    ) -> None:
        # process timeouts on all objects
        pass

    def respond_activity_task_failed(
        self, task_token: str, reason: Optional[str] = None, details: Any = None
    ) -> None:
        # process timeouts on all objects
        pass

    def terminate_workflow_execution(
        self,
        domain_name: str,
        workflow_id: str,
        child_policy: Any = None,
        details: Any = None,
        reason: Optional[str] = None,
        run_id: Optional[str] = None,
    ) -> None:
        # process timeouts on all objects
        pass

    def record_activity_task_heartbeat(
        self, task_token: str, details: Any = None
    ) -> None:
        # process timeouts on all objects
        pass

    def signal_workflow_execution(
        self,
        domain_name: str,
        signal_name: str,
        workflow_id: str,
        workflow_input: Any = None,
        run_id: Optional[str] = None,
    ) -> None:
        # process timeouts on all objects
        pass


swf_backends = BackendDict(SWFBackend, "swf")
