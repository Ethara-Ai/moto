import json

from moto.core.responses import BaseResponse

from .models import BudgetsBackend, budgets_backends


class BudgetsResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="budgets")

    @property
    def backend(self) -> BudgetsBackend:
        return budgets_backends[self.current_account][self.partition]

    def create_budget(self) -> str:
        pass

    def describe_budget(self) -> str:
        pass

    def describe_budgets(self) -> str:
        pass

    def delete_budget(self) -> str:
        pass

    def create_notification(self) -> str:
        pass

    def delete_notification(self) -> str:
        pass

    def describe_notifications_for_budget(self) -> str:
        pass
