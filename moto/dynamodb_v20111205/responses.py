import json
from typing import Any, Optional, Union

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse
from moto.core.utils import camelcase_to_underscores

from .models import DynamoDBBackend, dynamo_json_dump, dynamodb_backends


class DynamoHandler(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="dynamodb")

    def get_endpoint_name(self, headers: dict[str, str]) -> Optional[str]:  # type: ignore[return]
        """Parses request headers and extracts part od the X-Amz-Target
        that corresponds to a method of DynamoHandler

        ie: X-Amz-Target: DynamoDB_20111205.ListTables -> ListTables
        """
        pass

    def error(self, type_: str, status: int = 400) -> TYPE_RESPONSE:
        return status, self.response_headers, dynamo_json_dump({"__type": type_})

    def call_action(self) -> TYPE_RESPONSE:
        pass

    @property
    def backend(self) -> DynamoDBBackend:
        return dynamodb_backends[self.current_account][self.partition]

    def list_tables(self) -> str:
        pass

    def create_table(self) -> str:
        body = self.body
        name = body["TableName"]

        key_schema = body["KeySchema"]
        hash_key = key_schema["HashKeyElement"]
        hash_key_attr = hash_key["AttributeName"]
        hash_key_type = hash_key["AttributeType"]

        range_key = key_schema.get("RangeKeyElement", {})
        range_key_attr = range_key.get("AttributeName")
        range_key_type = range_key.get("AttributeType")

        throughput = body["ProvisionedThroughput"]
        read_units = throughput["ReadCapacityUnits"]
        write_units = throughput["WriteCapacityUnits"]

        table = self.backend.create_table(
            name,
            hash_key_attr=hash_key_attr,
            hash_key_type=hash_key_type,
            range_key_attr=range_key_attr,
            range_key_type=range_key_type,
            read_capacity=int(read_units),
            write_capacity=int(write_units),
        )
        return dynamo_json_dump(table.describe)

    def delete_table(self) -> Union[str, TYPE_RESPONSE]:
        name = self.body["TableName"]
        table = self.backend.delete_table(name)
        if table:
            return dynamo_json_dump(table.describe)
        else:
            er = "com.amazonaws.dynamodb.v20111205#ResourceNotFoundException"
            return self.error(er)

    def update_table(self) -> str:
        pass

    def describe_table(self) -> Union[TYPE_RESPONSE, str]:
        pass

    def put_item(self) -> Union[TYPE_RESPONSE, str]:
        name = self.body["TableName"]
        item = self.body["Item"]
        result = self.backend.put_item(name, item)
        if result:
            item_dict = result.to_json()
            item_dict["ConsumedCapacityUnits"] = 1
            return dynamo_json_dump(item_dict)
        else:
            er = "com.amazonaws.dynamodb.v20111205#ResourceNotFoundException"
            return self.error(er)

    def batch_write_item(self) -> str:
        pass

    def get_item(self) -> Union[TYPE_RESPONSE, str]:
        name = self.body["TableName"]
        key = self.body["Key"]
        hash_key = key["HashKeyElement"]
        range_key = key.get("RangeKeyElement")
        attrs_to_get = self.body.get("AttributesToGet")
        try:
            item = self.backend.get_item(name, hash_key, range_key)
        except ValueError:
            er = "com.amazon.coral.validate#ValidationException"
            return self.error(er, status=400)
        if item:
            item_dict = item.describe_attrs(attrs_to_get)
            item_dict["ConsumedCapacityUnits"] = 0.5
            return dynamo_json_dump(item_dict)
        else:
            # Item not found
            er = "com.amazonaws.dynamodb.v20111205#ResourceNotFoundException"
            return self.error(er, status=404)

    def batch_get_item(self) -> str:
        pass

    def query(self) -> Union[TYPE_RESPONSE, str]:
        pass

    def scan(self) -> Union[TYPE_RESPONSE, str]:
        pass

    def delete_item(self) -> Union[TYPE_RESPONSE, str]:
        pass

    def update_item(self) -> Union[TYPE_RESPONSE, str]:
        name = self.body["TableName"]
        key = self.body["Key"]
        hash_key = key["HashKeyElement"]
        range_key = key.get("RangeKeyElement")
        updates = self.body["AttributeUpdates"]

        item = self.backend.update_item(name, hash_key, range_key, updates)

        if item:
            item_dict = item.to_json()
            item_dict["ConsumedCapacityUnits"] = 0.5

            return dynamo_json_dump(item_dict)
        else:
            er = "com.amazonaws.dynamodb.v20111205#ResourceNotFoundException"
            return self.error(er)
