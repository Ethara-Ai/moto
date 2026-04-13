import copy
import re
from collections import OrderedDict
from typing import Any, Optional, Union

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.exceptions import JsonRESTError
from moto.core.utils import unix_time
from moto.dynamodb.comparisons import (
    create_condition_expression_parser,
    get_expected,
    get_filter_expression,
)
from moto.dynamodb.exceptions import (
    BackupNotFoundException,
    ConditionalCheckFailed,
    DeletionProtectedException,
    ItemSizeTooLarge,
    ItemSizeToUpdateTooLarge,
    MockValidationException,
    MultipleTransactionsException,
    PointInTimeRecoveryUnavailable,
    PolicyNotFoundException,
    ResourceInUseException,
    ResourceNotFoundException,
    SourceTableNotFoundException,
    StreamAlreadyEnabledException,
    TableAlreadyExistsException,
    TableNotFoundException,
    TooManyTransactionsException,
    TransactionCanceledException,
    TransactWriteSingleOpException,
)
from moto.dynamodb.models.dynamo_type import DynamoType, Item
from moto.dynamodb.models.table import (
    Backup,
    GlobalSecondaryIndex,
    ResourcePolicy,
    RestoredPITTable,
    RestoredTable,
    Table,
)
from moto.dynamodb.models.table_export import TableExport
from moto.dynamodb.models.table_import import TableImport
from moto.dynamodb.parsing import partiql
from moto.dynamodb.parsing.executors import UpdateExpressionExecutor
from moto.dynamodb.parsing.expressions import UpdateExpressionParser  # type: ignore
from moto.dynamodb.parsing.validators import UpdateExpressionValidator


class DynamoDBBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.tables: dict[str, Table] = OrderedDict()
        self.backups: dict[str, Backup] = OrderedDict()
        self.table_imports: dict[str, TableImport] = {}
        self.table_exports: dict[str, TableExport] = {}
        self.resource_policies: dict[str, ResourcePolicy] = {}

    @staticmethod
    def default_vpc_endpoint_service(
        service_region: str, zones: list[str]
    ) -> list[dict[str, str]]:
        """Default VPC endpoint service."""
        pass

    def create_table(
        self,
        name: str,
        schema: list[dict[str, str]],
        throughput: Optional[dict[str, int]],
        attr: list[dict[str, str]],
        global_indexes: Optional[list[dict[str, Any]]],
        indexes: Optional[list[dict[str, Any]]],
        streams: Optional[dict[str, Any]],
        billing_mode: str,
        sse_specification: Optional[dict[str, Any]],
        tags: list[dict[str, str]],
        deletion_protection_enabled: Optional[bool],
        warm_throughput: Optional[dict[str, Any]],
    ) -> Table:
        if name in self.tables:
            raise ResourceInUseException(f"Table already exists: {name}")
        table = Table(
            name,
            account_id=self.account_id,
            region=self.region_name,
            schema=schema,
            throughput=throughput,
            attr=attr,
            global_indexes=global_indexes,
            indexes=indexes,
            streams=streams,
            billing_mode=billing_mode,
            sse_specification=sse_specification,
            tags=tags,
            deletion_protection_enabled=deletion_protection_enabled,
            warm_throughput=warm_throughput,
        )
        self.tables[name] = table
        return table

    def delete_table(self, name: str) -> Table:
        table_for_deletion = self.get_table(name)
        if isinstance(table_for_deletion, Table):
            if table_for_deletion.deletion_protection_enabled:
                raise DeletionProtectedException(name)
        return self.tables.pop(table_for_deletion.name)

    def describe_endpoints(self) -> list[dict[str, Union[int, str]]]:
        pass

    def tag_resource(self, table_arn: str, tags: list[dict[str, str]]) -> None:
        for table in self.tables:
            if self.tables[table].table_arn == table_arn:
                self.tables[table].tags.extend(tags)

    def untag_resource(self, table_arn: str, tag_keys: list[str]) -> None:
        pass

    def list_tags_of_resource(self, table_arn: str) -> list[dict[str, str]]:
        for table in self.tables:
            if self.tables[table].table_arn == table_arn:
                return self.tables[table].tags
        raise ResourceNotFoundException

    def list_tables(
        self, limit: int, exclusive_start_table_name: str
    ) -> tuple[list[str], Optional[str]]:
        pass

    def describe_table(self, name: str) -> dict[str, Any]:
        # Error message is slightly different for this operation
        pass

    def update_table(
        self,
        name: str,
        attr_definitions: list[dict[str, str]],
        global_index: list[dict[str, Any]],
        throughput: dict[str, Any],
        billing_mode: str,
        stream_spec: dict[str, Any],
        deletion_protection_enabled: Optional[bool],
        warm_throughput: Optional[dict[str, Any]],
    ) -> Table:
        pass

    def update_table_streams(
        self, table: Table, stream_specification: dict[str, Any]
    ) -> None:
        pass

    def update_table_global_indexes(
        self, table: Table, global_index_updates: list[dict[str, Any]]
    ) -> None:
        pass

    def put_item(
        self,
        table_name: str,
        item_attrs: dict[str, Any],
        expected: Optional[dict[str, Any]] = None,
        condition_expression: Optional[str] = None,
        expression_attribute_names: Optional[dict[str, Any]] = None,
        expression_attribute_values: Optional[dict[str, Any]] = None,
        overwrite: bool = False,
        return_values_on_condition_check_failure: Optional[str] = None,
    ) -> Item:
        table = self.get_table(table_name)
        return table.put_item(
            item_attrs,
            expected,
            condition_expression,
            expression_attribute_names,
            expression_attribute_values,
            overwrite,
            return_values_on_condition_check_failure,
        )

    def get_table_keys_name(
        self, table_name: str, keys: dict[str, Any]
    ) -> tuple[Optional[str], Optional[str]]:
        """
        Given a set of keys, extracts the key and range key
        """
        pass

    def get_keys_value(
        self, table: Table, keys: dict[str, Any]
    ) -> tuple[DynamoType, Optional[DynamoType]]:
        if table.hash_key_attr not in keys or (
            table.has_range_key and table.range_key_attr not in keys
        ):
            # "Table has a range key, but no range key was passed into get_item"
            raise MockValidationException("Validation Exception")
        hash_key = DynamoType(keys[table.hash_key_attr])
        range_key = (
            DynamoType(keys[table.range_key_attr]) if table.range_key_attr else None
        )
        return hash_key, range_key

    def get_schema(
        self, table_name: str, index_name: Optional[str]
    ) -> list[dict[str, Any]]:
        pass

    def get_table(self, table_name: str) -> Table:
        # Find table by name
        if table := self.tables.get(table_name):
            return table
        # Find table by ARN
        # List of tables might change during this operation, so we have to be defensive about this
        table_names = list(self.tables.keys())
        for name in table_names:
            if (table := self.tables.get(name)) and table.table_arn == table_name:
                return table
        raise ResourceNotFoundException()

    def get_item(
        self,
        table_name: str,
        keys: dict[str, Any],
        projection_expressions: Optional[list[list[str]]] = None,
    ) -> Optional[Item]:
        table = self.get_table(table_name)
        hash_key, range_key = self.get_keys_value(table, keys)
        return table.get_item(hash_key, range_key, projection_expressions)

    def query(
        self,
        table_name: str,
        hash_key_dict: Optional[dict[str, Any]],
        range_comparison: Optional[str],
        range_value_dicts: list[dict[str, Any]],
        limit: int,
        exclusive_start_key: dict[str, Any],
        scan_index_forward: bool,
        projection_expressions: Optional[list[list[str]]],
        index_name: Optional[str] = None,
        consistent_read: bool = False,
        expr_names: Optional[dict[str, str]] = None,
        expr_values: Optional[dict[str, dict[str, str]]] = None,
        filter_expression: Optional[str] = None,
        hash_key_conditions: Optional[list[tuple[str, dict[str, Any]]]] = None,
        range_key_conditions: Optional[
            list[tuple[str, str, list[dict[str, Any]]]]
        ] = None,
        **filter_kwargs: Any,
    ) -> tuple[list[Item], int, Optional[dict[str, Any]]]:
        pass

    def scan(
        self,
        table_name: str,
        filters: dict[str, Any],
        limit: int,
        exclusive_start_key: dict[str, Any],
        filter_expression: Optional[str],
        expr_names: dict[str, Any],
        expr_values: dict[str, Any],
        index_name: str,
        consistent_read: bool,
        projection_expression: Optional[list[list[str]]],
        segments: Union[tuple[None, None], tuple[int, int]],
    ) -> tuple[list[Item], int, Optional[dict[str, Any]]]:
        pass

    def update_item(
        self,
        table_name: str,
        key: dict[str, dict[str, Any]],
        update_expression: str,
        expression_attribute_names: dict[str, Any],
        expression_attribute_values: dict[str, Any],
        attribute_updates: Optional[dict[str, Any]] = None,
        expected: Optional[dict[str, Any]] = None,
        condition_expression: Optional[str] = None,
        return_values_on_condition_check_failure: Optional[str] = None,
    ) -> Item:
        table = self.get_table(table_name)

        # Support spaces between operators in an update expression
        # E.g. `a = b + c` -> `a=b+c`
        if update_expression:
            # Parse expression to get validation errors
            update_expression_ast = UpdateExpressionParser.make(update_expression)
            update_expression = re.sub(r"\s*([=\+-])\s*", "\\1", update_expression)

        if all([table.hash_key_attr in key, table.range_key_attr in key]):
            # Covers cases where table has hash and range keys, ``key`` param
            # will be a dict
            hash_value = DynamoType(key[table.hash_key_attr])
            range_value = DynamoType(key[table.range_key_attr])  # type: ignore[index]
        elif table.hash_key_attr in key:
            # Covers tables that have a range key where ``key`` param is a dict
            hash_value = DynamoType(key[table.hash_key_attr])
            range_value = None
        else:
            # Covers other cases
            hash_value = DynamoType(key)
            range_value = None

        item = table.get_item(hash_value, range_value)
        orig_item = copy.deepcopy(item)

        if not expected:
            expected = {}

        if not get_expected(expected).expr(item):
            raise ConditionalCheckFailed
        condition_expression_parser = create_condition_expression_parser(
            condition_expression,
            expression_attribute_names,
            expression_attribute_values,
        )
        condition_op = condition_expression_parser.parse()
        if not condition_op.expr(item):
            if (
                return_values_on_condition_check_failure == "ALL_OLD"
                and item is not None
            ):
                raise ConditionalCheckFailed(item=item.to_json()["Attributes"])
            else:
                raise ConditionalCheckFailed

        # Update does not fail on new items, so create one
        if item is None:
            if update_expression:
                # Validate AST before creating anything
                item = Item(hash_value, range_value, attrs={})
                UpdateExpressionValidator(
                    update_expression_ast,
                    expression_attribute_names=expression_attribute_names,
                    expression_attribute_values=expression_attribute_values,
                    item=item,
                    table=table,
                ).validate()
            data: dict[str, Any] = {
                table.hash_key_attr: {hash_value.type: hash_value.value}
            }
            if range_value:
                data.update(
                    {table.range_key_attr: {range_value.type: range_value.value}}  # type: ignore[dict-item]
                )

            table.put_item(data)
            item = table.get_item(hash_value, range_value)

        if attribute_updates:
            item.validate_no_empty_key_values(attribute_updates, table.attribute_keys)  # type: ignore[union-attr]

        if update_expression:
            # Validate the UpdateExpression itself has all information
            validator = UpdateExpressionValidator(
                update_expression_ast,
                expression_attribute_names=expression_attribute_names,
                expression_attribute_values=expression_attribute_values,
                item=item,  # type: ignore[arg-type]
                table=table,
            )
            validated_ast = validator.validate()
            validated_ast.normalize()
            try:
                UpdateExpressionExecutor(
                    validated_ast,
                    item,  # type: ignore[arg-type]
                    expression_attribute_names,
                ).execute()
            except ItemSizeTooLarge:
                raise ItemSizeToUpdateTooLarge()

        else:
            item.update_with_attribute_updates(attribute_updates)  # type: ignore
        if table.stream_shard is not None:
            table.stream_shard.add(orig_item, item)
        return item  # type: ignore[return-value]

    def delete_item(
        self,
        table_name: str,
        key: dict[str, Any],
        expression_attribute_names: Optional[dict[str, Any]] = None,
        expression_attribute_values: Optional[dict[str, Any]] = None,
        condition_expression: Optional[str] = None,
        return_values_on_condition_check_failure: Optional[str] = None,
    ) -> Optional[Item]:
        pass

    def update_time_to_live(self, table_name: str, ttl_spec: dict[str, Any]) -> None:
        pass

    def describe_time_to_live(self, table_name: str) -> dict[str, Any]:
        pass

    def transact_write_items(self, transact_items: list[dict[str, Any]]) -> None:
        pass

    def describe_continuous_backups(self, table_name: str) -> dict[str, Any]:
        pass

    def update_continuous_backups(
        self, table_name: str, point_in_time_spec: dict[str, Any]
    ) -> dict[str, Any]:
        pass

    def get_backup(self, backup_arn: str) -> Backup:
        pass

    def list_backups(self, table_name: str) -> list[Backup]:
        pass

    def create_backup(self, table_name: str, backup_name: str) -> Backup:
        pass

    def delete_backup(self, backup_arn: str) -> Backup:
        pass

    def describe_backup(self, backup_arn: str) -> Backup:
        pass

    def restore_table_from_backup(
        self, target_table_name: str, backup_arn: str
    ) -> RestoredTable:
        pass

    def restore_table_to_point_in_time(
        self, target_table_name: str, source_table_name: str
    ) -> RestoredPITTable:
        """
        Currently this only accepts the source and target table elements, and will
        copy all items from the source without respect to other arguments.
        """
        pass

    ######################
    # LIST of methods where the logic completely resides in responses.py
    # Duplicated here so that the implementation coverage script is aware
    # TODO: Move logic here
    ######################

    def batch_get_item(self) -> None:
        pass

    def batch_write_item(self) -> None:
        pass

    def transact_get_items(self) -> None:
        pass

    def execute_statement(
        self, statement: str, parameters: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """
        Pagination is not yet implemented.

        Parsing is highly experimental - please raise an issue if you find any bugs.
        """
        pass

    def execute_transaction(
        self, statements: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """
        Please see the documentation for `execute_statement` to see the limitations of what is supported.
        """
        pass

    def batch_execute_statement(
        self, statements: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """
        Please see the documentation for `execute_statement` to see the limitations of what is supported.
        """
        pass

    def import_table(
        self,
        s3_source: dict[str, str],
        input_format: Optional[str],
        compression_type: Optional[str],
        table_name: str,
        billing_mode: str,
        throughput: Optional[dict[str, int]],
        key_schema: list[dict[str, str]],
        global_indexes: Optional[list[dict[str, Any]]],
        attrs: list[dict[str, str]],
    ) -> TableImport:
        """
        Only InputFormat=DYNAMODB_JSON is supported so far.
        InputCompressionType=ZSTD is not supported.
        Other parameters that are not supported: InputFormatOptions, CloudWatchLogGroupArn
        """
        pass

    def describe_import(self, import_arn: str) -> TableImport:
        pass

    def export_table(
        self,
        s3_bucket: str,
        s3_prefix: str,
        table_arn: str,
        export_format: str,
        export_type: str,
        s3_bucket_owner: str,
    ) -> TableExport:
        """Only ExportFormat=DYNAMODB_JSON is supported so far.
        Only exports one file following DYNAMODB_JSON format to the s3 location. Other files aren't created.
        Incremental export is also not supported.
        """
        pass

    def describe_export(self, export_arn: str) -> TableExport:
        pass

    def list_exports(self, table_arn: str) -> list[TableExport]:
        pass

    def put_resource_policy(
        self, resource_arn: str, policy_doc: str, expected_revision_id: Optional[str]
    ) -> ResourcePolicy:
        table_name = resource_arn.split("/")[-1]
        if table_name not in self.tables:
            raise ResourceNotFoundException(table_name=table_name)
        if current_policy := self.resource_policies.get(resource_arn):
            if expected_revision_id == "NO_POLICY":
                raise PolicyNotFoundException(
                    f"Resource-based policy not found for the provided ResourceArn: Requested policy update expecting none to be present for table {table_name}, but a policy exists with revision id {current_policy.revision_id}."
                )
            if (
                expected_revision_id
                and current_policy.revision_id != expected_revision_id
            ):
                raise PolicyNotFoundException(
                    f"Resource-based policy not found for the provided ResourceArn: Requested update for policy with revision id {expected_revision_id}, but the policy associated to target table {table_name} has revision id {current_policy.revision_id}."
                )
            if current_policy.policy_doc == policy_doc:
                return current_policy
        policy = ResourcePolicy(
            resource_arn=resource_arn,
            policy_doc=policy_doc,
        )
        self.resource_policies[resource_arn] = policy
        return policy

    def get_resource_policy(self, resource_arn: str) -> ResourcePolicy:
        table_name = resource_arn.split("/")[-1]
        if table_name not in self.tables:
            raise ResourceNotFoundException(table_name=table_name)
        if resource_arn not in self.resource_policies:
            raise PolicyNotFoundException(
                f"Resource-based policy not found for the provided ResourceArn: {resource_arn}"
            )
        return self.resource_policies[resource_arn]

    def delete_resource_policy(
        self, resource_arn: str, expected_revision_id: Optional[str]
    ) -> None:
        table_name = resource_arn.split("/")[-1]
        if table_name not in self.tables or not (
            policy := self.resource_policies.get(resource_arn)
        ):
            raise ResourceNotFoundException(table_name=table_name)
        if expected_revision_id and policy.revision_id != expected_revision_id:
            raise PolicyNotFoundException(
                f"Resource-based policy not found for the provided ResourceArn: Requested update for policy with revision id {expected_revision_id}, but the policy associated to target table {table_name} has revision id {policy.revision_id}."
            )
        self.resource_policies.pop(resource_arn)


dynamodb_backends = BackendDict(DynamoDBBackend, "dynamodb")
