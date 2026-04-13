from collections import defaultdict
from collections.abc import Iterable
from copy import deepcopy
from datetime import datetime
from typing import Any

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import unix_time
from moto.utilities.utils import PARTITION_NAMES

from .exceptions import BudgetMissingLimit, DuplicateRecordException, NotFoundException


class Notification(BaseModel):
    def __init__(self, details: dict[str, Any], subscribers: dict[str, Any]):
        self.details = details
        self.subscribers = subscribers


class Budget(BaseModel):
    def __init__(self, budget: dict[str, Any], notifications: list[dict[str, Any]]):
        if "BudgetLimit" not in budget and "PlannedBudgetLimits" not in budget:
            raise BudgetMissingLimit()
        # Storing the budget as a Dict for now - if we need more control, we can always read/write it back
        self.budget = budget
        self.notifications = [
            Notification(details=x["Notification"], subscribers=x["Subscribers"])
            for x in notifications
        ]
        self.budget["LastUpdatedTime"] = unix_time()
        if "TimePeriod" not in self.budget:
            first_day_of_month = datetime.now().replace(
                day=1, hour=0, minute=0, second=0, microsecond=0
            )
            self.budget["TimePeriod"] = {
                "Start": unix_time(first_day_of_month),
                "End": 3706473600,  # "2087-06-15T00:00:00+00:00"
            }

    def to_dict(self) -> dict[str, Any]:
        cp = deepcopy(self.budget)
        if "CalculatedSpend" not in cp:
            cp["CalculatedSpend"] = {
                "ActualSpend": {"Amount": "0", "Unit": "USD"},
                "ForecastedSpend": {"Amount": "0", "Unit": "USD"},
            }
        if self.budget["BudgetType"] == "COST" and "CostTypes" not in cp:
            cp["CostTypes"] = {
                "IncludeCredit": True,
                "IncludeDiscount": True,
                "IncludeOtherSubscription": True,
                "IncludeRecurring": True,
                "IncludeRefund": True,
                "IncludeSubscription": True,
                "IncludeSupport": True,
                "IncludeTax": True,
                "IncludeUpfront": True,
                "UseAmortized": False,
                "UseBlended": False,
            }
        return cp

    def add_notification(
        self, details: dict[str, Any], subscribers: dict[str, Any]
    ) -> None:
        pass

    def delete_notification(self, details: dict[str, Any]) -> None:
        pass

    def get_notifications(self) -> Iterable[dict[str, Any]]:
        pass


class BudgetsBackend(BaseBackend):
    """Implementation of Budgets APIs."""

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.budgets: dict[str, dict[str, Budget]] = defaultdict(dict)

    def create_budget(
        self,
        account_id: str,
        budget: dict[str, Any],
        notifications: list[dict[str, Any]],
    ) -> None:
        pass

    def describe_budget(self, account_id: str, budget_name: str) -> dict[str, Any]:
        pass

    def describe_budgets(self, account_id: str) -> Iterable[dict[str, Any]]:
        """
        Pagination is not yet implemented
        """
        pass

    def delete_budget(self, account_id: str, budget_name: str) -> None:
        pass

    def create_notification(
        self,
        account_id: str,
        budget_name: str,
        notification: dict[str, Any],
        subscribers: dict[str, Any],
    ) -> None:
        pass

    def delete_notification(
        self, account_id: str, budget_name: str, notification: dict[str, Any]
    ) -> None:
        pass

    def describe_notifications_for_budget(
        self, account_id: str, budget_name: str
    ) -> Iterable[dict[str, Any]]:
        """
        Pagination has not yet been implemented
        """
        pass


budgets_backends = BackendDict(
    BudgetsBackend,
    "budgets",
    use_boto3_regions=False,
    additional_regions=PARTITION_NAMES,
)
