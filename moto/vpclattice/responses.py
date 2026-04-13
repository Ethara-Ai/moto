import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import VPCLatticeBackend, vpclattice_backends


class VPCLatticeResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="vpc-lattice")

    @property
    def backend(self) -> VPCLatticeBackend:
        return vpclattice_backends[self.current_account][self.region]

    def create_service(self) -> str:
        service = self.backend.create_service(
            auth_type=self._get_param("authType"),
            certificate_arn=self._get_param("certificateArn"),
            client_token=self._get_param("clientToken"),
            custom_domain_name=self._get_param("customDomainName"),
            name=self._get_param("name"),
            tags=self._get_param("tags"),
        )
        return json.dumps(service.to_dict())

    def get_service(self) -> str:
        path = unquote(self.path)
        service = self.backend.get_service(service_identifier=path.split("/")[-1])
        return json.dumps(service.to_dict())

    def list_services(self) -> str:
        pass

    def create_service_network(self) -> str:
        pass

    def get_service_network(self) -> str:
        pass

    def list_service_networks(self) -> str:
        pass

    def create_service_network_vpc_association(self) -> str:
        pass

    def create_rule(self) -> str:
        rule = self.backend.create_rule(
            action=self._get_param("action"),
            client_token=self._get_param("clientToken"),
            listener_identifier=self._get_param("listenerIdentifier"),
            match=self._get_param("match"),
            name=self._get_param("name"),
            priority=self._get_param("priority"),
            service_identifier=self._get_param("serviceIdentifier"),
            tags=self._get_param("tags"),
        )
        return json.dumps(rule.to_dict())

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))
        tags = self.backend.list_tags_for_resource(resource_arn)
        return json.dumps({"tags": tags})

    def tag_resource(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))
        tags = self._get_param("tags")
        self.backend.tag_resource(resource_arn, tags)
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def create_access_log_subscription(self) -> str:
        pass

    def get_access_log_subscription(self) -> str:
        pass

    def list_access_log_subscriptions(self) -> str:
        pass

    def update_access_log_subscription(self) -> str:
        pass

    def delete_access_log_subscription(self) -> str:
        pass

    def put_auth_policy(self) -> str:
        pass

    def get_auth_policy(self) -> str:
        pass

    def delete_auth_policy(self) -> str:
        pass

    def put_resource_policy(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))
        policy = self._get_param("policy")
        self.backend.put_resource_policy(
            resourceArn=resource_arn,
            policy=policy,
        )

        return "{}"

    def get_resource_policy(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))

        resource_policy = self.backend.get_resource_policy(resourceArn=resource_arn)

        return json.dumps({"policy": resource_policy})

    def delete_resource_policy(self) -> str:
        resource_arn = unquote(self._get_param("resourceArn"))

        self.backend.delete_resource_policy(resourceArn=resource_arn)

        return "{}"

    def list_service_network_vpc_associations(self) -> str:
        pass
