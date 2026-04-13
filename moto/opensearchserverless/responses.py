"""Handles incoming opensearchserverless requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import OpenSearchServiceServerlessBackend, opensearchserverless_backends


class OpenSearchServiceServerlessResponse(BaseResponse):
    """Handler for OpenSearchServiceServerless requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="opensearchserverless")

    @property
    def opensearchserverless_backend(self) -> OpenSearchServiceServerlessBackend:
        """Return backend instance specific for this region."""
        pass

    def create_security_policy(self) -> str:
        pass

    def get_security_policy(self) -> str:
        pass

    def list_security_policies(self) -> str:
        pass

    def update_security_policy(self) -> str:
        pass

    def create_collection(self) -> str:
        pass

    def list_collections(self) -> str:
        pass

    def create_vpc_endpoint(self) -> str:
        params = json.loads(self.body)
        client_token = params.get("clientToken")
        name = params.get("name")
        security_group_ids = params.get("securityGroupIds")
        subnet_ids = params.get("subnetIds")
        vpc_id = params.get("vpcId")
        create_vpc_endpoint_detail = (
            self.opensearchserverless_backend.create_vpc_endpoint(
                client_token=client_token,
                name=name,
                security_group_ids=security_group_ids,
                subnet_ids=subnet_ids,
                vpc_id=vpc_id,
            )
        )
        return json.dumps(
            {"createVpcEndpointDetail": create_vpc_endpoint_detail.to_dict()}
        )

    def delete_collection(self) -> str:
        pass

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("resourceArn")
        tags = params.get("tags")
        self.opensearchserverless_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return json.dumps({})

    def untag_resource(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = params.get("resourceArn")
        tags = self.opensearchserverless_backend.list_tags_for_resource(
            resource_arn=resource_arn,
        )
        return json.dumps({"tags": tags})

    def batch_get_collection(self) -> str:
        pass
