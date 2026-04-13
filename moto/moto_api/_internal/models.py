from typing import Any, Optional

from moto.core import DEFAULT_ACCOUNT_ID
from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.config import default_user_config
from moto.core.model_instances import reset_model_data


class MotoAPIBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.proxy_urls_to_passthrough: set[str] = set()
        self.proxy_hosts_to_passthrough: set[str] = set()

    def reset(self) -> None:
        region_name = self.region_name
        account_id = self.account_id

        BackendDict.reset()
        reset_model_data()
        self.__init__(region_name, account_id)  # type: ignore[misc]

    def get_transition(self, model_name: str) -> dict[str, Any]:
        pass

    def set_transition(self, model_name: str, transition: dict[str, Any]) -> None:
        pass

    def unset_transition(self, model_name: str) -> None:
        pass

    def set_athena_result(
        self,
        rows: list[dict[str, Any]],
        column_info: list[dict[str, str]],
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_ce_cost_usage(self, result: dict[str, Any], account_id: str) -> None:
        pass

    def set_lambda_simple_result(
        self, result: str, account_id: str, region: str
    ) -> None:
        pass

    def set_resilience_result(
        self, result: list[dict[str, Any]], account_id: str, region: str
    ) -> None:
        pass

    def set_sagemaker_result(
        self,
        body: str,
        content_type: str,
        prod_variant: str,
        custom_attrs: str,
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_sagemaker_async_result(
        self,
        is_failure: bool,
        data: str,
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_rds_data_result(
        self,
        records: Optional[list[list[dict[str, Any]]]],
        column_metadata: Optional[list[dict[str, Any]]],
        nr_of_records_updated: Optional[int],
        generated_fields: Optional[list[dict[str, Any]]],
        formatted_records: Optional[str],
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_ecr_scan_finding_result(
        self,
        results: dict[str, Any],
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_inspector2_findings_result(
        self,
        results: Optional[list[list[dict[str, Any]]]],
        account_id: str,
        region: str,
    ) -> None:
        pass

    def set_timestream_result(
        self,
        query: Optional[str],
        query_results: list[dict[str, Any]],
        account_id: str,
        region: str,
    ) -> None:
        pass

    def get_proxy_passthrough(self) -> tuple[set[str], set[str]]:
        pass

    def set_proxy_passthrough(
        self, http_urls: list[str], https_hosts: list[str]
    ) -> None:
        pass

    def delete_proxy_passthroughs(self) -> None:
        pass

    def get_config(self) -> dict[str, Any]:
        pass

    def set_config(self, config: dict[str, Any]) -> None:
        pass


moto_api_backend = MotoAPIBackend(region_name="global", account_id=DEFAULT_ACCOUNT_ID)
