"""Handles incoming servicediscovery requests, invokes methods, returns responses."""

import json
from typing import Any

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import ServiceDiscoveryBackend, servicediscovery_backends


class ServiceDiscoveryResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="servicediscovery")

    @property
    def servicediscovery_backend(self) -> ServiceDiscoveryBackend:
        """Return backend instance specific for this region."""
        pass

    def list_namespaces(self) -> TYPE_RESPONSE:
        pass

    def create_http_namespace(self) -> str:
        pass

    def delete_namespace(self) -> str:
        pass

    def list_operations(self) -> TYPE_RESPONSE:
        pass

    def get_operation(self) -> str:
        pass

    def get_namespace(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceARN")
        tags = params.get("Tags")
        self.servicediscovery_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return "{}"

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> TYPE_RESPONSE:
        params = json.loads(self.body)
        resource_arn = params.get("ResourceARN")
        tags = self.servicediscovery_backend.list_tags_for_resource(
            resource_arn=resource_arn
        )
        return 200, {}, json.dumps(tags)

    def create_private_dns_namespace(self) -> str:
        pass

    def create_public_dns_namespace(self) -> str:
        pass

    def create_service(self) -> str:
        params = json.loads(self.body)
        name = params.get("Name")
        namespace_id = params.get("NamespaceId")
        creator_request_id = params.get("CreatorRequestId")
        description = params.get("Description")
        dns_config = params.get("DnsConfig")
        health_check_config = params.get("HealthCheckConfig")
        health_check_custom_config = params.get("HealthCheckCustomConfig")
        tags = params.get("Tags")
        service_type = params.get("Type")
        service = self.servicediscovery_backend.create_service(
            name=name,
            namespace_id=namespace_id,
            creator_request_id=creator_request_id,
            description=description,
            dns_config=dns_config,
            health_check_config=health_check_config,
            health_check_custom_config=health_check_custom_config,
            tags=tags,
            service_type=service_type,
        )
        return json.dumps({"Service": service.to_json()})

    def get_service(self) -> str:
        params = json.loads(self.body)
        service_id = params.get("Id")
        service = self.servicediscovery_backend.get_service(service_id=service_id)
        return json.dumps({"Service": service.to_json()})

    def delete_service(self) -> str:
        params = json.loads(self.body)
        service_id = params.get("Id")
        self.servicediscovery_backend.delete_service(service_id=service_id)
        return "{}"

    def list_services(self) -> str:
        pass

    def update_service(self) -> str:
        params = json.loads(self.body)
        service_id = params.get("Id")
        details = params.get("Service")
        operation_id = self.servicediscovery_backend.update_service(
            service_id=service_id, details=details
        )
        return json.dumps({"OperationId": operation_id})

    def update_http_namespace(self) -> str:
        pass

    def update_private_dns_namespace(self) -> str:
        pass

    def update_public_dns_namespace(self) -> str:
        pass

    def register_instance(self) -> str:
        pass

    def deregister_instance(self) -> str:
        pass

    def get_instance(self) -> str:
        params = json.loads(self.body)
        service_id = params.get("ServiceId")
        instance_id = params.get("InstanceId")
        instance = self.servicediscovery_backend.get_instance(
            service_id=service_id,
            instance_id=instance_id,
        )
        return json.dumps({"Instance": instance.to_json()})

    def get_instances_health_status(self) -> str:
        pass

    def update_instance_custom_health_status(self) -> str:
        pass

    def list_instances(self) -> str:
        params = json.loads(self.body)
        service_id = params.get("ServiceId")
        next_token = params.get("NextToken")
        max_results = params.get("MaxResults")
        instances = self.servicediscovery_backend.list_instances(service_id=service_id)
        page, new_token = self.servicediscovery_backend.paginate(
            instances, max_results=max_results, next_token=next_token
        )
        result: dict[str, Any] = {"Instances": []}
        for instance in page:
            result["Instances"].append(instance.to_json())
        if new_token:
            result["NextToken"] = new_token
        return json.dumps(result)

    def discover_instances(self) -> str:
        pass

    def discover_instances_revision(self) -> str:
        pass
