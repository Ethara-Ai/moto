from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import KinesisBackend, kinesis_backends


class KinesisResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="kinesis")

    @property
    def kinesis_backend(self) -> KinesisBackend:
        pass

    def create_stream(self) -> ActionResult:
        stream_name = self._get_param("StreamName")
        shard_count = self._get_param("ShardCount")
        stream_mode = self._get_param("StreamModeDetails")
        self.kinesis_backend.create_stream(
            stream_name, shard_count, stream_mode=stream_mode
        )
        return EmptyResult()

    def describe_stream(self) -> ActionResult:
        stream_name = self._get_param("StreamName")
        stream_arn = self._get_param("StreamARN")
        limit = self._get_param("Limit")
        stream = self.kinesis_backend.describe_stream(stream_arn, stream_name)
        return ActionResult(stream.to_json(shard_limit=limit))

    def describe_stream_summary(self) -> ActionResult:
        pass

    def list_streams(self) -> ActionResult:
        streams = self.kinesis_backend.list_streams()
        stream_names = [stream.stream_name for stream in streams]
        max_streams = self._get_param("Limit", 10)
        try:
            token = self._get_param("ExclusiveStartStreamName")
        except ValueError:
            token = self._get_param("ExclusiveStartStreamName")
        if token:
            start = stream_names.index(token) + 1
        else:
            start = 0
        streams_resp = stream_names[start : start + max_streams]
        has_more_streams = False
        if start + max_streams < len(stream_names):
            has_more_streams = True

        return ActionResult(
            {
                "HasMoreStreams": has_more_streams,
                "StreamNames": streams_resp,
                "StreamSummaries": [
                    stream.to_json_summary()["StreamDescriptionSummary"]
                    for stream in streams
                ],
            }
        )

    def delete_stream(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        self.kinesis_backend.delete_stream(stream_arn, stream_name)
        return EmptyResult()

    def get_shard_iterator(self) -> ActionResult:
        pass

    def get_records(self) -> ActionResult:
        pass

    def put_record(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        partition_key = self._get_param("PartitionKey")
        explicit_hash_key = self._get_param("ExplicitHashKey")
        data = self._get_param("Data")

        sequence_number, shard_id = self.kinesis_backend.put_record(
            stream_arn,
            stream_name,
            partition_key,
            explicit_hash_key,
            data,
        )

        return ActionResult({"SequenceNumber": sequence_number, "ShardId": shard_id})

    def put_records(self) -> ActionResult:
        pass

    def split_shard(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        shard_to_split = self._get_param("ShardToSplit")
        new_starting_hash_key = self._get_param("NewStartingHashKey")
        self.kinesis_backend.split_shard(
            stream_arn, stream_name, shard_to_split, new_starting_hash_key
        )
        return EmptyResult()

    def merge_shards(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        shard_to_merge = self._get_param("ShardToMerge")
        adjacent_shard_to_merge = self._get_param("AdjacentShardToMerge")
        self.kinesis_backend.merge_shards(
            stream_arn, stream_name, shard_to_merge, adjacent_shard_to_merge
        )
        return EmptyResult()

    def list_shards(self) -> ActionResult:
        pass

    def update_shard_count(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        target_shard_count = self._get_param("TargetShardCount")
        current_shard_count = self.kinesis_backend.update_shard_count(
            stream_arn=stream_arn,
            stream_name=stream_name,
            target_shard_count=target_shard_count,
        )
        return ActionResult(
            {
                "StreamName": stream_name,
                "CurrentShardCount": current_shard_count,
                "TargetShardCount": target_shard_count,
            }
        )

    def increase_stream_retention_period(self) -> ActionResult:
        pass

    def decrease_stream_retention_period(self) -> ActionResult:
        pass

    def add_tags_to_stream(self) -> ActionResult:
        stream_arn = self._get_param("StreamARN")
        stream_name = self._get_param("StreamName")
        tags = self._get_param("Tags")
        self.kinesis_backend.add_tags_to_stream(stream_arn, stream_name, tags)
        return EmptyResult()

    def list_tags_for_stream(self) -> ActionResult:
        pass

    def remove_tags_from_stream(self) -> ActionResult:
        pass

    def enable_enhanced_monitoring(self) -> ActionResult:
        pass

    def disable_enhanced_monitoring(self) -> ActionResult:
        pass

    def list_stream_consumers(self) -> ActionResult:
        pass

    def register_stream_consumer(self) -> ActionResult:
        pass

    def describe_stream_consumer(self) -> ActionResult:
        pass

    def deregister_stream_consumer(self) -> ActionResult:
        pass

    def start_stream_encryption(self) -> ActionResult:
        pass

    def stop_stream_encryption(self) -> ActionResult:
        pass

    def update_stream_mode(self) -> ActionResult:
        pass

    def put_resource_policy(self) -> ActionResult:
        resource_arn = self._get_param("ResourceARN")
        policy = self._get_param("Policy")
        self.kinesis_backend.put_resource_policy(
            resource_arn=resource_arn,
            policy_doc=policy,
        )
        return EmptyResult()

    def get_resource_policy(self) -> ActionResult:
        resource_arn = self._get_param("ResourceARN")
        policy = self.kinesis_backend.get_resource_policy(resource_arn=resource_arn)
        return ActionResult({"Policy": policy})

    def delete_resource_policy(self) -> ActionResult:
        resource_arn = self._get_param("ResourceARN")
        self.kinesis_backend.delete_resource_policy(
            resource_arn=resource_arn,
        )
        return EmptyResult()

    def describe_limits(self) -> ActionResult:
        pass
