"""BedrockAgentCoreControl responses."""

from typing import Any

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import BedrockAgentCoreControlBackend, bedrockagentcorecontrol_backends


class BedrockAgentCoreControlResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="bedrock-agentcore-control")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> BedrockAgentCoreControlBackend:
        return bedrockagentcorecontrol_backends[self.current_account][self.region]

    def create_agent_runtime(self) -> ActionResult:
        pass

    def get_agent_runtime(self) -> ActionResult:
        pass

    def update_agent_runtime(self) -> ActionResult:
        pass

    def delete_agent_runtime(self) -> ActionResult:
        pass

    def list_agent_runtimes(self) -> ActionResult:
        pass

    def list_agent_runtime_versions(self) -> ActionResult:
        pass

    def create_agent_runtime_endpoint(self) -> ActionResult:
        pass

    def get_agent_runtime_endpoint(self) -> ActionResult:
        pass

    def update_agent_runtime_endpoint(self) -> ActionResult:
        pass

    def delete_agent_runtime_endpoint(self) -> ActionResult:
        pass

    def list_agent_runtime_endpoints(self) -> ActionResult:
        pass

    def create_gateway(self) -> ActionResult:
        pass

    def get_gateway(self) -> ActionResult:
        pass

    def update_gateway(self) -> ActionResult:
        pass

    def delete_gateway(self) -> ActionResult:
        pass

    def list_gateways(self) -> ActionResult:
        pass

    def create_gateway_target(self) -> ActionResult:
        pass

    def get_gateway_target(self) -> ActionResult:
        pass

    def update_gateway_target(self) -> ActionResult:
        pass

    def delete_gateway_target(self) -> ActionResult:
        pass

    def list_gateway_targets(self) -> ActionResult:
        pass

    def create_memory(self) -> ActionResult:
        pass

    def get_memory(self) -> ActionResult:
        pass

    def update_memory(self) -> ActionResult:
        pass

    def delete_memory(self) -> ActionResult:
        pass

    def list_memories(self) -> ActionResult:
        pass

    def tag_resource(self) -> ActionResult:
        resource_arn = self._get_param("resourceArn")
        params = self._get_params()
        self.backend.tag_resource(resource_arn, params["tags"])
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_arn = self._get_param("resourceArn")
        tags = self.backend.list_tags_for_resource(resource_arn)
        return ActionResult({"tags": tags})
