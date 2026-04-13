import json
from typing import Any

from moto.core.responses import BaseResponse

from .models import ConfigBackend, config_backends


class ConfigResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="config")

    @property
    def config_backend(self) -> ConfigBackend:
        pass

    def put_configuration_recorder(self) -> str:
        pass

    def put_configuration_aggregator(self) -> str:
        pass

    def describe_configuration_aggregators(self) -> str:
        pass

    def delete_configuration_aggregator(self) -> str:
        pass

    def put_aggregation_authorization(self) -> str:
        pass

    def describe_aggregation_authorizations(self) -> str:
        pass

    def delete_aggregation_authorization(self) -> str:
        pass

    def describe_configuration_recorders(self) -> str:
        pass

    def describe_configuration_recorder_status(self) -> str:
        pass

    def put_delivery_channel(self) -> str:
        pass

    def describe_delivery_channels(self) -> str:
        pass

    def describe_delivery_channel_status(self) -> str:
        raise NotImplementedError()

    def delete_delivery_channel(self) -> str:
        pass

    def delete_configuration_recorder(self) -> str:
        pass

    def start_configuration_recorder(self) -> str:
        pass

    def stop_configuration_recorder(self) -> str:
        pass

    def list_discovered_resources(self) -> str:
        pass

    def list_aggregate_discovered_resources(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        schema = self.config_backend.list_tags_for_resource(
            self._get_param("ResourceArn"), self._get_param("Limit")
        )
        return json.dumps(schema)

    def get_resource_config_history(self) -> str:
        pass

    def batch_get_resource_config(self) -> str:
        pass

    def batch_get_aggregate_resource_config(self) -> str:
        pass

    def put_evaluations(self) -> str:
        pass

    def put_organization_conformance_pack(self) -> str:
        pass

    def describe_organization_conformance_packs(self) -> str:
        pass

    def describe_organization_conformance_pack_statuses(self) -> str:
        pass

    def get_organization_conformance_pack_detailed_status(self) -> str:
        # 'Filters' parameter is not implemented yet
        pass

    def delete_organization_conformance_pack(self) -> str:
        pass

    def tag_resource(self) -> str:
        self.config_backend.tag_resource(
            self._get_param("ResourceArn"), self._get_param("Tags")
        )
        return ""

    def untag_resource(self) -> str:
        pass

    def put_config_rule(self) -> str:
        pass

    def describe_config_rules(self) -> str:
        pass

    def delete_config_rule(self) -> str:
        pass

    def put_retention_configuration(self) -> str:
        pass

    def describe_retention_configurations(self) -> str:
        pass

    def delete_retention_configuration(self) -> str:
        pass

    def select_resource_config(self) -> str:
        pass

    def put_resource_config(self) -> str:
        pass

    def delete_resource_config(self) -> str:
        pass
