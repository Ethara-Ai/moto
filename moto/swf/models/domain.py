from collections import defaultdict
from typing import TYPE_CHECKING, Any, Optional

from moto.core.common_models import BaseModel
from moto.utilities.utils import get_partition

from ..exceptions import (
    SWFUnknownResourceFault,
    SWFWorkflowExecutionAlreadyStartedFault,
)

if TYPE_CHECKING:
    from .activity_task import ActivityTask
    from .decision_task import DecisionTask
    from .generic_type import GenericType, TGenericType
    from .workflow_execution import WorkflowExecution


class Domain(BaseModel):
    def __init__(
        self,
        name: str,
        retention: int,
        account_id: str,
        region_name: str,
        description: Optional[str] = None,
    ):
        self.name = name
        self.retention = retention
        self.account_id = account_id
        self.region_name = region_name
        self.description = description
        self.status = "REGISTERED"
        self.types: dict[str, dict[str, dict[str, GenericType]]] = {
            "activity": defaultdict(dict),
            "workflow": defaultdict(dict),
        }
        # Workflow executions have an id, which unicity is guaranteed
        # at domain level (not super clear in the docs, but I checked
        # that against SWF API) ; hence the storage method as a dict
        # of "workflow_id (client determined)" => WorkflowExecution()
        # here.
        self.workflow_executions: list[WorkflowExecution] = []
        self.activity_task_lists: dict[list[str], list[ActivityTask]] = {}
        self.decision_task_lists: dict[str, list[DecisionTask]] = {}

    def __repr__(self) -> str:
        return f"Domain(name: {self.name}, status: {self.status})"

    def to_short_dict(self) -> dict[str, str]:
        hsh = {"name": self.name, "status": self.status}
        if self.description:
            hsh["description"] = self.description
        hsh["arn"] = (
            f"arn:{get_partition(self.region_name)}:swf:{self.region_name}:{self.account_id}:/domain/{self.name}"
        )
        return hsh

    def to_full_dict(self) -> dict[str, Any]:
        pass

    def get_type(  # type: ignore
        self, kind: str, name: str, version: str, ignore_empty: bool = False
    ) -> "GenericType":
        try:
            return self.types[kind][name][version]
        except KeyError:
            if not ignore_empty:
                raise SWFUnknownResourceFault(
                    "type",
                    f"{kind.capitalize()}Type=[name={name}, version={version}]",
                )

    def add_type(self, _type: "TGenericType") -> None:
        pass

    def find_types(self, kind: str, status: str) -> list["GenericType"]:
        pass

    def add_workflow_execution(self, workflow_execution: "WorkflowExecution") -> None:
        pass

    def get_workflow_execution(
        self,
        workflow_id: str,
        run_id: Optional[str] = None,
        raise_if_none: bool = True,
        raise_if_closed: bool = False,
    ) -> Optional["WorkflowExecution"]:
        # query
        pass

    def add_to_activity_task_list(
        self, task_list: list[str], obj: "ActivityTask"
    ) -> None:
        pass

    @property
    def activity_tasks(self) -> list["ActivityTask"]:
        pass

    def add_to_decision_task_list(self, task_list: str, obj: "DecisionTask") -> None:
        if task_list not in self.decision_task_lists:
            self.decision_task_lists[task_list] = []
        self.decision_task_lists[task_list].append(obj)

    @property
    def decision_tasks(self) -> list["DecisionTask"]:
        pass
