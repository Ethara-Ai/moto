import json
import re
from collections.abc import Callable
from typing import Any, Optional

from moto.core.responses import BaseResponse

from .exceptions import InvalidParameterException
from .models import LogsBackend, logs_backends

# See http://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/Welcome.html


REGEX_LOG_GROUP_NAME = r"[-._\/#A-Za-z0-9]+"


def validate_param(
    param_name: str,
    param_value: str,
    constraint: str,
    constraint_expression: Callable[[str], bool],
    pattern: Optional[str] = None,
) -> None:
    pass


class LogsResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="logs")

    @property
    def logs_backend(self) -> LogsBackend:
        pass

    def _get_validated_param(
        self,
        param: str,
        constraint: str,
        constraint_expression: Callable[[str], bool],
        pattern: Optional[str] = None,
    ) -> Any:
        pass

    def put_metric_filter(self) -> str:
        pass

    def describe_metric_filters(self) -> str:
        pass

    def delete_metric_filter(self) -> str:
        pass

    def create_log_group(self) -> str:
        log_group_name = self._get_param("logGroupName")
        tags = self._get_param("tags")
        kms_key_id = self._get_param("kmsKeyId")

        self.logs_backend.create_log_group(log_group_name, tags, kmsKeyId=kms_key_id)
        return ""

    def delete_log_group(self) -> str:
        log_group_name = self._get_param("logGroupName")
        self.logs_backend.delete_log_group(log_group_name)
        return ""

    def describe_log_groups(self) -> str:
        pass

    def put_destination(self) -> str:
        pass

    def delete_destination(self) -> str:
        pass

    def describe_destinations(self) -> str:
        pass

    def put_destination_policy(self) -> str:
        pass

    def create_log_stream(self) -> str:
        log_group_name = self._get_param("logGroupName")
        log_stream_name = self._get_param("logStreamName")
        self.logs_backend.create_log_stream(log_group_name, log_stream_name)
        return ""

    def delete_log_stream(self) -> str:
        pass

    def describe_log_streams(self) -> str:
        pass

    def put_log_events(self) -> str:
        log_group_name = self._get_param("logGroupName")
        log_stream_name = self._get_param("logStreamName")
        log_events = self._get_param("logEvents")

        next_sequence_token, rejected_info = self.logs_backend.put_log_events(
            log_group_name, log_stream_name, log_events
        )
        if rejected_info:
            return json.dumps(
                {
                    "nextSequenceToken": next_sequence_token,
                    "rejectedLogEventsInfo": rejected_info,
                }
            )
        else:
            return json.dumps({"nextSequenceToken": next_sequence_token})

    def get_log_events(self) -> str:
        pass

    def filter_log_events(self) -> str:
        pass

    def put_retention_policy(self) -> str:
        pass

    def delete_retention_policy(self) -> str:
        pass

    def describe_resource_policies(self) -> str:
        pass

    def put_resource_policy(self) -> str:
        policy_name = self._get_param("policyName")
        policy_doc = self._get_param("policyDocument")
        policy = self.logs_backend.put_resource_policy(policy_name, policy_doc)
        return json.dumps({"resourcePolicy": policy.describe()})

    def delete_resource_policy(self) -> str:
        policy_name = self._get_param("policyName")
        self.logs_backend.delete_resource_policy(policy_name)
        return ""

    def list_tags_log_group(self) -> str:
        log_group_name = self._get_param("logGroupName")
        tags = self.logs_backend.list_tags_log_group(log_group_name)
        return json.dumps({"tags": tags})

    def tag_log_group(self) -> str:
        pass

    def untag_log_group(self) -> str:
        pass

    def describe_subscription_filters(self) -> str:
        pass

    def put_subscription_filter(self) -> str:
        pass

    def delete_subscription_filter(self) -> str:
        pass

    def start_query(self) -> str:
        pass

    def describe_queries(self) -> str:
        pass

    def get_query_results(self) -> str:
        pass

    def cancel_export_task(self) -> str:
        pass

    def create_export_task(self) -> str:
        pass

    def describe_export_tasks(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = self._get_param("resourceArn")
        tags = self.logs_backend.list_tags_for_resource(resource_arn)
        return json.dumps({"tags": tags})

    def tag_resource(self) -> str:
        resource_arn = self._get_param("resourceArn")
        tags = self._get_param("tags")
        self.logs_backend.tag_resource(resource_arn, tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    def put_delivery_destination(self) -> str:
        pass

    def get_delivery_destination(self) -> str:
        pass

    def describe_delivery_destinations(self) -> str:
        pass

    def put_delivery_destination_policy(self) -> str:
        pass

    def get_delivery_destination_policy(self) -> str:
        pass

    def put_delivery_source(self) -> str:
        pass

    def describe_delivery_sources(self) -> str:
        pass

    def get_delivery_source(self) -> str:
        pass

    def create_delivery(self) -> str:
        pass

    def describe_deliveries(self) -> str:
        pass

    def get_delivery(self) -> str:
        pass

    def delete_delivery(self) -> str:
        pass

    def delete_delivery_destination(self) -> str:
        pass

    def delete_delivery_destination_policy(self) -> str:
        pass

    def delete_delivery_source(self) -> str:
        pass
