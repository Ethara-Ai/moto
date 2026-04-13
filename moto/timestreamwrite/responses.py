import json

from moto.core.responses import BaseResponse
from moto.timestreamquery.models import TimestreamQueryBackend, timestreamquery_backends

from .models import TimestreamWriteBackend, timestreamwrite_backends


class TimestreamWriteResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="timestream-write")

    @property
    def timestreamquery_backend(self) -> TimestreamQueryBackend:
        pass

    @property
    def timestreamwrite_backend(self) -> TimestreamWriteBackend:
        """Return backend instance specific for this region."""
        pass

    def create_database(self) -> str:
        pass

    def delete_database(self) -> str:
        pass

    def describe_database(self) -> str:
        database_name = self._get_param("DatabaseName")
        database = self.timestreamwrite_backend.describe_database(
            database_name=database_name
        )
        return json.dumps({"Database": database.description()})

    def update_database(self) -> str:
        pass

    def list_databases(self) -> str:
        pass

    def create_table(self) -> str:
        database_name = self._get_param("DatabaseName")
        table_name = self._get_param("TableName")
        retention_properties = self._get_param("RetentionProperties")
        tags = self._get_param("Tags")
        magnetic_store_write_properties = self._get_param(
            "MagneticStoreWriteProperties"
        )
        schema = self._get_param("Schema")
        table = self.timestreamwrite_backend.create_table(
            database_name,
            table_name,
            retention_properties,
            tags,
            magnetic_store_write_properties,
            schema=schema,
        )
        return json.dumps({"Table": table.description()})

    def delete_table(self) -> str:
        database_name = self._get_param("DatabaseName")
        table_name = self._get_param("TableName")
        self.timestreamwrite_backend.delete_table(database_name, table_name)
        return "{}"

    def describe_table(self) -> str:
        pass

    def list_tables(self) -> str:
        pass

    def update_table(self) -> str:
        pass

    def write_records(self) -> str:
        pass

    def describe_endpoints(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = self._get_param("ResourceARN")
        tags = self.timestreamwrite_backend.list_tags_for_resource(resource_arn)
        return json.dumps(tags)

    def tag_resource(self) -> str:
        resource_arn = self._get_param("ResourceARN")
        tags = self._get_param("Tags")
        self.timestreamwrite_backend.tag_resource(resource_arn, tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    # AWS uses the same path/headers for TimestreamWrite and TimestreamQuery
    # The only difference is the host, but we don't have access to that in ServerMode
    # Keep the `Query`-responses here
    # So we don't have to jump through all kinds of hoops to explain the difference between Query and Write to MotoServer

    def create_scheduled_query(self) -> str:
        pass

    def delete_scheduled_query(self) -> str:
        pass

    def update_scheduled_query(self) -> str:
        pass

    def query(self) -> str:
        pass

    def describe_scheduled_query(self) -> str:
        pass
