"""Handles incoming directconnect requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import LAG, Connection, DirectConnectBackend, directconnect_backends


class DirectConnectResponse(BaseResponse):
    """Handler for DirectConnect requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="directconnect")

    @property
    def directconnect_backend(self) -> DirectConnectBackend:
        pass

    def describe_connections(self) -> str:
        pass

    def create_connection(self) -> str:
        pass

    def delete_connection(self) -> str:
        pass

    def update_connection(self) -> str:
        pass

    def associate_mac_sec_key(self) -> str:
        pass

    def create_lag(self) -> str:
        pass

    def describe_lags(self) -> str:
        pass

    def disassociate_mac_sec_key(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("resourceArn")
        tags = params.get("tags")
        self.directconnect_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def describe_tags(self) -> str:
        params = json.loads(self.body)
        resource_arns = params.get("resourceArns")
        tags = self.directconnect_backend.list_tags_for_resources(
            resource_arns=resource_arns
        )
        return json.dumps(tags)
