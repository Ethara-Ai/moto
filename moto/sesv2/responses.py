"""Handles incoming sesv2 requests, invokes methods, returns responses."""

import base64
import json

from moto.core.responses import BaseResponse

from .models import SESV2Backend, sesv2_backends


class SESV2Response(BaseResponse):
    """Handler for SESV2 requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="sesv2")

    @property
    def sesv2_backend(self) -> SESV2Backend:
        """Return backend instance specific for this region."""
        pass

    def send_email(self) -> str:
        """Piggy back on functionality from v1 mostly"""
        pass

    def create_contact_list(self) -> str:
        pass

    def get_contact_list(self) -> str:
        pass

    def list_contact_lists(self) -> str:
        pass

    def delete_contact_list(self) -> str:
        pass

    def create_contact(self) -> str:
        pass

    def get_contact(self) -> str:
        pass

    def list_contacts(self) -> str:
        pass

    def delete_contact(self) -> str:
        pass

    def create_email_identity(self) -> str:
        pass

    def delete_email_identity(self) -> str:
        pass

    def get_email_identity(self) -> str:
        pass

    def list_email_identities(self) -> str:
        pass

    def create_configuration_set(self) -> str:
        pass

    def delete_configuration_set(self) -> str:
        pass

    def get_configuration_set(self) -> str:
        pass

    def list_configuration_sets(self) -> str:
        pass

    def create_dedicated_ip_pool(self) -> str:
        pass

    def delete_dedicated_ip_pool(self) -> str:
        pass

    def list_dedicated_ip_pools(self) -> str:
        pass

    def get_dedicated_ip_pool(self) -> str:
        pass

    def create_email_identity_policy(self) -> str:
        pass

    def delete_email_identity_policy(self) -> str:
        pass

    def update_email_identity_policy(self) -> str:
        pass

    def get_email_identity_policies(self) -> str:
        pass

    def tag_resource(self) -> str:
        resource_arn = self._get_param("ResourceArn")
        tags = self._get_param("Tags")
        self.sesv2_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = self._get_param("ResourceArn")
        tags = self.sesv2_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"Tags": tags})
