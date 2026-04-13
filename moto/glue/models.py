import hashlib
import re
from collections import OrderedDict
from datetime import datetime
from typing import Any, Optional, Union

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import utcnow
from moto.moto_api._internal import mock_random
from moto.moto_api._internal.managed_state_model import ManagedState
from moto.utilities.utils import get_partition

from ..utilities.paginator import paginate
from ..utilities.tagging_service import TaggingService
from .exceptions import (
    AlreadyExistsException,
    ConcurrentRunsExceededException,
    CrawlerAlreadyExistsException,
    CrawlerNotFoundException,
    CrawlerNotRunningException,
    CrawlerRunningException,
    DatabaseAlreadyExistsException,
    DatabaseNotFoundException,
    EntityNotFoundException,
    IllegalSessionStateException,
    JobNotFoundException,
    JobRunNotFoundException,
    JsonRESTError,
    NoCrawlsEntryForCrawler,
    PartitionAlreadyExistsException,
    PartitionNotFoundException,
    SchemaNotFoundException,
    SchemaVersionMetadataAlreadyExistsException,
    SchemaVersionNotFoundFromSchemaIdException,
    SchemaVersionNotFoundFromSchemaVersionIdException,
    SessionAlreadyExistsException,
    SessionNotFoundException,
    TableAlreadyExistsException,
    TableNotFoundException,
    TriggerNotFoundException,
    VersionNotFoundException,
)
from .glue_schema_registry_constants import (
    AVAILABLE_STATUS,
    DEFAULT_REGISTRY_NAME,
    DELETING_STATUS,
)
from .glue_schema_registry_utils import (
    delete_schema_response,
    get_put_schema_version_metadata_response,
    get_schema_version_if_definition_exists,
    validate_number_of_schema_version_metadata_allowed,
    validate_register_schema_version_params,
    validate_registry_id,
    validate_registry_params,
    validate_schema_definition_length,
    validate_schema_id,
    validate_schema_params,
    validate_schema_version_metadata_pattern_and_length,
    validate_schema_version_params,
)
from .utils import Action, CrawlFilter, FilterField, FilterOperator, Predicate


class FakeDevEndpoint(BaseModel):
    def __init__(
        self,
        endpoint_name: str,
        role_arn: str,
        security_group_ids: list[str],
        subnet_id: str,
        worker_type: str = "Standard",
        glue_version: str = "1.0",
        number_of_workers: int = 5,
        number_of_nodes: int = 5,
        extra_python_libs_s3_path: Optional[str] = None,
        extra_jars_s3_path: Optional[str] = None,
        security_configuration: Optional[str] = None,
        arguments: Optional[dict[str, str]] = None,
        tags: Optional[dict[str, str]] = None,
    ):
        pubkey = """ssh-rsa
        AAAAB3NzaC1yc2EAAAADAQABAAABAQDV5+voluw2zmzqpqCAqtsyoP01TQ8Ydx1eS1yD6wUsHcPqMIqpo57YxiC8XPwrdeKQ6GG6MC3bHsgXoPypGP0LyixbiuLTU31DnnqorcHt4bWs6rQa7dK2pCCflz2fhYRt5ZjqSNsAKivIbqkH66JozN0SySIka3kEV79GdB0BicioKeEJlCwM9vvxafyzjWf/z8E0lh4ni3vkLpIVJ0t5l+Qd9QMJrT6Is0SCQPVagTYZoi8+fWDoGsBa8vyRwDjEzBl28ZplKh9tSyDkRIYszWTpmK8qHiqjLYZBfAxXjGJbEYL1iig4ZxvbYzKEiKSBi1ZMW9iWjHfZDZuxXAmB
        example
        """

        self.endpoint_name = endpoint_name
        self.role_arn = role_arn
        self.security_group_ids = security_group_ids
        self.subnet_id = subnet_id
        self.worker_type = worker_type
        self.glue_version = glue_version
        self.number_of_workers = number_of_workers
        self.number_of_nodes = number_of_nodes
        self.extra_python_libs_s3_path = extra_python_libs_s3_path
        self.extra_jars_s3_path = extra_jars_s3_path
        self.security_configuration = security_configuration
        self.arguments = arguments or {}
        self.tags = tags or {}

        # AWS Generated Fields
        self.created_timestamp = utcnow()
        self.last_modified_timestamp = self.created_timestamp
        self.status = "READY"
        self.availability_zone = "us-east-1a"
        self.private_address = "10.0.0.1"
        # TODO: Get the vpc id from the subnet using the subnet_id
        self.vpc_id = "vpc-12345678" if subnet_id != "subnet-default" else None
        self.yarn_endpoint_address = (
            f"yarn-{endpoint_name}.glue.amazonaws.com"
            if subnet_id == "subnet-default"
            else None
        )
        self.public_address = (
            f"{endpoint_name}.glue.amazonaws.com"
            if subnet_id == "subnet-default"
            else None
        )
        self.zeppelin_remote_spark_interpreter_port = 9007
        self.public_key = pubkey
        self.public_keys = [self.public_key]

    def as_dict(self) -> dict[str, Any]:
        response = {
            "EndpointName": self.endpoint_name,
            "RoleArn": self.role_arn,
            "SecurityGroupIds": self.security_group_ids,
            "SubnetId": self.subnet_id,
            "YarnEndpointAddress": self.yarn_endpoint_address,
            "PrivateAddress": self.private_address,
            "ZeppelinRemoteSparkInterpreterPort": self.zeppelin_remote_spark_interpreter_port,
            "Status": self.status,
            "WorkerType": self.worker_type,
            "GlueVersion": self.glue_version,
            "NumberOfWorkers": self.number_of_workers,
            "NumberOfNodes": self.number_of_nodes,
            "AvailabilityZone": self.availability_zone,
            "VpcId": self.vpc_id,
            "ExtraPythonLibsS3Path": self.extra_python_libs_s3_path,
            "ExtraJarsS3Path": self.extra_jars_s3_path,
            "CreatedTimestamp": self.created_timestamp,
            "LastModifiedTimestamp": self.last_modified_timestamp,
            "PublicKey": self.public_key,
            "PublicKeys": self.public_keys,
            "SecurityConfiguration": self.security_configuration,
            "Arguments": self.arguments,
        }
        if self.public_address:
            response["PublicAddress"] = self.public_address
        return response


