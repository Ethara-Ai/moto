from moto.core.responses import ActionResult, BaseResponse

from .models import DynamoDBStreamsBackend, dynamodbstreams_backends


class DynamoDBStreamsHandler(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="dynamodbstreams")

    @property
    def backend(self) -> DynamoDBStreamsBackend:
        return dynamodbstreams_backends[self.current_account][self.region]

    def describe_stream(self) -> ActionResult:
        arn = self._get_param("StreamArn")
        stream = self.backend.describe_stream(arn)
        return ActionResult({"StreamDescription": stream})

    def list_streams(self) -> ActionResult:
        table_name = self._get_param("TableName")
        streams = self.backend.list_streams(table_name)
        return ActionResult({"Streams": streams})

    def get_shard_iterator(self) -> ActionResult:
        pass

    def get_records(self) -> ActionResult:
        pass
