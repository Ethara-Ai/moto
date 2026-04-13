import json
from typing import Union

from moto.core.responses import BaseResponse

from .models import AthenaBackend, athena_backends


class AthenaResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="athena")

    @property
    def athena_backend(self) -> AthenaBackend:
        pass

    def create_work_group(self) -> Union[tuple[str, dict[str, int]], str]:
        name = self._get_param("Name")
        description = self._get_param("Description")
        configuration = self._get_param("Configuration", {})
        tags = self._get_param("Tags")
        work_group = self.athena_backend.create_work_group(
            name, configuration, description, tags
        )
        if not work_group:
            return self.error("WorkGroup already exists", 400)
        return json.dumps(
            {
                "CreateWorkGroupResponse": {
                    "ResponseMetadata": {
                        "RequestId": "384ac68d-3775-11df-8963-01868b7c937a"
                    }
                }
            }
        )

    def list_work_groups(self) -> str:
        pass

    def get_work_group(self) -> str:
        pass

    def delete_work_group(self) -> str:
        pass

    def start_query_execution(self) -> Union[tuple[str, dict[str, int]], str]:
        pass

    def get_query_execution(self) -> str:
        pass

    def create_capacity_reservation(self) -> Union[tuple[str, dict[str, int]], str]:
        pass

    def get_capacity_reservation(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    def list_capacity_reservations(self) -> str:
        pass

    def update_capacity_reservation(self) -> str:
        pass

    def get_query_results(self) -> str:
        pass

    def list_query_executions(self) -> str:
        pass

    def stop_query_execution(self) -> str:
        pass

    def error(self, msg: str, status: int) -> tuple[str, dict[str, int]]:
        return (
            json.dumps({"__type": "InvalidRequestException", "Message": msg}),
            {"status": status},
        )

    def create_named_query(self) -> Union[tuple[str, dict[str, int]], str]:
        pass

    def get_named_query(self) -> str:
        pass

    def list_data_catalogs(self) -> str:
        pass

    def list_tags_for_resource(self) -> Union[tuple[str, dict[str, int]], str]:
        resource_arn = self._get_param("ResourceARN")
        tags = self.athena_backend.list_tags_for_resource(resource_arn)
        if not tags:
            return self.error(f"Athena Resource, {resource_arn} Does Not Exist", 400)
        return json.dumps(tags)

    def tag_resource(self) -> str:
        """Handler for tag_resource API call."""
        resource_arn = self._get_param("ResourceARN")
        tags = self._get_param("Tags")
        response = self.athena_backend.tag_resource(resource_arn, tags)
        return json.dumps(response)

    def untag_resource(self) -> str:
        """Handler for untag_resource API call."""
        pass

    def get_data_catalog(self) -> str:
        pass

    def create_data_catalog(self) -> Union[tuple[str, dict[str, int]], str]:
        pass

    def list_named_queries(self) -> str:
        pass

    def create_prepared_statement(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    def get_prepared_statement(self) -> str:
        pass

    def get_query_runtime_statistics(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass
