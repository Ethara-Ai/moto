import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import Inspector2Backend, inspector2_backends


class Inspector2Response(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="inspector2")

    @property
    def inspector2_backend(self) -> Inspector2Backend:
        pass

    def create_filter(self) -> str:
        pass

    def delete_filter(self) -> str:
        pass

    def list_filters(self) -> str:
        pass

    def list_findings(self) -> str:
        pass

    def list_delegated_admin_accounts(self) -> str:
        pass

    def enable_delegated_admin_account(self) -> str:
        pass

    def disable_delegated_admin_account(self) -> str:
        pass

    def describe_organization_configuration(self) -> str:
        pass

    def update_organization_configuration(self) -> str:
        pass

    def enable(self) -> str:
        pass

    def disable(self) -> str:
        pass

    def batch_get_account_status(self) -> str:
        pass

    def list_members(self) -> str:
        pass

    def associate_member(self) -> str:
        pass

    def disassociate_member(self) -> str:
        pass

    def get_member(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        arn = unquote(self.path.split("/tags/")[-1])
        tags = self.inspector2_backend.list_tags_for_resource(arn)
        return json.dumps({"tags": tags})

    def tag_resource(self) -> str:
        resource_arn = unquote(self.path.split("/tags/")[-1])
        tags = self._get_param("tags")
        self.inspector2_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return "{}"

    def untag_resource(self) -> str:
        pass
