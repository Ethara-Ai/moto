"""AWS Config integration for SNS resources."""

import json
from typing import Any, Optional

from moto.core.common_models import ConfigQueryModel
from moto.sns import sns_backends
from moto.sns.models import SNSBackend


class SNSConfigQuery(ConfigQueryModel[SNSBackend]):
    """Config query model for SNS topics."""

    def list_config_service_resources(
        self,
        account_id: str,
        partition: str,
        resource_ids: Optional[list[str]],
        resource_name: Optional[str],
        limit: int,
        next_token: Optional[str],
        backend_region: Optional[str] = None,
        resource_region: Optional[str] = None,
        aggregator: Optional[dict[str, Any]] = None,
    ) -> tuple[list[dict[str, Any]], Optional[str]]:
        pass

    def get_config_resource(
        self,
        account_id: str,
        partition: str,
        resource_id: str,
        resource_name: Optional[str] = None,
        backend_region: Optional[str] = None,
        resource_region: Optional[str] = None,
    ) -> Optional[dict[str, Any]]:
        pass


sns_config_query = SNSConfigQuery(sns_backends)
