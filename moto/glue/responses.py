import json
from typing import Any, Optional, Union

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import EntityNotFoundException, InvalidInputException
from .models import (
    FakeCrawler,
    FakeJob,
    FakeSession,
    FakeTrigger,
    GlueBackend,
    glue_backends,
)
from .utils import Action, Predicate, validate_crawl_filters


class GlueResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="glue")

    @property
    def glue_backend(self) -> GlueBackend:
        pass

    @property
    def parameters(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def create_database(self) -> ActionResult:
        pass

    def get_database(self) -> ActionResult:
        database_name = self.parameters.get("Name")
        database = self.glue_backend.get_database(database_name)  # type: ignore[arg-type]
        return ActionResult({"Database": database.as_dict()})

    def get_databases(self) -> ActionResult:
        pass

    def update_database(self) -> ActionResult:
        pass

    def delete_database(self) -> EmptyResult:
        pass

    def create_table(self) -> ActionResult:
        database_name = self.parameters.get("DatabaseName")
        table_input = self.parameters.get("TableInput")
        table_name = table_input.get("Name")  # type: ignore
        open_table_format_input = self.parameters.get("OpenTableFormatInput")
        self.glue_backend.create_table(
            database_name,  # type: ignore[arg-type]
            table_name,
            table_input,  # type: ignore[arg-type]
            open_table_format_input,  # type: ignore[arg-type]
        )
        return EmptyResult()

    def get_table(self) -> ActionResult:
        database_name = self.parameters.get("DatabaseName")
        table_name = self.parameters.get("Name")
        table = self.glue_backend.get_table(database_name, table_name)  # type: ignore[arg-type]

        return ActionResult({"Table": table.as_dict()})

    def update_table(self) -> ActionResult:
        pass

    def get_table_versions(self) -> ActionResult:
        pass

    def get_table_version(self) -> ActionResult:
        pass

    def delete_table_version(self) -> ActionResult:
        pass

    def get_tables(self) -> ActionResult:
        pass

    def delete_table(self) -> ActionResult:
        database_name = self.parameters.get("DatabaseName")
        table_name = self.parameters.get("Name")
        self.glue_backend.delete_table(database_name, table_name)  # type: ignore[arg-type]
        return EmptyResult()

    def batch_delete_table(self) -> ActionResult:
        pass

    def get_partitions(self) -> ActionResult:
        pass

    def get_partition(self) -> ActionResult:
        database_name = self.parameters.get("DatabaseName")
        table_name = self.parameters.get("TableName")
        values = self.parameters.get("PartitionValues")

        p = self.glue_backend.get_partition(database_name, table_name, values)  # type: ignore[arg-type]

        return ActionResult({"Partition": p.as_dict()})

    def batch_get_partition(self) -> ActionResult:
        pass

    def create_partition(self) -> ActionResult:
        pass

    def batch_create_partition(self) -> ActionResult:
        pass

    def update_partition(self) -> ActionResult:
        pass

    def batch_update_partition(self) -> ActionResult:
        pass

    def delete_partition(self) -> ActionResult:
        pass

    def batch_delete_partition(self) -> ActionResult:
        pass

    def create_crawler(self) -> ActionResult:
        pass

    def get_crawler(self) -> ActionResult:
        pass

    def get_crawlers(self) -> ActionResult:
        pass

    def list_crawlers(self) -> ActionResult:
        pass

    def filter_crawlers_by_tags(
        self, crawlers: list[FakeCrawler], tags: dict[str, str]
    ) -> list[str]:
        pass

    def start_crawler(self) -> ActionResult:
        pass

    def stop_crawler(self) -> ActionResult:
        pass

    def delete_crawler(self) -> ActionResult:
        pass

    def list_crawls(self) -> ActionResult:
        pass

    def create_job(self) -> ActionResult:
        pass

    def get_job(self) -> ActionResult:
        pass

    def get_jobs(self) -> ActionResult:
        pass

    def start_job_run(self) -> ActionResult:
        pass

    def get_job_run(self) -> ActionResult:
        pass

    def get_job_runs(self) -> ActionResult:
        pass

    def list_jobs(self) -> ActionResult:
        pass

    def delete_job(self) -> ActionResult:
        pass

    def get_tags(self) -> ActionResult:
        resource_arn = self.parameters.get("ResourceArn")
        tags = self.glue_backend.get_tags(resource_arn)  # type: ignore[arg-type]
        return ActionResult({"Tags": tags})

    def tag_resource(self) -> ActionResult:
        resource_arn = self.parameters.get("ResourceArn")
        tags = self.parameters.get("TagsToAdd", {})
        self.glue_backend.tag_resource(resource_arn, tags)  # type: ignore[arg-type]
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def filter_jobs_by_tags(
        self, jobs: list[FakeJob], tags: dict[str, str]
    ) -> list[str]:
        pass

    def filter_triggers_by_tags(
        self, triggers: list[FakeTrigger], tags: dict[str, str]
    ) -> list[str]:
        pass

    def is_tags_match(self, resource_arn: str, tags: dict[str, str]) -> bool:
        pass

    def create_registry(self) -> ActionResult:
        pass

    def delete_registry(self) -> ActionResult:
        pass

    def get_registry(self) -> ActionResult:
        pass

    def list_registries(self) -> ActionResult:
        pass

    def create_schema(self) -> ActionResult:
        pass

    def register_schema_version(self) -> ActionResult:
        pass

    def get_schema_version(self) -> ActionResult:
        pass

    def get_schema_by_definition(self) -> ActionResult:
        pass

    def put_schema_version_metadata(self) -> ActionResult:
        pass

    def get_schema(self) -> ActionResult:
        pass

    def delete_schema(self) -> ActionResult:
        pass

    def update_schema(self) -> ActionResult:
        pass

    def create_session(self) -> ActionResult:
        pass

    def get_session(self) -> ActionResult:
        session_id = self.parameters.get("Id")
        session = self.glue_backend.get_session(session_id)  # type: ignore[arg-type]
        return ActionResult({"Session": session.as_dict()})

    def list_sessions(self) -> ActionResult:
        pass

    def _filter_sessions_by_tags(
        self, sessions: list[FakeSession], tags: dict[str, str]
    ) -> list[str]:
        pass

    def stop_session(self) -> ActionResult:
        pass

    def delete_session(self) -> ActionResult:
        pass

    def batch_get_crawlers(self) -> ActionResult:
        pass

    def batch_get_jobs(self) -> ActionResult:
        pass

    def get_partition_indexes(self) -> ActionResult:
        pass

    def create_trigger(self) -> ActionResult:
        pass

    def get_trigger(self) -> ActionResult:
        pass

    def get_triggers(self) -> ActionResult:
        pass

    def list_triggers(self) -> ActionResult:
        pass

    def batch_get_triggers(self) -> ActionResult:
        pass

    def start_trigger(self) -> ActionResult:
        pass

    def stop_trigger(self) -> ActionResult:
        pass

    def delete_trigger(self) -> ActionResult:
        pass

    def get_dev_endpoints(self) -> ActionResult:
        pass

    def create_dev_endpoint(self) -> ActionResult:
        pass

    def get_dev_endpoint(self) -> ActionResult:
        pass

    def delete_dev_endpoint(self) -> ActionResult:
        pass

    def create_connection(self) -> ActionResult:
        pass

    def get_connection(self) -> ActionResult:
        pass

    def get_connections(self) -> ActionResult:
        pass

    def put_data_catalog_encryption_settings(self) -> ActionResult:
        pass

    def get_data_catalog_encryption_settings(self) -> ActionResult:
        pass

    def put_resource_policy(self) -> ActionResult:
        params = json.loads(self.body)
        policy_in_json = params.get("PolicyInJson")
        resource_arn = params.get("ResourceArn")
        policy_hash_condition = params.get("PolicyHashCondition")
        policy_exists_condition = params.get("PolicyExistsCondition")
        enable_hybrid = params.get("EnableHybrid")

        policy_hash = self.glue_backend.put_resource_policy(
            policy_in_json=policy_in_json,
            resource_arn=resource_arn,
            policy_hash_condition=policy_hash_condition,
            policy_exists_condition=policy_exists_condition,
            enable_hybrid=enable_hybrid,
        )

        return ActionResult(policy_hash)

    def get_resource_policy(self) -> ActionResult:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceArn")
        response = self.glue_backend.get_resource_policy(
            resource_arn=resource_arn,
        )

        return ActionResult(response)

    def delete_resource_policy(self) -> ActionResult:
        params = json.loads(self.body)
        policy_hash_condition = params.get("PolicyHashCondition")
        resource_arn = params.get("ResourceArn")
        self.glue_backend.delete_resource_policy(
            resource_arn=resource_arn,
            policy_hash_condition=policy_hash_condition,
        )

        return EmptyResult()

    def create_workflow(self) -> ActionResult:
        pass

    def get_workflow(self) -> ActionResult:
        pass

    def list_workflows(self) -> ActionResult:
        pass

    def batch_get_workflows(self) -> ActionResult:
        pass

    def update_workflow(self) -> ActionResult:
        pass

    def delete_workflow(self) -> ActionResult:
        pass

    def get_workflow_run(self) -> ActionResult:
        pass

    def get_workflow_runs(self) -> ActionResult:
        pass

    def start_workflow_run(self) -> ActionResult:
        pass

    def stop_workflow_run(self) -> ActionResult:
        pass

    def get_workflow_run_properties(self) -> ActionResult:
        pass

    def put_workflow_run_properties(self) -> ActionResult:
        pass

    def create_security_configuration(self) -> ActionResult:
        name = self._get_param("Name")
        configuration = self._get_param("EncryptionConfiguration")

        sc = self.glue_backend.create_security_configuration(name, configuration)
        return ActionResult({"Name": sc.name, "CreatedTimestamp": sc.created_time})

    def get_security_configuration(self) -> ActionResult:
        pass

    def delete_security_configuration(self) -> ActionResult:
        name = self._get_param("Name")
        self.glue_backend.delete_security_configuration(name)
        return EmptyResult()

    def get_security_configurations(self) -> ActionResult:
        pass
