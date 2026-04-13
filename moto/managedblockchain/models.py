import datetime
import re
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import utcnow

from .exceptions import (
    BadRequestException,
    InvalidRequestException,
    ResourceAlreadyExistsException,
    ResourceLimitExceededException,
    ResourceNotFoundException,
)
from .utils import (
    admin_password_ok,
    get_invitation_id,
    get_member_id,
    get_network_id,
    get_node_id,
    get_proposal_id,
    member_name_exist_in_network,
    nodes_in_member,
    number_of_members_in_network,
    number_of_nodes_in_member,
)

FRAMEWORKS = [
    "HYPERLEDGER_FABRIC",
]

FRAMEWORKVERSIONS = [
    "1.2",
]

EDITIONS: dict[str, Any] = {
    "STARTER": {
        "MaxMembers": 5,
        "MaxNodesPerMember": 2,
        "AllowedNodeInstanceTypes": ["bc.t3.small", "bc.t3.medium"],
    },
    "STANDARD": {
        "MaxMembers": 14,
        "MaxNodesPerMember": 3,
        "AllowedNodeInstanceTypes": ["bc.t3", "bc.m5", "bc.c5"],
    },
}

VOTEVALUES = ["YES", "NO"]


class ManagedBlockchainNetwork(BaseModel):
    def __init__(
        self,
        network_id: str,
        name: str,
        framework: str,
        frameworkversion: str,
        frameworkconfiguration: dict[str, Any],
        voting_policy: dict[str, Any],
        member_configuration: dict[str, Any],
        region: str,
        description: Optional[str] = None,
    ):
        self.creationdate = utcnow()
        self.id = network_id
        self.name = name
        self.description = description
        self.framework = framework
        self.framework_version = frameworkversion
        self.framework_configuration = frameworkconfiguration
        self.voting_policy = voting_policy
        self.member_configuration = member_configuration
        self.region = region

        self.framework_attributes = {
            "Fabric": {
                "OrderingServiceEndpoint": f"orderer.{self.id.lower()}.managedblockchain.{self.region}.amazonaws.com:30001",
                "Edition": self.framework_configuration["Fabric"]["Edition"],
            }
        }

    @property
    def network_name(self) -> str:
        pass

    @property
    def network_framework(self) -> str:
        pass

    @property
    def network_creationdate(self) -> str:
        pass

    @property
    def network_description(self) -> Optional[str]:
        pass

    @property
    def network_edition(self) -> str:
        pass

    @property
    def vote_pol_proposal_duration(self) -> float:
        pass

    @property
    def vote_pol_threshold_percentage(self) -> float:
        pass

    @property
    def vote_pol_threshold_comparator(self) -> str:
        pass


