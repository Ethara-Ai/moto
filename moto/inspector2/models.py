import json
from collections.abc import Iterable
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import unix_time
from moto.moto_api._internal import mock_random
from moto.utilities.tagging_service import TaggingService
from moto.utilities.utils import get_partition


class FilterResource(BaseModel):
    def __init__(
        self,
        region: str,
        account_id: str,
        name: str,
        reason: Optional[str],
        action: str,
        description: Optional[str],
        filter_criteria: dict[str, Any],
        backend: "Inspector2Backend",
    ):
        filter_id = mock_random.get_random_hex(10)
        self.owner_id = account_id
        self.arn = f"arn:{get_partition(region)}:inspector2:{region}:{account_id}:owner/{self.owner_id}/filter/{filter_id}"
        self.name = name
        self.reason = reason
        self.action = action
        self.description = description
        self.filter_criteria = filter_criteria
        self.created_at = unix_time()
        self.backend = backend

    def to_json(self) -> dict[str, Any]:
        return {
            "action": self.action,
            "arn": self.arn,
            "createdAt": self.created_at,
            "criteria": self.filter_criteria,
            "description": self.description,
            "name": self.name,
            "ownerId": self.owner_id,
            "reason": self.reason,
            "tags": self.backend.list_tags_for_resource(self.arn),
        }


class AccountStatus(BaseModel):
    def __init__(self, account_id: str):
        self.account_id = account_id
        self.ec2 = "DISABLED"
        self.ecr = "DISABLED"
        self._lambda = "DISABLED"
        self.lambda_code = "DISABLED"

    def toggle(self, resource_types: list[str], enable: bool) -> None:
        pass

    def to_json(self) -> dict[str, Any]:
        return {
            "accountId": self.account_id,
            "resourceStatus": {
                "ec2": self.ec2,
                "ecr": self.ecr,
                "lambda": self._lambda,
                "lambdaCode": self.lambda_code,
            },
            "status": self._status(),
        }

    def _status(self) -> str:
        return (
            "ENABLED"
            if "ENABLED" in [self.ec2, self.ecr, self._lambda, self.lambda_code]
            else "DISABLED"
        )

    def to_batch_json(self) -> dict[str, Any]:
        pass


class Member(BaseModel):
    def __init__(self, account_id: str, admin_account_id: str):
        self.account_id = account_id
        self.admin_account_id = admin_account_id
        self.status = "ENABLED"
        self.updated_at = unix_time()

    def to_json(self) -> dict[str, Any]:
        return {
            "accountId": self.account_id,
            "delegatedAdminAccountId": self.admin_account_id,
            "relationshipStatus": self.status,
            "updatedAt": self.updated_at,
        }


class Inspector2Backend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.filters: dict[str, FilterResource] = {}
        self.admin_accounts: dict[str, str] = {}
        self.account_status: dict[str, AccountStatus] = {}
        self.members: dict[str, Member] = {}
        self.org_config = {
            "ec2": False,
            "ecr": False,
            "lambda": False,
            "lambdaCode": False,
        }
        self.tagger = TaggingService()
        self.findings_queue: list[Any] = []
        self.findings: dict[str, Any] = {}

    def create_filter(
        self,
        action: str,
        description: str,
        filter_criteria: dict[str, Any],
        name: str,
        reason: str,
        tags: dict[str, str],
    ) -> str:
        pass

    def delete_filter(self, arn: str) -> None:
        pass

    def list_filters(self, action: str, arns: list[str]) -> Iterable[FilterResource]:
        """
        Pagination is not yet implemented
        """
        pass

    def list_findings(
        self,
        filter_criteria: list[dict[str, Any]],
        max_results: str,
        next_token: str,
        sort_criteria: str,
    ) -> list[dict[str, Any]]:
        """
        This call will always return 0 findings by default.

        You can use a dedicated API to override this, by configuring a queue of expected results.

        A request to `list_findings` will take the first result from that queue, and assign it to the provided arguments. Subsequent calls using the same arguments will return the same result. Other requests using a different SQL-query will take the next result from the queue, or return an empty result if the queue is empty.

        Configure this queue by making an HTTP request to `/moto-api/static/inspector2/findings-results`. An example invocation looks like this:

        .. sourcecode:: python

            findings = {
                "results": [
                    [{
                        "awsAccountId": "111122223333",
                        "codeVulnerabilityDetails": {"cwes": ["a"], "detectorId": ".."},
                    }],
                    # .. other findings as required
                ],
                "account_id": "123456789012",  # This is the default - can be omitted
                "region": "us-east-1",  # This is the default - can be omitted
            }
            resp = requests.post(
                "http://motoapi.amazonaws.com/moto-api/static/inspector2/findings-results",
                json=findings,
            )

            inspector2 = boto3.client("inspector2", region_name="us-east-1")
            findings = inspector2.list_findings()["findings"]

        """
        pass

    def list_delegated_admin_accounts(self) -> dict[str, str]:
        pass

    def enable_delegated_admin_account(self, account_id: str) -> None:
        pass

    def disable_delegated_admin_account(self, account_id: str) -> None:
        pass

    def describe_organization_configuration(self) -> dict[str, Any]:
        pass

    def update_organization_configuration(
        self, auto_enable: dict[str, bool]
    ) -> dict[str, Any]:
        pass

    def disable(
        self, account_ids: list[str], resource_types: list[str]
    ) -> list[dict[str, Any]]:
        pass

    def enable(
        self, account_ids: list[str], resource_types: list[str]
    ) -> list[dict[str, Any]]:
        pass

    def batch_get_account_status(self, account_ids: list[str]) -> list[dict[str, Any]]:
        pass

    def list_members(self) -> Iterable[Member]:
        pass

    def associate_member(self, account_id: str) -> None:
        pass

    def disassociate_member(self, account_id: str) -> None:
        pass

    def get_member(self, account_id: str) -> Member:
        pass

    def tag_resource(self, resource_arn: str, tags: dict[str, str]) -> None:
        self.tagger.tag_resource(
            resource_arn, TaggingService.convert_dict_to_tags_input(tags)
        )

    def list_tags_for_resource(self, resource_arn: str) -> dict[str, str]:
        return self.tagger.get_tag_dict_for_resource(resource_arn)

    def untag_resource(self, arn: str, tag_keys: list[str]) -> None:
        pass


inspector2_backends = BackendDict(Inspector2Backend, "inspector2")
