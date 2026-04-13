import json
from typing import Any, Optional
from urllib.parse import unquote

from moto.core.responses import TYPE_RESPONSE, BaseResponse
from moto.utilities.utils import merge_multiple_dicts

from .exceptions import InvalidRequestInput
from .models import APIGatewayBackend, apigateway_backends
from .utils import deserialize_body

API_KEY_SOURCES = ["AUTHORIZER", "HEADER"]
AUTHORIZER_TYPES = ["TOKEN", "REQUEST", "COGNITO_USER_POOLS"]
ENDPOINT_CONFIGURATION_TYPES = ["PRIVATE", "EDGE", "REGIONAL"]


class APIGatewayResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="apigateway")

    def error(self, type_: str, message: str, status: int = 400) -> TYPE_RESPONSE:
        headers = self.response_headers or {}
        headers["status"] = f"{status}"
        headers["X-Amzn-Errortype"] = type_
        return (status, headers, json.dumps({"__type": type_, "message": message}))

    @property
    def backend(self) -> APIGatewayBackend:
        return apigateway_backends[self.current_account][self.region]

    def __validate_api_key_source(self, api_key_source: str) -> Optional[TYPE_RESPONSE]:
        if api_key_source and api_key_source not in API_KEY_SOURCES:
            return self.error(
                "ValidationException",
                (
                    "1 validation error detected: "
                    f"Value '{api_key_source}' at 'createRestApiInput.apiKeySource' failed "
                    "to satisfy constraint: Member must satisfy enum value set: "
                    "[AUTHORIZER, HEADER]"
                ),
            )
        return None

    def __validate_endpoint_configuration(
        self, endpoint_configuration: dict[str, str]
    ) -> Optional[TYPE_RESPONSE]:
        if endpoint_configuration and "types" in endpoint_configuration:
            invalid_types = list(
                set(endpoint_configuration["types"]) - set(ENDPOINT_CONFIGURATION_TYPES)
            )
            if invalid_types:
                return self.error(
                    "ValidationException",
                    (
                        f"1 validation error detected: Value '{invalid_types[0]}' "
                        "at 'createRestApiInput.endpointConfiguration.types' failed "
                        "to satisfy constraint: Member must satisfy enum value set: "
                        "[PRIVATE, EDGE, REGIONAL]"
                    ),
                )
        return None

    def create_rest_api(self) -> TYPE_RESPONSE:
        api_doc = deserialize_body(self.body)
        if api_doc:
            fail_on_warnings = self._get_bool_param("failonwarnings") or False
            rest_api = self.backend.import_rest_api(api_doc, fail_on_warnings)

            return 200, {}, json.dumps(rest_api.to_dict())

        name = self._get_param("name")
        description = self._get_param("description")

        api_key_source = self._get_param("apiKeySource")
        endpoint_configuration = self._get_param("endpointConfiguration")
        tags = self._get_param("tags")
        policy = self._get_param("policy")
        minimum_compression_size = self._get_param("minimumCompressionSize")
        disable_execute_api_endpoint = self._get_param("disableExecuteApiEndpoint")

        # Param validation
        response = self.__validate_api_key_source(api_key_source)
        if response is not None:
            return response

        response = self.__validate_endpoint_configuration(endpoint_configuration)
        if response is not None:
            return response

        rest_api = self.backend.create_rest_api(
            name,
            description,
            api_key_source=api_key_source,
            endpoint_configuration=endpoint_configuration,
            tags=tags,
            policy=policy,
            minimum_compression_size=minimum_compression_size,
            disable_execute_api_endpoint=disable_execute_api_endpoint,
        )

        return 200, {}, json.dumps(rest_api.to_dict())

    def get_rest_apis(self) -> str:
        pass

    def __validte_rest_patch_operations(
        self, patch_operations: list[dict[str, str]]
    ) -> Optional[TYPE_RESPONSE]:
        pass

    def delete_rest_api(self) -> TYPE_RESPONSE:
        pass

    def get_rest_api(self) -> TYPE_RESPONSE:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        rest_api = self.backend.get_rest_api(function_id)
        return 200, {}, json.dumps(rest_api.to_dict())

    @staticmethod
    def get_rest_api_without_id(*args: Any) -> TYPE_RESPONSE:  # type: ignore[misc]
        """
        AWS is returning an empty response when restApiId is an empty string. This is slightly odd and it seems an
        outlier, therefore it was decided we could have a custom handler for this particular use case instead of
        trying to make it work with the existing url-matcher.
        """
        pass

    def put_rest_api(self) -> TYPE_RESPONSE:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        mode = self._get_param("mode", "merge")
        fail_on_warnings = self._get_bool_param("failonwarnings") or False

        api_doc = deserialize_body(self.body)
        rest_api = self.backend.put_rest_api(
            function_id, api_doc, mode=mode, fail_on_warnings=fail_on_warnings
        )
        return 200, {}, json.dumps(rest_api.to_dict())

    def update_rest_api(self) -> TYPE_RESPONSE:
        pass

    def get_resources(self) -> str:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        resources = self.backend.get_resources(function_id)
        return json.dumps({"item": [resource.to_dict() for resource in resources]})

    def create_resource(self) -> TYPE_RESPONSE:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        resource_id = self.path.split("/")[-1]
        path_part = self._get_param("pathPart")
        resource = self.backend.create_resource(function_id, resource_id, path_part)
        return 201, {"status": 201}, json.dumps(resource.to_dict())

    def delete_resource(self) -> TYPE_RESPONSE:
        pass

    def get_resource(self) -> str:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        resource_id = self.path.split("/")[-1]
        resource = self.backend.get_resource(function_id, resource_id)
        return json.dumps(resource.to_dict())

    def delete_method(self) -> TYPE_RESPONSE:
        pass

    def get_method(self) -> str:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        method = self.backend.get_method(function_id, resource_id, method_type)
        return json.dumps(method.to_json())

    def put_method(self) -> TYPE_RESPONSE:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        authorization_type = self._get_param("authorizationType")
        api_key_required = self._get_param("apiKeyRequired")
        request_models = self._get_param("requestModels")
        operation_name = self._get_param("operationName")
        authorizer_id = self._get_param("authorizerId")
        authorization_scopes = self._get_param("authorizationScopes")
        request_validator_id = self._get_param("requestValidatorId")
        request_parameters = self._get_param("requestParameters")
        method = self.backend.put_method(
            function_id,
            resource_id,
            method_type,
            authorization_type,
            api_key_required,
            request_models=request_models,
            request_parameters=request_parameters,
            operation_name=operation_name,
            authorizer_id=authorizer_id,
            authorization_scopes=authorization_scopes,
            request_validator_id=request_validator_id,
        )
        return 201, {"status": 201}, json.dumps(method.to_json())

    def delete_method_response(self) -> TYPE_RESPONSE:
        pass

    def get_method_response(self) -> str:
        pass

    def put_method_response(self) -> TYPE_RESPONSE:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        response_code = url_path_parts[8]
        response_models = self._get_param("responseModels")
        response_parameters = self._get_param("responseParameters")
        method_response = self.backend.put_method_response(
            function_id,
            resource_id,
            method_type,
            response_code,
            response_models,
            response_parameters,
        )
        return 201, {"status": 201}, json.dumps(method_response.to_json())

    def create_authorizer(self) -> TYPE_RESPONSE:
        pass

    def delete_authorizer(self) -> TYPE_RESPONSE:
        pass

    def get_authorizer(self) -> str:
        pass

    def get_authorizers(self) -> str:
        pass

    def update_authorizer(self) -> str:
        pass

    def create_request_validator(self) -> TYPE_RESPONSE:
        pass

    def delete_request_validator(self) -> TYPE_RESPONSE:
        pass

    def get_request_validator(self) -> str:
        pass

    def get_request_validators(self) -> str:
        pass

    def update_request_validator(self) -> str:
        pass

    def create_stage(self) -> TYPE_RESPONSE:
        pass

    def delete_stage(self) -> TYPE_RESPONSE:
        pass

    def get_stage(self) -> str:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        stage_name = url_path_parts[4]
        stage_response = self.backend.get_stage(function_id, stage_name)
        return json.dumps(stage_response.to_json())

    def get_stages(self) -> str:
        pass

    def update_stage(self) -> str:
        pass

    def tag_resource(self) -> str:
        url_path_parts = unquote(self.path.split("/tags/")[1]).split("/")
        function_id = url_path_parts[-3]
        stage_name = url_path_parts[-1]
        tags = self._get_param("tags")
        if tags:
            stage = self.backend.get_stage(function_id, stage_name)
            stage.tags = merge_multiple_dicts(stage.tags or {}, tags)
        return json.dumps({"item": tags})

    def untag_resource(self) -> str:
        pass

    def get_export(self) -> TYPE_RESPONSE:
        pass

    def delete_integration(self) -> TYPE_RESPONSE:
        pass

    def get_integration(self) -> str:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        integration_response = self.backend.get_integration(
            function_id, resource_id, method_type
        )
        if integration_response:
            return json.dumps(integration_response.to_json())
        return "{}"

    def put_integration(self) -> TYPE_RESPONSE:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        integration_type = self._get_param("type")
        uri = self._get_param("uri")
        credentials = self._get_param("credentials")
        request_templates = self._get_param("requestTemplates")
        passthrough_behavior = self._get_param("passthroughBehavior")
        tls_config = self._get_param("tlsConfig")
        cache_namespace = self._get_param("cacheNamespace")
        timeout_in_millis = self._get_param("timeoutInMillis")
        request_parameters = self._get_param("requestParameters")
        content_handling = self._get_param("contentHandling")
        connection_type = self._get_param("connectionType")
        self.backend.get_method(function_id, resource_id, method_type)

        integration_http_method = self._get_param("httpMethod")

        integration_response = self.backend.put_integration(
            function_id,
            resource_id,
            method_type,
            integration_type,
            uri,
            credentials=credentials,
            integration_method=integration_http_method,
            request_templates=request_templates,
            passthrough_behavior=passthrough_behavior,
            tls_config=tls_config,
            cache_namespace=cache_namespace,
            timeout_in_millis=timeout_in_millis,
            request_parameters=request_parameters,
            content_handling=content_handling,
            connection_type=connection_type,
        )
        return 201, {"status": 201}, json.dumps(integration_response.to_json())

    def delete_integration_response(self) -> TYPE_RESPONSE:
        pass

    def get_integration_response(self) -> str:
        pass

    def put_integration_response(self) -> TYPE_RESPONSE:
        url_path_parts = self.path.split("/")
        function_id = url_path_parts[2]
        resource_id = url_path_parts[4]
        method_type = url_path_parts[6]
        status_code = url_path_parts[9]
        if not self.body:
            raise InvalidRequestInput()

        selection_pattern = self._get_param("selectionPattern")
        response_templates = self._get_param("responseTemplates")
        response_parameters = self._get_param("responseParameters")
        content_handling = self._get_param("contentHandling")
        integration_response = self.backend.put_integration_response(
            function_id,
            resource_id,
            method_type,
            status_code,
            selection_pattern,
            response_templates,
            response_parameters,
            content_handling,
        )
        return 201, {"status": 201}, json.dumps(integration_response.to_json())

    def create_deployment(self) -> TYPE_RESPONSE:
        function_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        name = self._get_param("stageName")
        description = self._get_param("description")
        stage_variables = self._get_param("variables", if_none={})
        deployment = self.backend.create_deployment(
            function_id, name, description, stage_variables
        )
        return 201, {"status": 201}, json.dumps(deployment.to_json())

    def delete_deployment(self) -> TYPE_RESPONSE:
        pass

    def get_deployment(self) -> str:
        pass

    def get_deployments(self) -> str:
        pass

    def create_api_key(self) -> TYPE_RESPONSE:
        pass

    def delete_api_key(self) -> TYPE_RESPONSE:
        pass

    def get_api_key(self) -> str:
        pass

    def get_api_keys(self) -> str:
        pass

    def update_api_key(self) -> str:
        pass

    def create_usage_plan(self) -> TYPE_RESPONSE:
        pass

    def delete_usage_plan(self) -> TYPE_RESPONSE:
        pass

    def get_usage_plan(self) -> str:
        pass

    def get_usage_plans(self) -> str:
        pass

    def update_usage_plan(self) -> str:
        pass

    def create_usage_plan_key(self) -> TYPE_RESPONSE:
        pass

    def delete_usage_plan_key(self) -> TYPE_RESPONSE:
        pass

    def get_usage_plan_key(self) -> str:
        pass

    def get_usage_plan_keys(self) -> str:
        pass

    def create_domain_name(self) -> TYPE_RESPONSE:
        pass

    def delete_domain_name(self) -> TYPE_RESPONSE:
        pass

    def get_domain_name(self) -> str:
        pass

    def get_domain_names(self) -> str:
        pass

    def create_model(self) -> TYPE_RESPONSE:
        rest_api_id = self.path.replace("/restapis/", "", 1).split("/")[0]
        name = self._get_param("name")
        description = self._get_param("description")
        schema = self._get_param("schema")
        content_type = self._get_param("contentType")
        model = self.backend.create_model(
            rest_api_id,
            name,
            content_type,
            description,
            schema,
        )
        return 201, {"status": 201}, json.dumps(model.to_json())

    def get_models(self) -> str:
        pass

    def get_model(self) -> str:
        pass

    def delete_model(self) -> TYPE_RESPONSE:
        url_path_parts = self.path.split("/")
        rest_api_id = url_path_parts[2]
        model_name = url_path_parts[4]
        self.backend.delete_model(rest_api_id, model_name)
        return 202, {}, "{}"

    def create_base_path_mapping(self) -> TYPE_RESPONSE:
        pass

    def delete_base_path_mapping(self) -> TYPE_RESPONSE:
        pass

    def get_base_path_mapping(self) -> str:
        pass

    def get_base_path_mappings(self) -> str:
        pass

    def update_base_path_mapping(self) -> str:
        pass

    def create_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def delete_vpc_link(self) -> TYPE_RESPONSE:
        pass

    def get_vpc_link(self) -> str:
        pass

    def get_vpc_links(self) -> str:
        pass

    def put_gateway_response(self) -> TYPE_RESPONSE:
        pass

    def get_gateway_response(self) -> TYPE_RESPONSE:
        pass

    def get_gateway_responses(self) -> TYPE_RESPONSE:
        pass

    def delete_gateway_response(self) -> TYPE_RESPONSE:
        pass

    def update_account(self) -> str:
        pass

    def get_account(self) -> str:
        pass
