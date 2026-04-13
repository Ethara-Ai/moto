import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import MediaConnectBackend, mediaconnect_backends


class MediaConnectResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="mediaconnect")

    @property
    def mediaconnect_backend(self) -> MediaConnectBackend:
        pass

    def create_flow(self) -> str:
        pass

    def list_flows(self) -> str:
        pass

    def describe_flow(self) -> str:
        pass

    def delete_flow(self) -> str:
        pass

    def start_flow(self) -> str:
        pass

    def stop_flow(self) -> str:
        pass

    def tag_resource(self) -> str:
        resource_arn = unquote(self.path.split("/tags/")[-1])
        tags = self._get_param("tags")
        self.mediaconnect_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return json.dumps({})

    def list_tags_for_resource(self) -> str:
        resource_arn = unquote(self.path.split("/tags/")[-1])
        tags = self.mediaconnect_backend.list_tags_for_resource(resource_arn)
        return json.dumps({"tags": tags})

    def add_flow_vpc_interfaces(self) -> str:
        pass

    def remove_flow_vpc_interface(self) -> str:
        pass

    def add_flow_outputs(self) -> str:
        pass

    def remove_flow_output(self) -> str:
        pass

    def update_flow_output(self) -> str:
        pass

    def add_flow_sources(self) -> str:
        pass

    def update_flow_source(self) -> str:
        pass

    def grant_flow_entitlements(self) -> str:
        pass

    def revoke_flow_entitlement(self) -> str:
        pass

    def update_flow_entitlement(self) -> str:
        pass

    def get_flow_arn(self) -> str:
        # Parameter name changed to UpperCase in botocore==1.37.16
        # https://github.com/boto/botocore/commit/e26766703cd11937c144ad74edf16c657d13c3f9#diff-519c5d5eac7160096946a495de3480423e1a0e56b14c4fbf1b38d1b6bc57303f
        pass

    def get_entitlement_arn(self) -> str:
        pass

    def get_source_arn(self) -> str:
        pass

    def get_output_arn(self) -> str:
        pass

    def get_vpc_interface_name(self) -> str:
        pass
