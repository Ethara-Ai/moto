"""Handles incoming networkmanager requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import NetworkManagerBackend, networkmanager_backends


class NetworkManagerResponse(BaseResponse):
    """Handler for NetworkManager requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="networkmanager")

    @property
    def networkmanager_backend(self) -> NetworkManagerBackend:
        pass

    def create_global_network(self) -> str:
        pass

    def create_core_network(self) -> str:
        pass

    def delete_core_network(self) -> str:
        pass

    def tag_resource(self) -> TYPE_RESPONSE:
        params = json.loads(self.body)
        tags = params.get("Tags")
        resource_arn = unquote(self.path.split("/tags/")[-1])

        self.networkmanager_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return 200, {}, json.dumps({})

    def untag_resource(self) -> TYPE_RESPONSE:
        pass

    def list_core_networks(self) -> str:
        pass

    def get_core_network(self) -> str:
        pass

    def describe_global_networks(self) -> str:
        pass

    def create_site(self) -> str:
        pass

    def delete_site(self) -> str:
        pass

    def get_sites(self) -> str:
        pass

    def create_link(self) -> str:
        pass

    def get_links(self) -> str:
        pass

    def delete_link(self) -> str:
        pass

    def create_device(self) -> str:
        pass

    def get_devices(self) -> str:
        pass

    def delete_device(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.path.split("/tags/")[-1])
        tag_list = self.networkmanager_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"TagList": tag_list})
