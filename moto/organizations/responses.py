import json
from typing import Any

from moto.core.responses import BaseResponse

from .models import OrganizationsBackend, organizations_backends


class OrganizationsResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="organizations")

    @property
    def organizations_backend(self) -> OrganizationsBackend:
        pass

    @property
    def request_params(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def _get_param(self, param_name: str, if_none: Any = None) -> Any:
        return self.request_params.get(param_name, if_none)

    def create_organization(self) -> str:
        pass

    def describe_organization(self) -> str:
        pass

    def delete_organization(self) -> str:
        pass

    def list_roots(self) -> str:
        pass

    def create_organizational_unit(self) -> str:
        pass

    def delete_organizational_unit(self) -> str:
        pass

    def update_organizational_unit(self) -> str:
        pass

    def describe_organizational_unit(self) -> str:
        pass

    def list_organizational_units_for_parent(self) -> str:
        pass

    def list_parents(self) -> str:
        pass

    def create_account(self) -> str:
        pass

    def close_account(self) -> str:
        pass

    def describe_account(self) -> str:
        pass

    def describe_create_account_status(self) -> str:
        pass

    def list_create_account_status(self) -> str:
        pass

    def list_accounts(self) -> str:
        pass

    def list_accounts_for_parent(self) -> str:
        pass

    def move_account(self) -> str:
        pass

    def list_children(self) -> str:
        pass

    def create_policy(self) -> str:
        return json.dumps(
            self.organizations_backend.create_policy(**self.request_params)
        )

    def describe_policy(self) -> str:
        pass

    def update_policy(self) -> str:
        pass

    def attach_policy(self) -> str:
        pass

    def list_policies(self) -> str:
        pass

    def delete_policy(self) -> str:
        self.organizations_backend.delete_policy(**self.request_params)
        return json.dumps({})

    def list_policies_for_target(self) -> str:
        pass

    def list_targets_for_policy(self) -> str:
        return json.dumps(
            self.organizations_backend.list_targets_for_policy(**self.request_params)
        )

    def tag_resource(self) -> str:
        self.organizations_backend.tag_resource(**self.request_params)
        return "{}"

    def list_tags_for_resource(self) -> str:
        return json.dumps(
            self.organizations_backend.list_tags_for_resource(**self.request_params)
        )

    def untag_resource(self) -> str:
        pass

    def enable_aws_service_access(self) -> str:
        pass

    def list_aws_service_access_for_organization(self) -> str:
        pass

    def disable_aws_service_access(self) -> str:
        pass

    def register_delegated_administrator(self) -> str:
        pass

    def list_delegated_administrators(self) -> str:
        pass

    def list_delegated_services_for_account(self) -> str:
        pass

    def deregister_delegated_administrator(self) -> str:
        pass

    def enable_policy_type(self) -> str:
        pass

    def disable_policy_type(self) -> str:
        pass

    def detach_policy(self) -> str:
        pass

    def remove_account_from_organization(self) -> str:
        pass
