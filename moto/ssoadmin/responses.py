import json
from uuid import uuid4

from moto.core.responses import BaseResponse
from moto.core.utils import unix_time

from .models import SSOAdminBackend, ssoadmin_backends


class SSOAdminResponse(BaseResponse):
    """Handler for SSOAdmin requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="sso-admin")

    @property
    def ssoadmin_backend(self) -> SSOAdminBackend:
        """Return backend instance specific for this region."""
        pass

    def create_account_assignment(self) -> str:
        pass

    def delete_account_assignment(self) -> str:
        pass

    def list_account_assignments(self) -> str:
        pass

    def list_account_assignments_for_principal(self) -> str:
        pass

    def create_permission_set(self) -> str:
        pass

    def delete_permission_set(self) -> str:
        pass

    def update_permission_set(self) -> str:
        pass

    def describe_permission_set(self) -> str:
        pass

    def list_permission_sets(self) -> str:
        pass

    def put_inline_policy_to_permission_set(self) -> str:
        pass

    def get_inline_policy_for_permission_set(self) -> str:
        pass

    def delete_inline_policy_from_permission_set(self) -> str:
        pass

    def attach_managed_policy_to_permission_set(self) -> str:
        pass

    def list_managed_policies_in_permission_set(self) -> str:
        pass

    def detach_managed_policy_from_permission_set(self) -> str:
        pass

    def attach_customer_managed_policy_reference_to_permission_set(self) -> str:
        pass

    def list_customer_managed_policy_references_in_permission_set(self) -> str:
        pass

    def detach_customer_managed_policy_reference_from_permission_set(self) -> str:
        pass

    def describe_account_assignment_creation_status(self) -> str:
        pass

    def describe_account_assignment_deletion_status(self) -> str:
        pass

    def list_instances(self) -> str:
        instances = self.ssoadmin_backend.list_instances()

        return json.dumps({"Instances": [i.to_json() for i in instances]})

    def update_instance(self) -> str:
        pass

    def provision_permission_set(self) -> str:
        pass

    def list_permission_sets_provisioned_to_account(self) -> str:
        pass

    def list_accounts_for_provisioned_permission_set(self) -> str:
        pass
