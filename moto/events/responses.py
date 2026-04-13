import json
from typing import Any

from moto.core.responses import BaseResponse
from moto.events.models import EventsBackend, events_backends


class EventsHandler(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="events")

    @property
    def events_backend(self) -> EventsBackend:
        pass

    def _create_response(self, result: Any) -> tuple[str, dict[str, Any]]:
        """
        Creates a proper response for the API.

        It basically transforms a dict-like result from the backend
        into a tuple (str, dict) properly formatted.
        Args:
            result (dict): result from backend

        Returns:
            (str, dict): dumped result and headers
        """
        return json.dumps(result), self.response_headers

    def error(
        self, type_: str, message: str = "", status: int = 400
    ) -> tuple[str, dict[str, Any]]:
        headers: dict[str, Any] = self.response_headers
        headers["status"] = status
        return json.dumps({"__type": type_, "message": message}), headers

    def put_rule(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("Name")
        event_pattern = self._get_param("EventPattern")
        scheduled_expression = self._get_param("ScheduleExpression")
        state = self._get_param("State")
        desc = self._get_param("Description")
        role_arn = self._get_param("RoleArn")
        event_bus_arn = self._get_param("EventBusName")
        tags = self._get_param("Tags")

        rule = self.events_backend.put_rule(
            name,
            scheduled_expression=scheduled_expression,
            event_pattern=event_pattern,
            state=state,
            description=desc,
            role_arn=role_arn,
            event_bus_arn=event_bus_arn,
            tags=tags,
        )
        result = {"RuleArn": rule.arn}
        return self._create_response(result)

    def delete_rule(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("Name")
        event_bus_arn = self._get_param("EventBusName")

        if not name:
            return self.error("ValidationException", "Parameter Name is required.")
        self.events_backend.delete_rule(name, event_bus_arn)

        return "", self.response_headers

    def describe_rule(self) -> tuple[str, dict[str, Any]]:
        pass

    def disable_rule(self) -> tuple[str, dict[str, Any]]:
        pass

    def enable_rule(self) -> tuple[str, dict[str, Any]]:
        pass

    def generate_presigned_url(self) -> None:
        pass

    def list_rule_names_by_target(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_rules(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_targets_by_rule(self) -> tuple[str, dict[str, Any]]:
        pass

    def put_events(self) -> str:
        events = self._get_param("Entries")

        entries = self.events_backend.put_events(events)

        failed_count = len([e for e in entries if "ErrorCode" in e])
        response = {
            "FailedEntryCount": failed_count,
            "Entries": entries,
        }

        return json.dumps(response)

    def put_targets(self) -> tuple[str, dict[str, Any]]:
        rule_name = self._get_param("Rule")
        event_bus_name = self._get_param("EventBusName")
        targets = self._get_param("Targets")

        self.events_backend.put_targets(rule_name, event_bus_name, targets)

        return (
            json.dumps({"FailedEntryCount": 0, "FailedEntries": []}),
            self.response_headers,
        )

    def remove_targets(self) -> tuple[str, dict[str, Any]]:
        rule_name = self._get_param("Rule")
        event_bus_name = self._get_param("EventBusName")
        ids = self._get_param("Ids")

        self.events_backend.remove_targets(rule_name, event_bus_name, ids)

        return (
            json.dumps({"FailedEntryCount": 0, "FailedEntries": []}),
            self.response_headers,
        )

    def test_event_pattern(self) -> None:
        pass

    def put_permission(self) -> str:
        pass

    def remove_permission(self) -> str:
        pass

    def describe_event_bus(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("Name")

        event_bus = self.events_backend.describe_event_bus(name)
        response = {
            "Arn": event_bus.arn,
            "CreationTime": event_bus.creation_time,
            "Name": event_bus.name,
            "LastModifiedTime": event_bus.last_modified_time,
        }

        if event_bus.dead_letter_config:
            response["DeadLetterConfig"] = event_bus.dead_letter_config

        if event_bus.description:
            response["Description"] = event_bus.description

        if event_bus.kms_key_identifier:
            response["KmsKeyIdentifier"] = event_bus.kms_key_identifier

        if event_bus.policy:
            response["Policy"] = event_bus.policy

        return json.dumps(response), self.response_headers

    def create_event_bus(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("Name")
        event_source_name = self._get_param("EventSourceName")
        description = self._get_param("Description")
        kms_key_identifier = self._get_param("KmsKeyIdentifier")
        dead_letter_config = self._get_param("DeadLetterConfig")
        tags = self._get_param("Tags")

        event_bus = self.events_backend.create_event_bus(
            name=name,
            event_source_name=event_source_name,
            description=description,
            kms_key_identifier=kms_key_identifier,
            dead_letter_config=dead_letter_config,
            tags=tags,
        )
        return json.dumps({"EventBusArn": event_bus.arn}), self.response_headers

    def list_event_buses(self) -> tuple[str, dict[str, Any]]:
        pass

    def delete_event_bus(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("Name")

        self.events_backend.delete_event_bus(name)

        return "", self.response_headers

    def list_tags_for_resource(self) -> tuple[str, dict[str, Any]]:
        arn = self._get_param("ResourceARN")

        result = self.events_backend.list_tags_for_resource(arn)

        return json.dumps(result), self.response_headers

    def tag_resource(self) -> tuple[str, dict[str, Any]]:
        arn = self._get_param("ResourceARN")
        tags = self._get_param("Tags")

        self.events_backend.tag_resource(arn, tags)

        return "{}", self.response_headers

    def untag_resource(self) -> tuple[str, dict[str, Any]]:
        pass

    def create_archive(self) -> tuple[str, dict[str, Any]]:
        name = self._get_param("ArchiveName")
        source_arn = self._get_param("EventSourceArn")
        description = self._get_param("Description")
        event_pattern = self._get_param("EventPattern")
        retention = self._get_param("RetentionDays")

        archive = self.events_backend.create_archive(
            name, source_arn, description, event_pattern, retention
        )

        return (
            json.dumps(
                {
                    "ArchiveArn": archive.arn,
                    "CreationTime": archive.creation_time,
                    "State": archive.state,
                }
            ),
            self.response_headers,
        )

    def describe_archive(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_archives(self) -> tuple[str, dict[str, Any]]:
        pass

    def update_archive(self) -> tuple[str, dict[str, Any]]:
        pass

    def delete_archive(self) -> tuple[str, dict[str, Any]]:
        pass

    def start_replay(self) -> tuple[str, dict[str, Any]]:
        pass

    def describe_replay(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_replays(self) -> tuple[str, dict[str, Any]]:
        pass

    def cancel_replay(self) -> tuple[str, dict[str, Any]]:
        pass

    def create_connection(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_connections(self) -> tuple[str, dict[str, Any]]:
        pass

    def describe_connection(self) -> tuple[str, dict[str, Any]]:
        pass

    def update_connection(self) -> tuple[str, dict[str, Any]]:
        pass

    def delete_connection(self) -> tuple[str, dict[str, Any]]:
        pass

    def create_api_destination(self) -> tuple[str, dict[str, Any]]:
        pass

    def list_api_destinations(self) -> tuple[str, dict[str, Any]]:
        pass

    def describe_api_destination(self) -> tuple[str, dict[str, Any]]:
        pass

    def update_api_destination(self) -> tuple[str, dict[str, Any]]:
        pass

    def delete_api_destination(self) -> tuple[str, dict[str, Any]]:
        pass

    def create_partner_event_source(self) -> str:
        pass

    def describe_event_source(self) -> str:
        pass

    def describe_partner_event_source(self) -> str:
        pass

    def delete_partner_event_source(self) -> str:
        pass

    def put_partner_events(self) -> str:
        pass