class ManagedBlockchainProposal(BaseModel):
    def __init__(
        self,
        proposal_id: str,
        networkid: str,
        memberid: str,
        membername: str,
        numofmembers: int,
        actions: dict[str, Any],
        network_expiration: float,
        network_threshold: float,
        network_threshold_comp: str,
        description: Optional[str] = None,
    ):
        # In general, passing all values instead of creating
        # an apparatus to look them up
        self.proposal_id = proposal_id
        self.networkid = networkid
        self.memberid = memberid
        self.membername = membername
        self.numofmembers = numofmembers
        self.actions = actions
        self.network_expiration = network_expiration
        self.network_threshold = network_threshold
        self.network_threshold_comp = network_threshold_comp
        self.description = description

        self.creationdate = utcnow()
        self.expirationdate = self.creationdate + datetime.timedelta(
            hours=network_expiration
        )
        self.yes_vote_count = 0
        self.no_vote_count = 0
        self.outstanding_vote_count = self.numofmembers
        self.status = "IN_PROGRESS"
        self.votes: dict[str, dict[str, str]] = {}

    @property
    def network_id(self) -> str:
        pass

    @property
    def proposal_status(self) -> str:
        pass

    @property
    def proposal_votes(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def proposal_actions(self, action_type: str) -> list[dict[str, Any]]:
        pass

    def check_to_expire_proposal(self) -> None:
        pass

    def set_vote(self, votermemberid: str, votermembername: str, vote: str) -> None:
        pass


class ManagedBlockchainNetworkSummary(BaseModel):
    def __init__(
        self,
        networkid: str,
        networkname: str,
        networkdescription: Optional[str],
        networkframework: str,
        networkframeworkversion: str,
        networkcreationdate: str,
    ):
        self.id = networkid
        self.name = networkname
        self.networkdescription = networkdescription
        self.framework = networkframework
        self.framework_workversion = networkframeworkversion
        self.status = "AVAILABLE"
        self.creation_date = networkcreationdate


class ManagedBlockchainInvitation(BaseModel):
    def __init__(
        self,
        invitation_id: str,
        networkid: str,
        networkname: str,
        networkframework: str,
        networkframeworkversion: str,
        networkcreationdate: str,
        region: str,
        networkdescription: Optional[str] = None,
    ):
        self.id = invitation_id
        self.network_summary = ManagedBlockchainNetworkSummary(
            networkid=networkid,
            networkname=networkname,
            networkdescription=networkdescription,
            networkframework=networkframework,
            networkframeworkversion=networkframeworkversion,
            networkcreationdate=networkcreationdate,
        )

        self.status = "PENDING"
        self.region = region

        self.creationdate = utcnow()
        self.expirationdate = self.creationdate + datetime.timedelta(days=7)

    @property
    def invitation_status(self) -> str:
        pass

    @property
    def invitation_networkid(self) -> str:
        pass

    def accept_invitation(self) -> None:
        pass

    def reject_invitation(self) -> None:
        pass

    def set_network_status(self, network_status: str) -> None:
        self.network_summary.status = network_status


class ManagedBlockchainMember(BaseModel):
    def __init__(
        self,
        member_id: str,
        networkid: str,
        member_configuration: dict[str, Any],
        region: str,
    ):
        self.creationdate = utcnow()
        self.id = member_id
        self.network_id = networkid
        self.member_configuration = member_configuration
        self.log_publishing_configuration = member_configuration[
            "LogPublishingConfiguration"
        ]
        self.description = member_configuration.get("Description")
        self.status = "AVAILABLE"
        self.region = region

        self.framework_attributes = {
            "Fabric": {
                "AdminUsername": self.member_configuration["FrameworkConfiguration"][
                    "Fabric"
                ]["AdminUsername"],
                "CaEndpoint": f"ca.{self.id.lower()}.{self.network_id.lower()}.managedblockchain.{self.region}.amazonaws.com:30002",
            }
        }

    @property
    def name(self) -> str:
        return self.member_configuration["Name"]

    @property
    def member_status(self) -> str:
        pass

    def delete(self) -> None:
        self.status = "DELETED"

    def update(self, logpublishingconfiguration: dict[str, Any]) -> None:
        self.log_publishing_configuration = logpublishingconfiguration


class ManagedBlockchainNode(BaseModel):
    def __init__(
        self,
        node_id: str,
        networkid: str,
        memberid: str,
        availabilityzone: str,
        instancetype: str,
        logpublishingconfiguration: dict[str, Any],
        region: str,
    ):
        self.creation_date = utcnow()
        self.id = node_id
        self.instance_type = instancetype
        self.network_id = networkid
        self.member_id = memberid
        self.log_publishing_configuration = logpublishingconfiguration
        self.region = region
        self.status = "AVAILABLE"
        self.availability_zone = availabilityzone
        self.framework_attributes = {
            "Fabric": {
                "PeerEndpoint": f"{self.id.lower()}.{self.network_id.lower()}.{self.member_id.lower()}.managedblockchain.{self.region}.amazonaws.com:30003",
                "PeerEventEndpoint": f"{self.id.lower()}.{self.network_id.lower()}.{self.member_id.lower()}.managedblockchain.{self.region}.amazonaws.com:30004",
            }
        }

    @property
    def node_status(self) -> str:
        pass

    def delete(self) -> None:
        self.status = "DELETED"

    def update(self, logpublishingconfiguration: dict[str, Any]) -> None:
        self.logpublishingconfiguration = logpublishingconfiguration


class ManagedBlockchainBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.networks: dict[str, ManagedBlockchainNetwork] = {}
        self.members: dict[str, ManagedBlockchainMember] = {}
        self.proposals: dict[str, ManagedBlockchainProposal] = {}
        self.invitations: dict[str, ManagedBlockchainInvitation] = {}
        self.nodes: dict[str, ManagedBlockchainNode] = {}

    def create_network(
        self,
        name: str,
        framework: str,
        frameworkversion: str,
        frameworkconfiguration: dict[str, Any],
        voting_policy: dict[str, Any],
        member_configuration: dict[str, Any],
        description: Optional[str] = None,
    ) -> dict[str, str]:
        # Check framework
        pass

    def list_networks(self) -> list[ManagedBlockchainNetwork]:
        pass

    def get_network(self, network_id: str) -> ManagedBlockchainNetwork:
        pass

    def create_proposal(
        self,
        networkid: str,
        memberid: str,
        actions: dict[str, Any],
        description: Optional[str] = None,
    ) -> dict[str, str]:
        # Check if network exists
        pass

    def list_proposals(self, networkid: str) -> list[ManagedBlockchainProposal]:
        # Check if network exists
        pass

    def get_proposal(
        self, networkid: str, proposalid: str
    ) -> ManagedBlockchainProposal:
        # Check if network exists
        pass

    def vote_on_proposal(
        self, networkid: str, proposalid: str, votermemberid: str, vote: str
    ) -> None:
        # Check if network exists
        pass

    def list_proposal_votes(self, networkid: str, proposalid: str) -> list[str]:
        # Check if network exists
        pass

    def list_invitations(self) -> list[ManagedBlockchainInvitation]:
        pass

    def reject_invitation(self, invitationid: str) -> None:
        pass

    def create_member(
        self, invitationid: str, networkid: str, member_configuration: dict[str, Any]
    ) -> dict[str, str]:
        # Check if network exists
        pass

    def list_members(self, networkid: str) -> list[ManagedBlockchainMember]:
        # Check if network exists
        pass

    def get_member(self, networkid: str, memberid: str) -> ManagedBlockchainMember:
        # Check if network exists
        pass

    def delete_member(self, networkid: str, memberid: str) -> None:
        # Check if network exists
        if networkid not in self.networks:
            raise ResourceNotFoundException(
                "DeleteMember", f"Network {networkid} not found."
            )

        if memberid not in self.members:
            raise ResourceNotFoundException(
                "DeleteMember", f"Member {memberid} not found."
            )

        self.members[memberid].delete()

        # Is this the last member in the network? (all set to DELETED)
        if number_of_members_in_network(
            self.members, networkid, member_status="DELETED"
        ) == len(self.members):
            # Set network status to DELETED for all invitations
            for invitation in self.invitations.values():
                if invitation.invitation_networkid == networkid:
                    invitation.set_network_status("DELETED")

            # Remove network
            del self.networks[networkid]

        # Remove any nodes associated
        for nodeid in nodes_in_member(self.nodes, memberid):
            del self.nodes[nodeid]

    def update_member(
        self, networkid: str, memberid: str, logpublishingconfiguration: dict[str, Any]
    ) -> None:
        # Check if network exists
        pass

    def create_node(
        self,
        networkid: str,
        memberid: str,
        availabilityzone: str,
        instancetype: str,
        logpublishingconfiguration: dict[str, Any],
    ) -> dict[str, str]:
        # Check if network exists
        pass

    def list_nodes(
        self, networkid: str, memberid: str, status: Optional[str] = None
    ) -> list[ManagedBlockchainNode]:
        pass

    def get_node(
        self, networkid: str, memberid: str, nodeid: str
    ) -> ManagedBlockchainNode:
        # Check if network exists
        pass

    def delete_node(self, networkid: str, memberid: str, nodeid: str) -> None:
        # Check if network exists
        pass

    def update_node(
        self,
        networkid: str,
        memberid: str,
        nodeid: str,
        logpublishingconfiguration: dict[str, Any],
    ) -> None:
        # Check if network exists
        pass


managedblockchain_backends = BackendDict(ManagedBlockchainBackend, "managedblockchain")
