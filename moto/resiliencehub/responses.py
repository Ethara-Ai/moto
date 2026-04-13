import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .exceptions import ValidationException
from .models import ResilienceHubBackend, resiliencehub_backends


class ResilienceHubResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="resiliencehub")

    @property
    def resiliencehub_backend(self) -> ResilienceHubBackend:
        pass

    def create_app(self) -> str:
        params = json.loads(self.body)
        assessment_schedule = params.get("assessmentSchedule")
        description = params.get("description")
        event_subscriptions = params.get("eventSubscriptions")
        name = params.get("name")
        permission_model = params.get("permissionModel")
        policy_arn = params.get("policyArn")
        tags = params.get("tags")
        app = self.resiliencehub_backend.create_app(
            assessment_schedule=assessment_schedule,
            description=description,
            event_subscriptions=event_subscriptions,
            name=name,
            permission_model=permission_model,
            policy_arn=policy_arn,
            tags=tags,
        )
        return json.dumps({"app": app.to_json()})

    def create_resiliency_policy(self) -> str:
        pass

    def list_apps(self) -> str:
        pass

    def list_app_assessments(self) -> str:
        pass

    def describe_app(self) -> str:
        pass

    def list_resiliency_policies(self) -> str:
        pass

    def describe_resiliency_policy(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = unquote(self.parsed_url.path.split("/tags/")[-1])
        tags = params.get("tags")
        self.resiliencehub_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return "{}"

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.uri.split("/tags/")[-1])
        tags = self.resiliencehub_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"tags": tags})

    def import_resources_to_draft_app_version(self) -> str:
        pass

    def list_app_version_app_components(self) -> str:
        pass

    def create_app_version_app_component(self) -> str:
        pass

    def create_app_version_resource(self) -> str:
        pass

    def list_app_version_resources(self) -> str:
        pass

    def list_app_versions(self) -> str:
        pass

    def publish_app_version(self) -> str:
        pass
