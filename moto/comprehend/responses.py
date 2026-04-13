"""Handles incoming comprehend requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.responses import BaseResponse

from .models import ComprehendBackend, comprehend_backends


class ComprehendResponse(BaseResponse):
    """Handler for Comprehend requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="comprehend")

    @property
    def comprehend_backend(self) -> ComprehendBackend:
        """Return backend instance specific for this region."""
        pass

    def list_entity_recognizers(self) -> str:
        pass

    def create_entity_recognizer(self) -> str:
        pass

    def describe_entity_recognizer(self) -> str:
        pass

    def stop_training_entity_recognizer(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceArn")
        tags = self.comprehend_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"ResourceArn": resource_arn, "Tags": tags})

    def delete_entity_recognizer(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceArn")
        tags = params.get("Tags")
        self.comprehend_backend.tag_resource(resource_arn, tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    def detect_pii_entities(self) -> str:
        pass

    def detect_key_phrases(self) -> str:
        pass

    def detect_sentiment(self) -> str:
        pass

    def create_document_classifier(self) -> str:
        pass

    def create_endpoint(self) -> str:
        params = json.loads(self.body)
        endpoint_name = params.get("EndpointName")
        model_arn = params.get("ModelArn")
        desired_inference_units = params.get("DesiredInferenceUnits")
        client_request_token = params.get("ClientRequestToken")
        tags = params.get("Tags")
        data_access_role_arn = params.get("DataAccessRoleArn")
        flywheel_arn = params.get("FlywheelArn")
        endpoint_arn, model_arn = self.comprehend_backend.create_endpoint(
            endpoint_name=endpoint_name,
            model_arn=model_arn,
            desired_inference_units=desired_inference_units,
            client_request_token=client_request_token,
            tags=tags,
            data_access_role_arn=data_access_role_arn,
            flywheel_arn=flywheel_arn,
        )

        return json.dumps({"EndpointArn": endpoint_arn, "ModelArn": model_arn})

    def create_flywheel(self) -> str:
        pass

    def describe_document_classifier(self) -> str:
        pass

    def describe_endpoint(self) -> str:
        pass

    def describe_flywheel(self) -> str:
        pass

    def delete_document_classifier(self) -> str:
        pass

    def delete_endpoint(self) -> str:
        params = json.loads(self.body)
        endpoint_arn = params.get("EndpointArn")
        self.comprehend_backend.delete_endpoint(
            endpoint_arn=endpoint_arn,
        )

        return json.dumps({})

    def delete_flywheel(self) -> str:
        pass

    def list_document_classifiers(self) -> str:
        pass

    def list_endpoints(self) -> str:
        pass

    def list_flywheels(self) -> str:
        pass

    def stop_training_document_classifier(self) -> str:
        pass

    def start_flywheel_iteration(self) -> str:
        pass

    def update_endpoint(self) -> str:
        pass

    def _job_to_dict_resp(self, job_properties: dict[str, Any]) -> str:
        pass

    def _list_jobs_to_dict_resp(
        self, job_list: list[dict[str, Any]], job_type: str
    ) -> str:
        pass

    def start_pii_entities_detection_job(self) -> str:
        pass

    def describe_pii_entities_detection_job(self) -> str:
        pass

    def stop_pii_entities_detection_job(self) -> str:
        pass

    def list_pii_entities_detection_jobs(self) -> str:
        pass

    def start_key_phrases_detection_job(self) -> str:
        pass

    def describe_key_phrases_detection_job(self) -> str:
        pass

    def stop_key_phrases_detection_job(self) -> str:
        pass

    def list_key_phrases_detection_jobs(self) -> str:
        pass

    def start_sentiment_detection_job(self) -> str:
        pass

    def describe_sentiment_detection_job(self) -> str:
        pass

    def stop_sentiment_detection_job(self) -> str:
        pass

    def list_sentiment_detection_jobs(self) -> str:
        pass

    def put_resource_policy(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceArn")
        resource_policy = params.get("ResourcePolicy")
        policy_revision_id = params.get("PolicyRevisionId")

        revision_id = self.comprehend_backend.put_resource_policy(
            resource_arn=resource_arn,
            resource_policy=resource_policy,
            policy_revision_id=policy_revision_id,
        )

        return json.dumps({"PolicyRevisionId": revision_id})

    def describe_resource_policy(self) -> str:
        pass

    def delete_resource_policy(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceArn")
        policy_revision_id = params.get("PolicyRevisionId")

        self.comprehend_backend.delete_resource_policy(
            resource_arn=resource_arn,
            policy_revision_id=policy_revision_id,
        )

        return "{}"

    def start_targeted_sentiment_detection_job(self) -> str:
        pass

    def describe_targeted_sentiment_detection_job(self) -> str:
        pass

    def stop_targeted_sentiment_detection_job(self) -> str:
        pass

    def list_targeted_sentiment_detection_jobs(self) -> str:
        pass

    def start_dominant_language_detection_job(self) -> str:
        pass

    def describe_dominant_language_detection_job(self) -> str:
        pass

    def stop_dominant_language_detection_job(self) -> str:
        pass

    def list_dominant_language_detection_jobs(self) -> str:
        pass

    def start_entities_detection_job(self) -> str:
        pass

    def describe_entities_detection_job(self) -> str:
        pass

    def stop_entities_detection_job(self) -> str:
        pass

    def list_entities_detection_jobs(self) -> str:
        pass

    def start_topics_detection_job(self) -> str:
        pass

    def describe_topics_detection_job(self) -> str:
        pass

    def list_topics_detection_jobs(self) -> str:
        pass

    def start_document_classification_job(self) -> str:
        pass

    def describe_document_classification_job(self) -> str:
        pass

    def list_document_classification_jobs(self) -> str:
        pass

    def start_events_detection_job(self) -> str:
        pass

    def describe_events_detection_job(self) -> str:
        pass

    def stop_events_detection_job(self) -> str:
        pass

    def list_events_detection_jobs(self) -> str:
        pass
