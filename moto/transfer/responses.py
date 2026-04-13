"""Handles incoming transfer requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import TransferBackend, transfer_backends


class TransferResponse(BaseResponse):
    """Handler for Transfer requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="transfer")

    @property
    def transfer_backend(self) -> TransferBackend:
        pass

    def create_user(self) -> str:
        params = json.loads(self.body)
        server_id, user_name = self.transfer_backend.create_user(
            home_directory=params.get("HomeDirectory"),
            home_directory_type=params.get("HomeDirectoryType"),
            home_directory_mappings=params.get("HomeDirectoryMappings"),
            policy=params.get("Policy"),
            posix_profile=params.get("PosixProfile"),
            role=params.get("Role"),
            server_id=params.get("ServerId"),
            ssh_public_key_body=params.get("SshPublicKeyBody"),
            tags=params.get("Tags"),
            user_name=params.get("UserName"),
        )
        return json.dumps({"ServerId": server_id, "UserName": user_name})

    def describe_user(self) -> str:
        pass

    def delete_user(self) -> str:
        params = json.loads(self.body)
        self.transfer_backend.delete_user(
            server_id=params.get("ServerId"),
            user_name=params.get("UserName"),
        )
        return json.dumps({})

    def import_ssh_public_key(self) -> str:
        pass

    def delete_ssh_public_key(self) -> str:
        pass

    def create_server(self) -> str:
        pass

    def describe_server(self) -> str:
        pass

    def delete_server(self) -> str:
        pass

    # TODO: implement pagination
    def list_servers(self) -> str:
        pass

    # TODO: EgressConfig (VpcLattice) not implemented
    def create_connector(self) -> str:
        pass

    def describe_connector(self) -> str:
        pass

    # TODO: EgressConfig (VpcLattice) not implemented
    def update_connector(self) -> str:
        pass

    def delete_connector(self) -> str:
        pass

    # TODO: implement pagination
    def list_connectors(self) -> str:
        pass
