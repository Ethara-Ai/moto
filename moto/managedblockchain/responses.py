import json

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import ManagedBlockchainBackend, managedblockchain_backends
from .utils import (
    invitationid_from_managedblockchain_url,
    memberid_from_managedblockchain_request,
    networkid_from_managedblockchain_url,
    nodeid_from_managedblockchain_url,
    proposalid_from_managedblockchain_url,
)


class ManagedBlockchainResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="managedblockchain")

    @property
    def backend(self) -> ManagedBlockchainBackend:
        return managedblockchain_backends[self.current_account][self.region]

    def list_networks(self) -> ActionResult:
        pass

    def create_network(self) -> str:
        pass

    def get_network(self) -> ActionResult:
        pass

    def list_proposals(self) -> ActionResult:
        pass

    def create_proposal(self) -> str:
        pass

    def get_proposal(self) -> ActionResult:
        pass

    def list_proposal_votes(self) -> str:
        pass

    def vote_on_proposal(self) -> ActionResult:
        pass

    def list_invitations(self) -> ActionResult:
        pass

    def reject_invitation(self) -> str:
        pass

    def list_members(self) -> ActionResult:
        pass

    def create_member(self) -> str:
        pass

    def get_member(self) -> ActionResult:
        pass

    def update_member(self) -> str:
        pass

    def delete_member(self) -> str:
        network_id = networkid_from_managedblockchain_url(self.path)
        member_id = memberid_from_managedblockchain_request(self.uri, self.body)
        self.backend.delete_member(network_id, member_id)
        return ""

    def list_nodes(self) -> ActionResult:
        pass

    def create_node(self) -> str:
        pass

    def get_node(self) -> ActionResult:
        pass

    def update_node(self) -> str:
        pass

    def delete_node(self) -> str:
        pass