class GlueBackend(BaseBackend):
    PAGINATION_MODEL = {
        "get_connections": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "get_jobs": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "get_triggers": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "list_crawlers": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "list_jobs": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "list_sessions": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "session_id",
        },
        "list_triggers": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "name",
        },
        "get_dev_endpoints": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "endpoint_name",
        },
        "get_job_runs": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "job_run_id",
        },
        "list_crawls": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 20,
            "unique_attribute": "crawl_id",
        },
        "list_workflows": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 20,
            "unique_attribute": "name",
        },
        "get_workflow_runs": {
            "input_token": "next_token",
            "limit_key": "max_results",
            "limit_default": 100,
            "unique_attribute": "workflow_run_id",
        },
    }

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.region_name = region_name
        self.account_id = account_id
        self.databases: dict[str, FakeDatabase] = OrderedDict()
        self.crawlers: dict[str, FakeCrawler] = OrderedDict()
        self.connections: dict[str, FakeConnection] = OrderedDict()
        self.jobs: dict[str, FakeJob] = OrderedDict()
        self.job_runs: dict[str, FakeJobRun] = OrderedDict()
        self.sessions: dict[str, FakeSession] = OrderedDict()
        self.tagger = TaggingService()
        self.triggers: dict[str, FakeTrigger] = OrderedDict()
        self.registries: dict[str, FakeRegistry] = OrderedDict()
        self.workflows: dict[str, FakeWorkflow] = OrderedDict()
        self.security_configurations: dict[str, FakeSecurityConfiguration] = (
            OrderedDict()
        )
        self.num_schemas = 0
        self.num_schema_versions = 0
        self.dev_endpoints: dict[str, FakeDevEndpoint] = OrderedDict()
        self.data_catalog_encryption_settings: dict[str, dict[str, Any]] = {}
        self.resource_policies: dict[str, dict[str, Any]] = {}
        self.default_catalog_arn = f"arn:{get_partition(self.region_name)}:glue:{self.region_name}:{self.account_id}:catalog"

    def create_database(
        self,
        database_name: str,
        database_input: dict[str, Any],
        tags: Optional[dict[str, str]] = None,
    ) -> "FakeDatabase":
        pass

    def get_database(self, database_name: str) -> "FakeDatabase":
        try:
            return self.databases[database_name]
        except KeyError:
            raise DatabaseNotFoundException(database_name)

    def update_database(
        self, database_name: str, database_input: dict[str, Any]
    ) -> None:
        pass

    def get_databases(self) -> list["FakeDatabase"]:
        pass

    def delete_database(self, database_name: str) -> None:
        pass

    def create_table(
        self,
        database_name: str,
        table_name: str,
        table_input: dict[str, Any],
        open_table_format_input: Optional[dict[str, Any]] = None,
    ) -> "FakeTable":
        database = self.get_database(database_name)

        if table_name in database.tables:
            raise TableAlreadyExistsException()

        table = FakeTable(
            database_name,
            table_name,
            table_input,
            catalog_id=self.account_id,
            open_table_format_input=open_table_format_input,
        )
        database.tables[table_name] = table
        return table

    def get_table(self, database_name: str, table_name: str) -> "FakeTable":
        database = self.get_database(database_name)
        try:
            return database.tables[table_name]
        except KeyError:
            raise TableNotFoundException(table_name)

    def get_tables(
        self, database_name: str, expression: Optional[str]
    ) -> list["FakeTable"]:
        pass

    def delete_table(self, database_name: str, table_name: str) -> None:
        database = self.get_database(database_name)
        try:
            del database.tables[table_name]
        except KeyError:
            raise TableNotFoundException(table_name)

    def update_table(
        self, database_name: str, table_name: str, table_input: dict[str, Any]
    ) -> None:
        pass

    def get_table_version(
        self, database_name: str, table_name: str, ver_id: str
    ) -> dict[str, Any]:
        pass

    def get_table_versions(
        self, database_name: str, table_name: str
    ) -> dict[str, dict[str, Any]]:
        pass

    def delete_table_version(
        self, database_name: str, table_name: str, version_id: str
    ) -> None:
        pass

    def create_partition(
        self, database_name: str, table_name: str, part_input: dict[str, Any]
    ) -> None:
        pass

    def get_partition(
        self, database_name: str, table_name: str, values: str
    ) -> "FakePartition":
        table = self.get_table(database_name, table_name)
        return table.get_partition(values)

    def get_partitions(
        self, database_name: str, table_name: str, expression: str
    ) -> list["FakePartition"]:
        """
        See https://docs.aws.amazon.com/glue/latest/webapi/API_GetPartitions.html
        for supported expressions.

        Expression caveats:

        - Column names must consist of UPPERCASE, lowercase, dots and underscores only.
        - Literal dates and timestamps must be valid, i.e. no support for February 31st.
        - LIKE expressions are converted to Python regexes, escaping special characters.
          Only % and _ wildcards are supported, and SQL escaping using [] does not work.
        """
        pass

    def update_partition(
        self,
        database_name: str,
        table_name: str,
        part_input: dict[str, Any],
        part_to_update: str,
    ) -> None:
        pass

    def delete_partition(
        self, database_name: str, table_name: str, part_to_delete: int
    ) -> None:
        pass

    def create_crawler(
        self,
        name: str,
        role: str,
        database_name: str,
        description: str,
        targets: dict[str, Any],
        schedule: str,
        classifiers: list[str],
        table_prefix: str,
        schema_change_policy: dict[str, str],
        recrawl_policy: dict[str, str],
        lineage_configuration: dict[str, str],
        configuration: str,
        crawler_security_configuration: str,
        tags: dict[str, str],
    ) -> None:
        pass

    def get_crawler(self, name: str) -> "FakeCrawler":
        pass

    def get_crawlers(self) -> list["FakeCrawler"]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_crawlers(self) -> list["FakeCrawler"]:
        pass

    def start_crawler(self, name: str) -> None:
        pass

    def stop_crawler(self, name: str) -> None:
        pass

    def delete_crawler(self, name: str) -> None:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_crawls(
        self, crawler_name: str, filters: list[CrawlFilter]
    ) -> list["FakeCrawl"]:
        pass

    def create_job(
        self,
        name: str,
        role: str,
        command: str,
        description: str,
        log_uri: str,
        execution_property: dict[str, int],
        default_arguments: dict[str, str],
        non_overridable_arguments: dict[str, str],
        connections: dict[str, list[str]],
        max_retries: int,
        allocated_capacity: int,
        timeout: int,
        max_capacity: float,
        security_configuration: str,
        tags: dict[str, str],
        notification_property: dict[str, int],
        glue_version: str,
        number_of_workers: int,
        worker_type: str,
        code_gen_configuration_nodes: dict[str, Any],
        execution_class: str,
        source_control_details: dict[str, str],
    ) -> None:
        pass

    def get_job(self, name: str) -> "FakeJob":
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_jobs(self) -> list["FakeJob"]:
        pass

    def start_job_run(
        self,
        name: str,
        arguments: Optional[dict[str, str]],
        allocated_capacity: Optional[int],
        max_capacity: Optional[float],
        timeout: Optional[int],
        worker_type: Optional[str],
        security_configuration: Optional[str],
        number_of_workers: Optional[int],
        notification_property: Optional[dict[str, int]],
        previous_run_id: Optional[str],
    ) -> str:
        pass

    def get_job_run(self, name: str, run_id: str) -> "FakeJobRun":
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_job_runs(self, job_name: str) -> list["FakeJobRun"]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_jobs(self) -> list["FakeJob"]:
        pass

    def delete_job(self, name: str) -> None:
        pass

    def get_tags(self, resource_id: str) -> dict[str, str]:
        return self.tagger.get_tag_dict_for_resource(resource_id)

    def tag_resource(self, resource_arn: str, tags: Optional[dict[str, str]]) -> None:
        tag_list = TaggingService.convert_dict_to_tags_input(tags or {})
        self.tagger.tag_resource(resource_arn, tag_list)

    def untag_resource(self, resource_arn: str, tag_keys: list[str]) -> None:
        pass

    def create_registry(
        self,
        registry_name: str,
        description: Optional[str] = None,
        tags: Optional[dict[str, str]] = None,
    ) -> dict[str, Any]:
        # If registry name id default-registry, create default-registry
        pass

    def delete_registry(self, registry_id: dict[str, Any]) -> dict[str, Any]:
        pass

    def get_registry(self, registry_id: dict[str, Any]) -> dict[str, Any]:
        pass

    def list_registries(self) -> list[dict[str, Any]]:
        pass

    def create_schema(
        self,
        registry_id: dict[str, Any],
        schema_name: str,
        data_format: str,
        compatibility: str,
        schema_definition: str,
        description: Optional[str] = None,
        tags: Optional[dict[str, str]] = None,
    ) -> dict[str, Any]:
        """
        The following parameters/features are not yet implemented: Glue Schema Registry: compatibility checks NONE | BACKWARD | BACKWARD_ALL | FORWARD | FORWARD_ALL | FULL | FULL_ALL and  Data format parsing and syntax validation.
        """
        pass

    def register_schema_version(
        self, schema_id: dict[str, Any], schema_definition: str
    ) -> dict[str, Any]:
        # Validate Schema Id
        pass

    def get_schema_version(
        self,
        schema_id: Optional[dict[str, str]] = None,
        schema_version_id: Optional[str] = None,
        schema_version_number: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:
        # Validate Schema Parameters
        pass

    def get_schema_by_definition(
        self, schema_id: dict[str, str], schema_definition: str
    ) -> dict[str, Any]:
        # Validate SchemaId
        pass

    def put_schema_version_metadata(
        self,
        schema_id: dict[str, Any],
        schema_version_number: dict[str, str],
        schema_version_id: str,
        metadata_key_value: dict[str, str],
    ) -> dict[str, Any]:
        # Validate metadata_key_value and schema version params
        pass

    def get_schema(self, schema_id: dict[str, str]) -> dict[str, Any]:
        pass

    def delete_schema(self, schema_id: dict[str, str]) -> dict[str, Any]:
        # Validate schema_id
        pass

    def update_schema(
        self, schema_id: dict[str, str], compatibility: str, description: str
    ) -> dict[str, Any]:
        """
        The SchemaVersionNumber-argument is not yet implemented
        """
        pass

    def create_session(
        self,
        session_id: str,
        description: str,
        role: str,
        command: dict[str, str],
        timeout: int,
        idle_timeout: int,
        default_arguments: dict[str, str],
        connections: dict[str, list[str]],
        max_capacity: float,
        number_of_workers: int,
        worker_type: str,
        security_configuration: str,
        glue_version: str,
        tags: dict[str, str],
        request_origin: str,
    ) -> None:
        pass

    def get_session(self, session_id: str) -> "FakeSession":
        try:
            return self.sessions[session_id]
        except KeyError:
            raise SessionNotFoundException(session_id)

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_sessions(self) -> list["FakeSession"]:
        pass

    def stop_session(self, session_id: str) -> None:
        pass

    def delete_session(self, session_id: str) -> None:
        pass

    def create_trigger(
        self,
        name: str,
        workflow_name: str,
        trigger_type: str,
        schedule: str,
        predicate: Optional[Predicate],
        actions: list[Action],
        description: str,
        start_on_creation: bool,
        tags: dict[str, str],
        event_batching_condition: dict[str, Any],
    ) -> None:
        pass

    def get_trigger(self, name: str) -> "FakeTrigger":
        pass

    def start_trigger(self, name: str) -> None:
        pass

    def stop_trigger(self, name: str) -> None:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_triggers(self, dependent_job_name: str) -> list["FakeTrigger"]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_triggers(self, dependent_job_name: str) -> list["FakeTrigger"]:
        pass

    def delete_trigger(self, name: str) -> None:
        pass

    def batch_delete_table(
        self, database_name: str, tables: list[str]
    ) -> list[dict[str, Any]]:
        pass

    def batch_get_partition(
        self,
        database_name: str,
        table_name: str,
        partitions_to_get: list[dict[str, str]],
    ) -> list[dict[str, Any]]:
        pass

    def batch_create_partition(
        self, database_name: str, table_name: str, partition_input: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        pass

    def batch_update_partition(
        self, database_name: str, table_name: str, entries: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        pass

    def batch_delete_partition(
        self, database_name: str, table_name: str, parts: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        pass

    def batch_get_crawlers(self, crawler_names: list[str]) -> list[dict[str, Any]]:
        pass

    def batch_get_jobs(self, job_names: list[str]) -> list[dict[str, Any]]:
        pass

    def batch_get_triggers(self, trigger_names: list[str]) -> list[dict[str, Any]]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_dev_endpoints(self) -> list["FakeDevEndpoint"]:
        pass

    def create_dev_endpoint(
        self,
        endpoint_name: str,
        role_arn: str,
        security_group_ids: Optional[list[str]] = None,
        subnet_id: Optional[str] = None,
        public_key: Optional[str] = None,
        public_keys: Optional[list[str]] = None,
        number_of_nodes: Optional[int] = None,
        worker_type: str = "Standard",
        glue_version: str = "5.0",
        number_of_workers: Optional[int] = None,
        extra_python_libs_s3_path: Optional[str] = None,
        extra_jars_s3_path: Optional[str] = None,
        security_configuration: Optional[str] = None,
        tags: Optional[dict[str, str]] = None,
        arguments: Optional[dict[str, str]] = None,
    ) -> FakeDevEndpoint:
        pass

    def get_dev_endpoint(self, endpoint_name: str) -> FakeDevEndpoint:
        pass

    def delete_dev_endpoint(self, endpoint_name: str) -> None:
        pass

    def create_connection(
        self,
        catalog_id: str,
        connection_input: dict[str, Any],
        tags: dict[str, str],
    ) -> str:
        pass

    def get_connection(
        self,
        catalog_id: str,
        name: str,
        hide_password: bool,
        apply_override_for_compute_environment: str,
    ) -> "FakeConnection":
        # TODO: Implement filtering
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_connections(
        self, catalog_id: str, filter: dict[str, Any], hide_password: bool
    ) -> list["FakeConnection"]:
        # TODO: Implement filtering
        pass

    def put_data_catalog_encryption_settings(
        self,
        catalog_id: Optional[str],
        data_catalog_encryption_settings: dict[str, Any],
    ) -> dict[str, Any]:
        pass

    def get_data_catalog_encryption_settings(
        self, catalog_id: Optional[str]
    ) -> dict[str, Any]:
        pass

    def put_resource_policy(
        self,
        policy_in_json: str,
        resource_arn: Optional[str] = None,
        policy_hash_condition: Optional[str] = None,
        policy_exists_condition: Optional[str] = None,
        enable_hybrid: Optional[str] = None,
    ) -> dict[str, str]:
        if resource_arn is None:
            resource_arn = self.default_catalog_arn

        policy_dict = self.resource_policies.get(resource_arn, {})

        if policy_exists_condition and policy_exists_condition != "NONE":
            if policy_exists_condition == "MUST_EXIST" and not policy_dict:
                raise JsonRESTError(
                    "ResourceNumberLimitExceededException", "Policy does not exist"
                )
            elif policy_exists_condition == "NOT_EXIST" and policy_dict:
                raise JsonRESTError(
                    "ResourceNumberLimitExceededException", "Policy already exists"
                )

        if (
            policy_hash_condition
            and policy_dict
            and policy_hash_condition != policy_dict.get("PolicyHash")
        ):
            raise JsonRESTError(
                "ConcurrentModificationException", "Policy hash condition not met"
            )

        policy_hash = hashlib.md5(policy_in_json.encode()).hexdigest()

        if not policy_dict:
            policy_dict = {
                "PolicyInJson": policy_in_json,
                "PolicyHash": policy_hash,
                "CreateTime": utcnow(),
                "UpdateTime": utcnow(),
            }
        else:
            policy_dict.update(
                {
                    "PolicyInJson": policy_in_json,
                    "PolicyHash": policy_hash,
                    "UpdateTime": utcnow(),
                }
            )

        if enable_hybrid in ("TRUE", "FALSE"):
            policy_dict["EnableHybrid"] = enable_hybrid

        self.resource_policies[resource_arn] = policy_dict

        return {"PolicyHash": policy_hash}

    def get_resource_policy(self, resource_arn: Optional[str] = None) -> dict[str, Any]:
        if resource_arn is None:
            resource_arn = self.default_catalog_arn

        if resource_arn not in self.resource_policies:
            return {}

        policy = self.resource_policies[resource_arn]

        response = {
            "PolicyInJson": policy["PolicyInJson"],
            "PolicyHash": policy["PolicyHash"],
            "CreateTime": policy["CreateTime"],
            "UpdateTime": policy["UpdateTime"],
        }

        return response

    def delete_resource_policy(
        self,
        resource_arn: Optional[str] = None,
        policy_hash_condition: Optional[str] = None,
    ) -> dict[str, str]:
        if resource_arn is None:
            resource_arn = self.default_catalog_arn

        if resource_arn not in self.resource_policies:
            raise EntityNotFoundException(
                "Policy does not exist",
            )
        policy_dict = self.resource_policies.get(resource_arn, {})

        if (
            policy_hash_condition
            and policy_dict
            and policy_hash_condition != policy_dict.get("PolicyHash")
        ):
            raise JsonRESTError(
                "ConcurrentModificationException", "Policy hash condition not met"
            )

        del self.resource_policies[resource_arn]
        return {}

    def create_workflow(
        self,
        name: str,
        default_run_properties: Optional[dict[str, str]],
        description: Optional[str],
        max_concurrent_runs: Optional[int],
        tags: Optional[dict[str, str]],
    ) -> str:
        pass

    def get_workflow(
        self,
        name: str,
    ) -> dict[str, Any]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_workflows(self) -> list[str]:
        pass

    def update_workflow(
        self,
        name: str,
        default_run_properties: Optional[dict[str, str]],
        description: Optional[str],
        max_concurrent_runs: Optional[int],
    ) -> str:
        pass

    def delete_workflow(
        self,
        name: str,
    ) -> str:
        pass

    def get_workflow_run(
        self,
        workflow_name: str,
        run_id: str,
    ) -> dict[str, Any]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def get_workflow_runs(
        self,
        workflow_name: str,
    ) -> list[dict[str, Union[str, datetime, dict[str, str]]]]:
        pass

    def start_workflow_run(
        self, workflow_name: str, properties: Optional[dict[str, str]]
    ) -> str:
        pass

    def stop_workflow_run(
        self,
        workflow_name: str,
        run_id: str,
    ) -> None:
        pass

    def get_workflow_run_properties(
        self,
        workflow_name: str,
        run_id: str,
    ) -> dict[str, str]:
        pass

    def put_workflow_run_properties(
        self,
        workflow_name: str,
        run_id: str,
        properties: dict[str, str],
    ) -> None:
        pass

    def create_security_configuration(
        self, name: str, configuration: dict[str, Any]
    ) -> "FakeSecurityConfiguration":
        if name in self.security_configurations:
            raise AlreadyExistsException(f"SecurityConfiguration {name} already exists")
        security_configuration = FakeSecurityConfiguration(name, configuration)
        self.security_configurations[name] = security_configuration
        return security_configuration

    def get_security_configuration(self, name: str) -> "FakeSecurityConfiguration":
        pass

    def delete_security_configuration(self, name: str) -> None:
        try:
            del self.security_configurations[name]
        except KeyError:
            raise EntityNotFoundException(f"SecurityConfiguration {name} not found")

    def get_security_configurations(self) -> list["FakeSecurityConfiguration"]:
        """Pagination is not yet implemented"""
        pass


class FakeSecurityConfiguration(BaseModel):
    def __init__(self, name: str, configuration: dict[str, Any]):
        self.name = name
        self.configuration = configuration
        self.created_time = utcnow()

    def as_dict(self) -> dict[str, Any]:
        return {
            "Name": self.name,
            "CreatedTime": self.created_time,
            "EncryptionConfiguration": self.configuration,
        }


class FakeDatabase(BaseModel):
    def __init__(
        self, database_name: str, database_input: dict[str, Any], catalog_id: str
    ):
        self.name = database_name
        self.input = database_input
        self.catalog_id = catalog_id
        self.created_time = utcnow()
        self.tables: dict[str, FakeTable] = OrderedDict()

    def as_dict(self) -> dict[str, Any]:
        return {
            "Name": self.name,
            "Description": self.input.get("Description"),
            "LocationUri": self.input.get("LocationUri"),
            "Parameters": self.input.get("Parameters"),
            "CreateTime": self.created_time,
            "CreateTableDefaultPermissions": self.input.get(
                "CreateTableDefaultPermissions"
            ),
            "TargetDatabase": self.input.get("TargetDatabase"),
            "CatalogId": self.input.get("CatalogId") or self.catalog_id,
        }


class FakeTable(BaseModel):
    def __init__(
        self,
        database_name: str,
        table_name: str,
        table_input: dict[str, Any],
        catalog_id: str,
        open_table_format_input: Optional[dict[str, Any]] = None,
    ):
        self.database_name = database_name
        self.name = table_name
        self.catalog_id = catalog_id
        self.partitions: dict[str, FakePartition] = OrderedDict()
        self.created_time = utcnow()
        self.updated_time: Optional[datetime] = None
        self._current_version = 1
        if open_table_format_input and "IcebergInput" in open_table_format_input:
            table_input.setdefault("Parameters", {})
            table_input["Parameters"]["table_type"] = "ICEBERG"
        self.versions: dict[str, dict[str, Any]] = {
            str(self._current_version): table_input
        }

    def update(self, table_input: dict[str, Any]) -> None:
        self.versions[str(self._current_version + 1)] = table_input
        self._current_version += 1
        self.updated_time = utcnow()

    def get_version(self, ver: str) -> dict[str, Any]:
        try:
            int(ver)
        except ValueError as e:
            raise JsonRESTError("InvalidInputException", str(e))

        try:
            return self.versions[ver]
        except KeyError:
            raise VersionNotFoundException()

    def delete_version(self, version_id: str) -> None:
        pass

    def as_dict(self, version: Optional[str] = None) -> dict[str, Any]:
        version = version or self._current_version  # type: ignore
        obj = {
            "DatabaseName": self.database_name,
            "Name": self.name,
            "CreateTime": self.created_time,
            **self.get_version(str(version)),
            # Add VersionId after we get the version-details, just to make sure that it's a valid version (int)
            "VersionId": str(version),
            "CatalogId": self.catalog_id,
        }
        if self.updated_time is not None:
            obj["UpdateTime"] = self.updated_time
        return obj

    def create_partition(self, partiton_input: dict[str, Any]) -> None:
        pass

    def get_partitions(self, expression: str) -> list["FakePartition"]:
        # Only load pyparsing when necessary
        pass

    def get_partition(self, values: str) -> "FakePartition":
        try:
            return self.partitions[str(values)]
        except KeyError:
            raise PartitionNotFoundException()

    def update_partition(self, old_values: str, partiton_input: dict[str, Any]) -> None:
        pass

    def delete_partition(self, values: int) -> None:
        pass


class FakePartition(BaseModel):
    def __init__(
        self, database_name: str, table_name: str, partiton_input: dict[str, Any]
    ):
        self.creation_time = utcnow()
        self.database_name = database_name
        self.table_name = table_name
        self.partition_input = partiton_input
        self.values = self.partition_input.get("Values", [])

    def as_dict(self) -> dict[str, Any]:
        obj = {
            "DatabaseName": self.database_name,
            "TableName": self.table_name,
            "CreationTime": self.creation_time,
        }
        obj.update(self.partition_input)
        return obj


class FakeCrawler(BaseModel):
    def __init__(
        self,
        name: str,
        role: str,
        database_name: str,
        description: str,
        targets: dict[str, Any],
        schedule: str,
        classifiers: list[str],
        table_prefix: str,
        schema_change_policy: dict[str, str],
        recrawl_policy: dict[str, str],
        lineage_configuration: dict[str, str],
        configuration: str,
        crawler_security_configuration: str,
        tags: dict[str, str],
        backend: GlueBackend,
    ):
        self.name: str = name
        self.role = role
        self.database_name = database_name
        self.description = description
        self.targets = targets
        self.schedule = schedule
        self.classifiers = classifiers
        self.table_prefix = table_prefix
        self.schema_change_policy = schema_change_policy
        self.recrawl_policy = recrawl_policy
        self.lineage_configuration = lineage_configuration
        self.configuration = configuration
        self.crawler_security_configuration = crawler_security_configuration
        self.creation_time = utcnow()
        self.last_updated = self.creation_time
        self.version = 1
        self.crawl_elapsed_time = 0
        self.last_crawl_info = None
        self.arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:crawler/{self.name}"
        self.backend = backend
        self.backend.tag_resource(self.arn, tags)
        self.crawls: list[FakeCrawl] = []

    def get_name(self) -> str:
        pass

    def as_dict(self) -> dict[str, Any]:
        data = {
            "Name": self.name,
            "Role": self.role,
            "Targets": self.targets,
            "DatabaseName": self.database_name,
            "Description": self.description,
            "Classifiers": self.classifiers,
            "RecrawlPolicy": self.recrawl_policy,
            "SchemaChangePolicy": self.schema_change_policy,
            "LineageConfiguration": self.lineage_configuration,
            "State": self.status,
            "TablePrefix": self.table_prefix,
            "CrawlElapsedTime": self.crawl_elapsed_time,
            "CreationTime": self.creation_time,
            "LastUpdated": self.last_updated,
            "Version": self.version,
            "Configuration": self.configuration,
            "CrawlerSecurityConfiguration": self.crawler_security_configuration,
        }

        if self.schedule:
            data["Schedule"] = {
                "ScheduleExpression": self.schedule,
                "State": "SCHEDULED",
            }

        if self.crawls:
            last_crawl = self.crawls[-1]
            data["LastCrawl"] = {
                "LogGroup": last_crawl.log_group,
                "LogStream": last_crawl.log_stream,
                "MessagePrefix": last_crawl.message_prefix,
                "StartTime": last_crawl.start_time,
                "Status": last_crawl.status,
            }

        return data

    def start_crawler(self) -> None:
        pass

    def stop_crawler(self) -> None:
        pass

    @property
    def status(self) -> str:
        pass


class FakeCrawl(ManagedState):
    def __init__(self, crawler_name: str) -> None:
        ManagedState.__init__(
            self,
            model_name="glue::crawl",
            transitions=[("RUNNING", "COMPLETED"), ("STOPPING", "STOPPED")],
        )
        self.crawl_id = str(mock_random.uuid4())
        self.dpu_hour = 100
        self.end_time: Optional[datetime] = None
        self.log_group = "/aws-glue/crawlers"
        self.log_stream = crawler_name
        self.message_prefix = self.crawl_id
        self.start_time = utcnow()

    def as_dict(self) -> dict[str, Union[str, int, datetime]]:
        response_dict: dict[str, Union[str, int, datetime]] = {
            "CrawlId": self.crawl_id,
            "DPUHour": self.dpu_hour,
            "LogGroup": self.log_group,
            "LogStream": self.log_stream,
            "MessagePrefix": self.message_prefix,
            "StartTime": self.start_time,
        }
        if self.status:
            # "STOPPING" isn't a real status for crawl, but we need to introduce
            # a second state transition to simulate the crawler issuing an async stop
            # command to the crawl
            response_dict["State"] = (
                "RUNNING" if self.status == "STOPPING" else self.status
            )
        if self.end_time:
            response_dict["EndTime"] = self.end_time
        return response_dict

    def advance(self) -> None:
        previous_state = self.status
        ManagedState.advance(self)
        if (previous_state == "RUNNING" and self.status == "COMPLETED") or (
            previous_state == "STOPPING" and self.status == "STOPPED"
        ):
            self.end_time = utcnow()


class FakeJob:
    def __init__(
        self,
        name: str,
        role: str,
        command: str,
        description: str,
        log_uri: str,
        execution_property: dict[str, int],
        default_arguments: dict[str, str],
        non_overridable_arguments: dict[str, str],
        connections: dict[str, list[str]],
        max_retries: int,
        allocated_capacity: int,
        timeout: int,
        max_capacity: float,
        security_configuration: str,
        tags: dict[str, str],
        notification_property: dict[str, int],
        glue_version: str,
        number_of_workers: int,
        worker_type: str,
        code_gen_configuration_nodes: dict[str, Any],
        execution_class: str,
        source_control_details: dict[str, str],
        backend: GlueBackend,
    ):
        self.name = name
        self.description = description
        self.log_uri = log_uri
        self.role = role
        self.execution_property = execution_property or {}
        self.command = command
        self.default_arguments = default_arguments or {}
        self.non_overridable_arguments = non_overridable_arguments
        self.connections = connections
        self.max_retries = max_retries
        self.allocated_capacity = allocated_capacity
        self.timeout = timeout
        self.max_capacity = max_capacity
        self.security_configuration = security_configuration
        self.notification_property = notification_property
        self.glue_version = glue_version
        self.number_of_workers = number_of_workers
        self.worker_type = worker_type
        self.code_gen_configuration_nodes = code_gen_configuration_nodes
        self.execution_class = execution_class or "STANDARD"
        self.source_control_details = source_control_details
        self.created_on = utcnow()
        self.last_modified_on = utcnow()
        self.arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:job/{self.name}"
        self.backend = backend
        self.backend.tag_resource(self.arn, tags)

        self.job_runs: list[FakeJobRun] = []

    def get_name(self) -> str:
        pass

    def as_dict(self) -> dict[str, Any]:
        return {
            "Name": self.name,
            "Description": self.description,
            "LogUri": self.log_uri,
            "Role": self.role,
            "CreatedOn": self.created_on,
            "LastModifiedOn": self.last_modified_on,
            "ExecutionProperty": self.execution_property,
            "Command": self.command,
            "DefaultArguments": self.default_arguments,
            "NonOverridableArguments": self.non_overridable_arguments,
            "Connections": self.connections,
            "MaxRetries": self.max_retries,
            "AllocatedCapacity": self.allocated_capacity,
            "Timeout": self.timeout,
            "MaxCapacity": self.max_capacity,
            "WorkerType": self.worker_type,
            "NumberOfWorkers": self.number_of_workers,
            "SecurityConfiguration": self.security_configuration,
            "NotificationProperty": self.notification_property,
            "GlueVersion": self.glue_version,
            "CodeGenConfigurationNodes": self.code_gen_configuration_nodes,
            "ExecutionClass": self.execution_class,
            "SourceControlDetails": self.source_control_details,
        }

    def start_job_run(
        self,
        allocated_capacity: Optional[int],
        max_capacity: Optional[float],
        timeout: Optional[int],
        worker_type: Optional[str],
        security_configuration: Optional[str],
        number_of_workers: Optional[int],
        notification_property: Optional[dict[str, int]],
        previous_run_id: Optional[str],
        arguments: Optional[dict[str, str]],
    ) -> str:
        pass

    def get_job_run(self, run_id: str) -> "FakeJobRun":
        pass

    def get_job_runs(self) -> list["FakeJobRun"]:
        pass


class FakeJobRun(ManagedState):
    def __init__(
        self,
        job_name: str,
        job_run_id: Optional[str] = None,
        arguments: Optional[dict[str, Any]] = None,
        allocated_capacity: Optional[int] = 10,
        max_capacity: Optional[float] = 10.0,
        timeout: Optional[int] = None,
        worker_type: Optional[str] = "Standard",
        notification_property: Optional[dict[str, int]] = None,
        security_configuration: Optional[str] = None,
        number_of_workers: Optional[int] = 10,
    ):
        ManagedState.__init__(
            self,
            model_name="glue::job_run",
            transitions=[("STARTING", "RUNNING"), ("RUNNING", "SUCCEEDED")],
        )
        self.job_name = job_name
        self.job_run_id = f"jr_{mock_random.get_random_hex(64)}"
        self.previous_run_id = job_run_id
        self.arguments = arguments
        self.allocated_capacity = allocated_capacity
        self.max_capacity = max_capacity
        self.timeout = timeout
        self.worker_type = worker_type
        self.started_on = utcnow()
        self.modified_on = utcnow()
        self.completed_on = utcnow()
        self.notification_property = notification_property
        self.security_configuration = security_configuration
        self.number_of_workers = number_of_workers

    def get_name(self) -> str:
        pass

    def as_dict(self) -> dict[str, Any]:
        return_dict = {
            "Id": self.job_run_id,
            "Attempt": 0,
            "JobName": self.job_name,
            "StartedOn": self.started_on,
            "LastModifiedOn": self.modified_on,
            "CompletedOn": self.completed_on,
            "JobRunState": self.status,
            "PredecessorRuns": [],
            "ExecutionTime": 123,
            "WorkerType": self.worker_type,
            "LogGroupName": "test/log",
            "GlueVersion": "0.9",
            "AllocatedCapacity": self.allocated_capacity,
            "MaxCapacity": self.max_capacity,
            "NumberOfWorkers": self.number_of_workers,
        }
        if self.arguments:
            return_dict["Arguments"] = self.arguments
        if self.notification_property:
            return_dict["NotificationProperty"] = self.notification_property
        if self.security_configuration:
            return_dict["SecurityConfiguration"] = self.security_configuration
        if self.timeout:
            return_dict["Timeout"] = self.timeout
        if self.previous_run_id:
            return_dict["PreviousRunId"] = self.previous_run_id
        return return_dict


class FakeRegistry(BaseModel):
    def __init__(
        self,
        backend: GlueBackend,
        registry_name: str,
        description: Optional[str] = None,
        tags: Optional[dict[str, str]] = None,
    ):
        self.name = registry_name
        self.description = description
        self.tags = tags
        self.created_time = utcnow()
        self.updated_time = utcnow()
        self.status = "AVAILABLE"
        self.registry_arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:registry/{self.name}"
        self.schemas: dict[str, FakeSchema] = OrderedDict()

    def as_dict(self) -> dict[str, Any]:
        return {
            "RegistryArn": self.registry_arn,
            "RegistryName": self.name,
            "Description": self.description,
            "Tags": self.tags,
        }


class FakeSchema(BaseModel):
    def __init__(
        self,
        backend: GlueBackend,
        registry_name: str,
        schema_name: str,
        data_format: str,
        compatibility: str,
        schema_version_id: str,
        description: Optional[str] = None,
    ):
        self.registry_name = registry_name
        self.registry_arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:registry/{self.registry_name}"
        self.schema_name = schema_name
        self.schema_arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:schema/{self.registry_name}/{self.schema_name}"
        self.description = description
        self.data_format = data_format
        self.compatibility = compatibility
        self.schema_checkpoint = 1
        self.latest_schema_version = 1
        self.next_schema_version = 2
        self.schema_status = AVAILABLE_STATUS
        self.schema_version_id = schema_version_id
        self.schema_version_status = AVAILABLE_STATUS
        self.created_time = utcnow()
        self.updated_time = utcnow()
        self.schema_versions: dict[str, FakeSchemaVersion] = OrderedDict()

    def update_next_schema_version(self) -> None:
        pass

    def update_latest_schema_version(self) -> None:
        pass

    def get_next_schema_version(self) -> int:
        pass

    def as_dict(self) -> dict[str, Any]:
        return {
            "RegistryArn": self.registry_arn,
            "RegistryName": self.registry_name,
            "SchemaName": self.schema_name,
            "SchemaArn": self.schema_arn,
            "DataFormat": self.data_format,
            "Compatibility": self.compatibility,
            "SchemaCheckpoint": self.schema_checkpoint,
            "LatestSchemaVersion": self.latest_schema_version,
            "NextSchemaVersion": self.next_schema_version,
            "SchemaStatus": self.schema_status,
            "SchemaVersionId": self.schema_version_id,
            "SchemaVersionStatus": self.schema_version_status,
            "Description": self.description,
        }


class FakeSchemaVersion(BaseModel):
    def __init__(
        self,
        backend: GlueBackend,
        registry_name: str,
        schema_name: str,
        schema_definition: str,
        version_number: int,
    ):
        self.registry_name = registry_name
        self.schema_name = schema_name
        self.schema_arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:schema/{self.registry_name}/{self.schema_name}"
        self.schema_definition = schema_definition
        self.schema_version_status = AVAILABLE_STATUS
        self.version_number = version_number
        self.schema_version_id = str(mock_random.uuid4())
        self.created_time = utcnow()
        self.updated_time = utcnow()
        self.metadata: dict[str, Any] = {}

    def get_schema_version_id(self) -> str:
        pass

    def as_dict(self) -> dict[str, Any]:
        return {
            "SchemaVersionId": self.schema_version_id,
            "VersionNumber": self.version_number,
            "Status": self.schema_version_status,
        }

    def get_schema_version_as_dict(self) -> dict[str, Any]:
        # add data_format for full return dictionary of get_schema_version
        pass

    def get_schema_by_definition_as_dict(self) -> dict[str, Any]:
        # add data_format for full return dictionary of get_schema_by_definition
        pass


class FakeSession(BaseModel):
    def __init__(
        self,
        session_id: str,
        description: str,
        role: str,
        command: dict[str, str],
        timeout: int,
        idle_timeout: int,
        default_arguments: dict[str, str],
        connections: dict[str, list[str]],
        max_capacity: float,
        number_of_workers: int,
        worker_type: str,
        security_configuration: str,
        glue_version: str,
        tags: dict[str, str],
        request_origin: str,
        backend: GlueBackend,
    ):
        self.session_id = session_id
        self.description = description
        self.role = role
        self.command = command
        self.timeout = timeout
        self.idle_timeout = idle_timeout
        self.default_arguments = default_arguments
        self.connections = connections
        self.max_capacity = max_capacity
        self.number_of_workers = number_of_workers
        self.worker_type = worker_type
        self.security_configuration = security_configuration
        self.glue_version = glue_version
        self.tags = tags
        self.request_origin = request_origin
        self.creation_time = utcnow()
        self.last_updated = self.creation_time
        self.arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:session/{self.session_id}"
        self.backend = backend
        self.backend.tag_resource(self.arn, tags)
        self.state = "READY"

    def get_id(self) -> str:
        pass

    def as_dict(self) -> dict[str, Any]:
        return {
            "Id": self.session_id,
            "CreatedOn": self.creation_time,
            "Status": self.state,
            "ErrorMessage": "string",
            "Description": self.description,
            "Role": self.role,
            "Command": self.command,
            "DefaultArguments": self.default_arguments,
            "Connections": self.connections,
            "Progress": 12.3,
            "MaxCapacity": 123.0,
            "SecurityConfiguration": self.security_configuration,
            "GlueVersion": self.glue_version,
        }

    def stop_session(self) -> None:
        pass


class FakeTrigger(BaseModel):
    def __init__(
        self,
        backend: GlueBackend,
        name: str,
        workflow_name: str,
        trigger_type: str,  # to avoid any issues with built-in function type()
        schedule: str,
        predicate: Optional[Predicate],
        actions: list[Action],
        description: str,
        start_on_creation: bool,
        tags: dict[str, str],
        event_batching_condition: dict[str, Any],
    ):
        self.name = name
        self.workflow_name = workflow_name
        self.trigger_type = trigger_type
        self.schedule = schedule
        self.predicate = predicate
        self.actions = actions
        self.description = description
        if start_on_creation:
            self.state = "ACTIVATED"
        else:
            self.state = "CREATED"
        self.event_batching_condition = event_batching_condition
        self.arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:trigger/{self.name}"
        self.backend = backend
        self.backend.tag_resource(self.arn, tags)

    def get_name(self) -> str:
        pass

    def start_trigger(self) -> None:
        pass

    def stop_trigger(self) -> None:
        pass

    def as_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "Name": self.name,
            "Type": self.trigger_type,
            "Actions": [action.as_dict() for action in self.actions],
            "State": self.state,
        }

        if self.workflow_name:
            data["WorkflowName"] = self.workflow_name

        if self.trigger_type == "SCHEDULED":
            data["Schedule"] = self.schedule

        if self.predicate:
            data["Predicate"] = self.predicate.as_dict()

        if self.description:
            data["Description"] = self.description

        if self.event_batching_condition:
            data["EventBatchingCondition"] = self.event_batching_condition

        return data


class FakeConnection(BaseModel):
    def __init__(
        self,
        backend: GlueBackend,
        catalog_id: str,
        connection_input: dict[str, Any],
        tags: dict[str, str],
    ) -> None:
        self.catalog_id = catalog_id
        self.connection_input = connection_input
        self.created_time = utcnow()
        self.updated_time = utcnow()
        self.arn = f"arn:{get_partition(backend.region_name)}:glue:{backend.region_name}:{backend.account_id}:connection/{self.connection_input['Name']}"
        self.backend = backend
        self.backend.tag_resource(self.arn, tags)
        self.status = "READY"
        self.name = self.connection_input.get("Name")
        self.description = self.connection_input.get("Description")
        self.connection_properties = self.connection_input.get(
            "ConnectionProperties", {}
        )
        self.spark_properties = self.connection_input.get("SparkProperties", {})
        self.athena_properties = self.connection_input.get("AthenaProperties", {})
        self.python_properties = self.connection_input.get("PythonProperties", {})

    def as_dict(self) -> dict[str, Any]:
        return {
            "Name": self.name,
            "Description": self.description,
            "Connection": self.connection_input,
            "ConnectionProperties": self.connection_properties,
            "AthenaProperties": self.athena_properties,
            "SparkProperties": self.spark_properties,
            "PythonProperties": self.python_properties,
            "CreationTime": self.created_time,
            "LastUpdatedTime": self.updated_time,
            "CatalogId": self.catalog_id,
            "Status": self.status,
            "PhysicalConnectionRequirements": self.connection_input.get(
                "PhysicalConnectionRequirements"
            ),
        }


class FakeWorkflowRun:
    def __init__(
        self,
        workflow_name: str,
        previous_run_id: Optional[str] = None,
        properties: Optional[dict[str, str]] = None,
    ) -> None:
        self.workflow_name = workflow_name
        self.run_id = f"wr_{mock_random.get_random_hex(64)}"
        self.previous_run_id = previous_run_id
        self.properties = properties or {}
        self.status = "RUNNING"
        self.started_on = utcnow()
        self.completed_on: Optional[datetime] = None

    def as_dict(self) -> dict[str, Union[str, datetime, dict[str, str]]]:
        return_dict: dict[str, Union[str, datetime, dict[str, str]]] = {
            "Name": self.workflow_name,
            "WorkflowRunId": self.run_id,
            "StartedOn": self.started_on,
            "Status": self.status,
        }
        if self.completed_on:
            return_dict["CompletedOn"] = self.completed_on
        if self.previous_run_id:
            return_dict["PreviousRunId"] = self.previous_run_id
        if self.properties:
            return_dict["WorkflowRunProperties"] = self.properties
        return return_dict


class FakeWorkflow:
    def __init__(
        self,
        name: str,
        default_run_properties: Optional[dict[str, str]],
        description: Optional[str],
        max_concurrent_runs: Optional[int],
        tags: Optional[dict[str, str]],
    ) -> None:
        self.name = name
        self.default_run_properties = default_run_properties
        self.description = description
        self.max_concurrent_runs = max_concurrent_runs
        self.tags = tags
        self.created_on = utcnow()
        self.last_modified_on = utcnow()
        self.runs: OrderedDict[str, FakeWorkflowRun] = OrderedDict()

    def as_dict(self) -> dict[str, Any]:
        return_dict: dict[str, Any] = {
            "CreatedOn": self.created_on,
            "LastModifiedOn": self.last_modified_on,
            "Name": self.name,
        }
        if self.default_run_properties:
            return_dict["DefaultRunProperties"] = self.default_run_properties
        if self.description:
            return_dict["Description"] = self.description
        if self.max_concurrent_runs:
            return_dict["MaxConcurrentRuns"] = self.max_concurrent_runs
        if self.runs:
            return_dict["LastRun"] = self.runs[next(reversed(self.runs))].as_dict()
        return return_dict

    def start_run(self, properties: Optional[dict[str, str]]) -> str:
        pass

    def get_run(self, run_id: str) -> FakeWorkflowRun:
        pass

    def stop_run(self, run_id: str) -> None:
        pass


glue_backends = BackendDict(GlueBackend, "glue")
