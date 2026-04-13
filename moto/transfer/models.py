"""TransferBackend class with methods for supported APIs."""

from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.utils import camelcase_to_underscores, unix_time
from moto.transfer.exceptions import (
    ConnectorNotFound,
    PublicKeyNotFound,
    ServerNotFound,
    UserNotFound,
)

from .types import (
    Connector,
    Server,
    ServerDomain,
    ServerEndpointType,
    ServerIdentityProviderType,
    ServerProtocols,
    User,
    UserHomeDirectoryType,
)


class TransferBackend(BaseBackend):
    """Implementation of Transfer APIs."""

    def __init__(self, region_name: str, account_id: str) -> None:
        super().__init__(region_name, account_id)
        self.servers: dict[str, Server] = {}
        self.connectors: dict[str, Connector] = {}

    def create_server(
        self,
        certificate: Optional[str],
        domain: Optional[ServerDomain],
        endpoint_details: Optional[dict[str, Any]],
        endpoint_type: Optional[ServerEndpointType],
        host_key: str,
        identity_provider_details: Optional[dict[str, Any]],
        identity_provider_type: Optional[ServerIdentityProviderType],
        logging_role: Optional[str],
        post_authentication_login_banner: Optional[str],
        pre_authentication_login_banner: Optional[str],
        protocols: Optional[list[ServerProtocols]],
        protocol_details: Optional[dict[str, Any]],
        security_policy_name: Optional[str],
        tags: Optional[list[dict[str, str]]],
        workflow_details: Optional[dict[str, Any]],
        structured_log_destinations: Optional[list[str]],
        s3_storage_options: Optional[dict[str, Optional[str]]],
    ) -> str:
        pass

    def describe_server(self, server_id: str) -> Server:
        pass

    def delete_server(self, server_id: str) -> None:
        pass

    def create_user(
        self,
        home_directory: Optional[str],
        home_directory_type: Optional[UserHomeDirectoryType],
        home_directory_mappings: Optional[list[dict[str, Optional[str]]]],
        policy: Optional[str],
        posix_profile: Optional[dict[str, Any]],
        role: str,
        server_id: str,
        ssh_public_key_body: Optional[str],
        tags: Optional[list[dict[str, str]]],
        user_name: str,
    ) -> tuple[str, str]:
        if server_id not in self.servers:
            ServerNotFound(server_id=server_id)
        user = User(
            region_name=self.region_name,
            account_id=self.account_id,
            server_id=server_id,
            home_directory=home_directory,
            home_directory_type=home_directory_type,
            policy=policy,
            role=role,
            tags=(tags or []),
            user_name=user_name,
        )
        if home_directory_mappings:
            for mapping in home_directory_mappings:
                user.home_directory_mappings.append(
                    {
                        "entry": mapping.get("Entry"),
                        "target": mapping.get("Target"),
                        "type": mapping.get("Type"),
                    }
                )
        if posix_profile is not None:
            posix_profile = {
                "gid": posix_profile.get("Gid"),
                "uid": posix_profile.get("Uid"),
                "secondary_gids": posix_profile.get("SecondaryGids"),
            }
            user.posix_profile = posix_profile
        if ssh_public_key_body is not None:
            now = unix_time()
            ssh_public_keys = [
                {
                    "date_imported": str(now),
                    "ssh_public_key_body": ssh_public_key_body,
                    "ssh_public_key_id": "mock_ssh_public_key_id_{ssh_public_key_body}_{now}",
                }
            ]
            user.ssh_public_keys = ssh_public_keys
        self.servers[server_id]._users.append(user)
        self.servers[server_id].user_count += 1
        return server_id, user_name

    def describe_user(self, server_id: str, user_name: str) -> tuple[str, User]:
        pass

    def delete_user(self, server_id: str, user_name: str) -> None:
        if server_id not in self.servers:
            raise ServerNotFound(server_id=server_id)
        for i, user in enumerate(self.servers[server_id]._users):
            if user.user_name == user_name:
                del self.servers[server_id]._users[i]
                self.servers[server_id].user_count -= 1
                return
        raise UserNotFound(server_id=server_id, user_name=user_name)

    def import_ssh_public_key(
        self, server_id: str, ssh_public_key_body: str, user_name: str
    ) -> tuple[str, str, str]:
        pass

    def delete_ssh_public_key(
        self, server_id: str, ssh_public_key_id: str, user_name: str
    ) -> None:
        pass

    # TODO: implement pagination
    def list_servers(self) -> list[Server]:
        pass

    # TODO: EgressConfig (VpcLattice) not implemented
    def create_connector(
        self,
        url: str,
        access_role: str,
        logging_role: Optional[str],
        tags: Optional[list[dict[str, str]]],
        as2_config: Optional[dict[str, Any]],
        sftp_config: Optional[dict[str, Any]],
        security_policy_name: Optional[str],
    ) -> str:
        pass

    def describe_connector(self, connector_id: str) -> Connector:
        pass

    # TODO: EgressConfig (VpcLattice) not implemented
    def update_connector(
        self,
        connector_id: str,
        url: Optional[str],
        access_role: Optional[str],
        logging_role: Optional[str],
        as2_config: Optional[dict[str, Any]],
        sftp_config: Optional[dict[str, Any]],
        security_policy_name: Optional[str],
    ) -> str:
        pass

    def delete_connector(self, connector_id: str) -> None:
        pass

    # TODO: implement pagination
    def list_connectors(self) -> list[Connector]:
        pass


transfer_backends = BackendDict(TransferBackend, "transfer")
