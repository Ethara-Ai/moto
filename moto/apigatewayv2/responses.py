"""Handles incoming apigatewayv2 requests, invokes methods, returns responses."""

import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import TYPE_RESPONSE, BaseResponse

from .exceptions import UnknownProtocol
from .models import ApiGatewayV2Backend, apigatewayv2_backends


class ApiGatewayV2Response(BaseResponse):
    """Handler for ApiGatewayV2 requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="apigatewayv2")

    @property
    def apigatewayv2_backend(self) -> ApiGatewayV2Backend:
        """Return backend instance specific for this region."""
        pass

    def create_api(self) -> TYPE_RESPONSE:
        pass

    def delete_api(self) -> TYPE_RESPONSE:
        pass

    def get_api(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-1]
        api = self.apigatewayv2_backend.get_api(api_id=api_id)
        return 200, {}, json.dumps(api.to_json())

    @staticmethod
    def get_api_without_id(*args: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        """
        AWS is returning an empty response when apiId is an empty string. This is slightly odd and it seems an
        outlier, therefore it was decided we could have a custom handler for this particular use case instead of
        trying to make it work with the existing url-matcher.
        """
        pass

    def get_apis(self) -> TYPE_RESPONSE:
        pass

    def update_api(self) -> TYPE_RESPONSE:
        pass

    def reimport_api(self) -> TYPE_RESPONSE:
        pass

    def create_authorizer(self) -> TYPE_RESPONSE:
        pass

    def delete_authorizer(self) -> TYPE_RESPONSE:
        pass

    def get_authorizer(self) -> TYPE_RESPONSE:
        pass

    def update_authorizer(self) -> TYPE_RESPONSE:
        pass

    def delete_cors_configuration(self) -> TYPE_RESPONSE:
        pass

    def create_model(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-2]
        params = json.loads(self.body)

        content_type = params.get("contentType")
        description = params.get("description")
        name = params.get("name")
        schema = params.get("schema")
        model = self.apigatewayv2_backend.create_model(
            api_id, content_type, description, name, schema
        )
        return 200, {}, json.dumps(model.to_json())

    def delete_model(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-3]
        model_id = self.path.split("/")[-1]

        self.apigatewayv2_backend.delete_model(api_id, model_id)
        return 200, {}, "{}"

    def get_model(self) -> TYPE_RESPONSE:
        pass

    def update_model(self) -> TYPE_RESPONSE:
        pass

    def get_tags(self) -> TYPE_RESPONSE:
        resource_arn = unquote(self.path.split("/tags/")[1])
        tags = self.apigatewayv2_backend.get_tags(resource_arn)
        return 200, {}, json.dumps({"tags": tags})

    def tag_resource(self) -> TYPE_RESPONSE:
        resource_arn = unquote(self.path.split("/tags/")[1])
        tags = json.loads(self.body).get("tags", {})
        self.apigatewayv2_backend.tag_resource(resource_arn, tags)
        return 201, {}, "{}"

    def untag_resource(self) -> TYPE_RESPONSE:
        pass

    def create_route(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-2]
        params = json.loads(self.body)
        api_key_required: bool = params.get("apiKeyRequired", False)
        authorization_scopes = params.get("authorizationScopes")
        authorization_type = params.get("authorizationType", "NONE")
        authorizer_id = params.get("authorizerId")
        model_selection_expression = params.get("modelSelectionExpression")
        operation_name = params.get("operationName")
        request_models = params.get("requestModels")
        request_parameters = params.get("requestParameters")
        route_key = params.get("routeKey")
        route_response_selection_expression = params.get(
            "routeResponseSelectionExpression"
        )
        target = params.get("target")
        route = self.apigatewayv2_backend.create_route(
            api_id=api_id,
            api_key_required=api_key_required,
            authorization_scopes=authorization_scopes,
            authorization_type=authorization_type,
            authorizer_id=authorizer_id,
            model_selection_expression=model_selection_expression,
            operation_name=operation_name,
            request_models=request_models,
            request_parameters=request_parameters,
            route_key=route_key,
            route_response_selection_expression=route_response_selection_expression,
            target=target,
        )
        return 201, {}, json.dumps(route.to_json())

    def delete_route(self) -> TYPE_RESPONSE:
        pass

    def delete_route_request_parameter(self) -> TYPE_RESPONSE:
        pass

    def get_route(self) -> TYPE_RESPONSE:
        pass

    def get_routes(self) -> TYPE_RESPONSE:
        pass

    def update_route(self) -> TYPE_RESPONSE:
        pass

    def create_route_response(self) -> TYPE_RESPONSE:
        pass

    def delete_route_response(self) -> TYPE_RESPONSE:
        pass

    def get_route_response(self) -> TYPE_RESPONSE:
        pass

    def create_integration(self) -> TYPE_RESPONSE:
        pass

    def get_integration(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-3]
        integration_id = self.path.split("/")[-1]

        integration = self.apigatewayv2_backend.get_integration(
            api_id=api_id, integration_id=integration_id
        )
        return 200, {}, json.dumps(integration.to_json())

    def get_integrations(self) -> TYPE_RESPONSE:
        pass

    def delete_integration(self) -> TYPE_RESPONSE:
        pass

    def update_integration(self) -> TYPE_RESPONSE:
        pass

    def create_integration_response(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-4]
        int_id = self.path.split("/")[-2]

        params = json.loads(self.body)
        content_handling_strategy = params.get("contentHandlingStrategy")
        integration_response_key = params.get("integrationResponseKey")
        response_parameters = params.get("responseParameters")
        response_templates = params.get("responseTemplates")
        template_selection_expression = params.get("templateSelectionExpression")
        integration_response = self.apigatewayv2_backend.create_integration_response(
            api_id=api_id,
            integration_id=int_id,
            content_handling_strategy=content_handling_strategy,
            integration_response_key=integration_response_key,
            response_parameters=response_parameters,
            response_templates=response_templates,
            template_selection_expression=template_selection_expression,
        )
        return 200, {}, json.dumps(integration_response.to_json())

    def delete_integration_response(self) -> TYPE_RESPONSE:
        pass

    def get_integration_response(self) -> TYPE_RESPONSE:
        pass

    def get_integration_responses(self) -> TYPE_RESPONSE:
        pass

    def update_integration_response(self) -> TYPE_RESPONSE:
        pass

    def create_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def delete_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def get_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def get_vpc_links(self) -> TYPE_RESPONSE:
        pass

    def update_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def create_domain_name(self) -> TYPE_RESPONSE:
        pass

    def get_domain_name(self) -> TYPE_RESPONSE:
        pass

    def get_domain_names(self) -> TYPE_RESPONSE:
        pass

    def create_api_mapping(self) -> TYPE_RESPONSE:
        pass

    def get_api_mapping(self) -> TYPE_RESPONSE:
        pass

    def get_api_mappings(self) -> TYPE_RESPONSE:
        pass

    def delete_domain_name(self) -> TYPE_RESPONSE:
        pass

    def delete_api_mapping(self) -> TYPE_RESPONSE:
        pass

    def create_stage(self) -> TYPE_RESPONSE:
        pass

    def get_stage(self) -> TYPE_RESPONSE:
        api_id = self.path.split("/")[-3]
        stage_name = unquote(self.path.split("/")[-1])
        stage = self.apigatewayv2_backend.get_stage(api_id, stage_name)
        return 200, {}, json.dumps(stage.to_json())

    def delete_stage(self) -> TYPE_RESPONSE:
        pass

    def get_stages(self) -> TYPE_RESPONSE:
        pass
