from collections import OrderedDict
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.mediaconnect.exceptions import NotFoundException
from moto.moto_api._internal import mock_random as random
from moto.utilities.tagging_service import TaggingService
from moto.utilities.utils import get_partition


class Flow(BaseModel):
    def __init__(self, account_id: str, region_name: str, **kwargs: Any):
        self.id = random.uuid4().hex
        self.availability_zone = kwargs.get("availability_zone")
        self.entitlements = kwargs.get("entitlements", [])
        self.name = kwargs.get("name")
        self.outputs = kwargs.get("outputs", [])
        self.source = kwargs.get("source", {})
        self.source_failover_config = kwargs.get("source_failover_config", {})
        self.sources = kwargs.get("sources", [])
        self.vpc_interfaces = kwargs.get("vpc_interfaces", [])
        self.status: Optional[str] = (
            "STANDBY"  # one of 'STANDBY'|'ACTIVE'|'UPDATING'|'DELETING'|'STARTING'|'STOPPING'|'ERROR'
        )
        self._previous_status: Optional[str] = None
        self.description = "A Moto test flow"
        self.flow_arn = f"arn:{get_partition(region_name)}:mediaconnect:{region_name}:{account_id}:flow:{self.id}:{self.name}"
        self.egress_ip = "127.0.0.1"
        self.maintenance = kwargs.get("maintenance", {})
        if self.source and not self.sources:
            self.sources = [
                self.source,
            ]

    def to_dict(self, include: Optional[list[str]] = None) -> dict[str, Any]:
        data = {
            "availabilityZone": self.availability_zone,
            "description": self.description,
            "egressIp": self.egress_ip,
            "entitlements": self.entitlements,
            "flowArn": self.flow_arn,
            "name": self.name,
            "outputs": self.outputs,
            "source": self.source,
            "sourceFailoverConfig": self.source_failover_config,
            "sources": self.sources,
            "status": self.status,
            "vpcInterfaces": self.vpc_interfaces,
        }

        if self.maintenance:
            data["maintenance"] = self.maintenance

        if include:
            new_data = {k: v for k, v in data.items() if k in include}
            if "sourceType" in include:
                new_data["sourceType"] = "OWNED"
            return new_data
        return data

    def resolve_transient_states(self) -> None:
        pass


class MediaConnectBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self._flows: dict[str, Flow] = OrderedDict()
        self.tagger = TaggingService()

    def _add_source_details(
        self,
        source: Optional[dict[str, Any]],
        flow_id: str,
        ingest_ip: str = "127.0.0.1",
    ) -> None:
        pass

    def _add_entitlement_details(
        self, entitlement: Optional[dict[str, Any]], entitlement_id: str
    ) -> None:
        pass

    def _create_flow_add_details(self, flow: Flow) -> None:
        pass

    def create_flow(
        self,
        availability_zone: str,
        entitlements: list[dict[str, Any]],
        name: str,
        outputs: list[dict[str, Any]],
        source: dict[str, Any],
        source_failover_config: dict[str, Any],
        sources: list[dict[str, Any]],
        vpc_interfaces: list[dict[str, Any]],
        maintenance: Optional[list[dict[str, Any]]] = None,
    ) -> Flow:
        pass

    def list_flows(self, max_results: Optional[int]) -> list[dict[str, Any]]:
        """
        Pagination is not yet implemented
        """
        pass

    def describe_flow(self, flow_arn: str) -> Flow:
        pass

    def delete_flow(self, flow_arn: str) -> Flow:
        pass

    def start_flow(self, flow_arn: str) -> Flow:
        pass

    def stop_flow(self, flow_arn: str) -> Flow:
        pass

    def tag_resource(self, resource_arn: str, tags: dict[str, Any]) -> None:
        tag_list = TaggingService.convert_dict_to_tags_input(tags)
        self.tagger.tag_resource(resource_arn, tag_list)

    def list_tags_for_resource(self, resource_arn: str) -> dict[str, str]:
        if self.tagger.has_tags(resource_arn):
            return self.tagger.get_tag_dict_for_resource(resource_arn)
        raise NotFoundException(message="Resource not found.")

    def add_flow_vpc_interfaces(
        self, flow_arn: str, vpc_interfaces: list[dict[str, Any]]
    ) -> Flow:
        pass

    def add_flow_outputs(self, flow_arn: str, outputs: list[dict[str, Any]]) -> Flow:
        pass

    def remove_flow_vpc_interface(self, flow_arn: str, vpc_interface_name: str) -> None:
        pass

    def remove_flow_output(self, flow_arn: str, output_name: str) -> None:
        pass

    def update_flow_output(
        self,
        flow_arn: str,
        output_arn: str,
        cidr_allow_list: list[str],
        description: str,
        destination: str,
        encryption: dict[str, str],
        max_latency: int,
        media_stream_output_configuration: list[dict[str, Any]],
        min_latency: int,
        port: int,
        protocol: str,
        remote_id: str,
        sender_control_port: int,
        sender_ip_address: str,
        smoothing_latency: int,
        stream_id: str,
        vpc_interface_attachment: dict[str, str],
    ) -> dict[str, Any]:
        pass

    def add_flow_sources(
        self, flow_arn: str, sources: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        pass

    def update_flow_source(
        self,
        flow_arn: str,
        source_arn: str,
        decryption: str,
        description: str,
        entitlement_arn: str,
        ingest_port: int,
        max_bitrate: int,
        max_latency: int,
        max_sync_buffer: int,
        media_stream_source_configurations: list[dict[str, Any]],
        min_latency: int,
        protocol: str,
        sender_control_port: int,
        sender_ip_address: str,
        stream_id: str,
        vpc_interface_name: str,
        whitelist_cidr: str,
    ) -> Optional[dict[str, Any]]:
        pass

    def grant_flow_entitlements(
        self,
        flow_arn: str,
        entitlements: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        pass

    def revoke_flow_entitlement(self, flow_arn: str, entitlement_arn: str) -> None:
        pass

    def update_flow_entitlement(
        self,
        flow_arn: str,
        entitlement_arn: str,
        description: str,
        encryption: dict[str, str],
        entitlement_status: str,
        name: str,
        subscribers: list[str],
    ) -> dict[str, Any]:
        pass


mediaconnect_backends = BackendDict(MediaConnectBackend, "mediaconnect")
