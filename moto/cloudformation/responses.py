import json
import re
from typing import Any, Optional

import yaml
from yaml.parser import ParserError
from yaml.scanner import ScannerError

from moto.core.common_models import CloudFormationModel
from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.s3.exceptions import S3ClientError

from .exceptions import MissingParameterError, ValidationError
from .models import (
    Change,
    CloudFormationBackend,
    Stack,
    StackSet,
    cloudformation_backends,
)
from .utils import get_stack_from_s3_url, yaml_tag_constructor


class StackResourceDTO:
    def __init__(self, stack: Stack, resource: type[CloudFormationModel]) -> None:
        self.stack_id = stack.stack_id
        self.stack_name = stack.name
        # FIXME: None of these attributes are part of CloudFormationModel interface...
        self.logical_resource_id = getattr(resource, "logical_resource_id", None)
        self.physical_resource_id = getattr(resource, "physical_resource_id", None)
        self.resource_type = getattr(resource, "cf_resource_type", None)
        self.stack_status = stack.status
        self.creation_time = stack.creation_time
        self.timestamp = "2010-07-27T22:27:28Z"  # Hardcoded in original XML template.
        self.resource_status = stack.status


class StackSetOperationDTO:
    def __init__(self, operation: dict[str, Any], stack_set: StackSet) -> None:
        self.execution_role_name = stack_set.execution_role_name
        self.administration_role_arn = stack_set.administration_role_arn
        self.stack_set_id = stack_set.id
        self.creation_timestamp = operation["CreationTimestamp"]
        self.operation_id = operation["OperationId"]
        self.action = operation["Action"]
        self.end_timestamp = operation.get("EndTimestamp", None)
        self.status = operation["Status"]


class ChangeDTO:
    def __init__(self, change: Change) -> None:
        self.type = "Resource"
        self.resource_change = change


def get_template_summary_response_from_template(template_body: str) -> dict[str, Any]:
    pass


def transform_dict(
    data: dict[str, str], key_for_key: str = "Key", key_for_value: str = "Value"
) -> list[dict[str, str]]:
    pass


def transform_parameters(data: dict[str, str]) -> list[dict[str, str]]:
    pass


class CloudFormationResponse(BaseResponse):
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "DescribeChangeSetOutput.Changes": lambda x: [ChangeDTO(c) for c in x],
        "DescribeChangeSetOutput.Parameters": transform_parameters,
        "DescribeStackSetOutput.StackSet.Parameters": transform_parameters,
        "DescribeStackSetOutput.StackSet.Tags": transform_dict,
        "DescribeStacksOutput.Stacks.Stack.Tags": transform_dict,
    }

    def __init__(self) -> None:
        super().__init__(service_name="cloudformation")
        self.automated_parameter_parsing = True

    @property
    def cloudformation_backend(self) -> CloudFormationBackend:
        pass

    @classmethod
    def cfnresponse(cls, *args: Any, **kwargs: Any) -> Any:  # type: ignore[misc]
        pass

    def _get_stack_from_s3_url(self, template_url: str) -> str:
        return get_stack_from_s3_url(
            template_url, account_id=self.current_account, partition=self.partition
        )

    def _get_params_from_list(
        self, parameters_list: list[dict[str, Any]]
    ) -> dict[str, Any]:
        # Hack dict-comprehension
        return {
            parameter["ParameterKey"]: parameter["ParameterValue"]
            for parameter in parameters_list
        }

    def _get_param_values(
        self, parameters_list: list[dict[str, str]], existing_params: dict[str, str]
    ) -> dict[str, Any]:
        pass

    def process_cfn_response(self) -> tuple[int, dict[str, int], str]:
        pass

    def create_stack(self) -> ActionResult:
        stack_name = self._get_param("StackName")
        stack_body = self._get_param("TemplateBody")
        template_url = self._get_param("TemplateURL")
        role_arn = self._get_param("RoleARN")
        enable_termination_protection = self._get_param("EnableTerminationProtection")
        timeout_in_mins = self._get_param("TimeoutInMinutes")
        stack_policy_body = self._get_param("StackPolicyBody")
        parameters_list = self._get_param("Parameters", [])
        tags = {item["Key"]: item["Value"] for item in self._get_param("Tags", [])}

        parameters = self._get_params_from_list(parameters_list)

        if template_url:
            stack_body = self._get_stack_from_s3_url(template_url)
        stack_notification_arns = self._get_param("NotificationARNs", [])

        stack = self.cloudformation_backend.create_stack(
            name=stack_name,
            template=stack_body,
            parameters=parameters,
            notification_arns=stack_notification_arns,
            tags=tags,
            role_arn=role_arn,
            enable_termination_protection=enable_termination_protection,
            timeout_in_mins=timeout_in_mins,
            stack_policy_body=stack_policy_body,
        )
        result = {"StackId": stack.stack_id}
        return ActionResult(result)

    def validate_template_and_stack_body(self) -> None:
        pass

    def create_change_set(self) -> ActionResult:
        pass

    def delete_change_set(self) -> ActionResult:
        pass

    def describe_change_set(self) -> ActionResult:
        pass

    def execute_change_set(self) -> ActionResult:
        pass

    def describe_stacks(self) -> ActionResult:
        pass

    def describe_stack_resource(self) -> ActionResult:
        pass

    def describe_stack_resources(self) -> ActionResult:
        pass

    def describe_stack_events(self) -> ActionResult:
        pass

    def list_change_sets(self) -> ActionResult:
        pass

    def list_stacks(self) -> ActionResult:
        pass

    def list_stack_resources(self) -> ActionResult:
        pass

    def get_template(self) -> ActionResult:
        name_or_stack_id = self._get_param("StackName")
        stack_template = self.cloudformation_backend.get_template(name_or_stack_id)
        result = {"TemplateBody": stack_template}
        return ActionResult(result)

    def get_template_summary(self) -> ActionResult:
        pass

    def _validate_different_update(
        self,
        incoming_params: Optional[list[dict[str, Any]]],
        stack_body: str,
        old_stack: Stack,
    ) -> None:
        pass

    def _validate_status(self, stack: Stack) -> None:
        pass

    def update_stack(self) -> ActionResult:
        pass

    def delete_stack(self) -> ActionResult:
        name_or_stack_id = self._get_param("StackName")
        self.cloudformation_backend.delete_stack(name_or_stack_id)
        return EmptyResult()

    def list_exports(self) -> ActionResult:
        pass

    def validate_template(self) -> ActionResult:
        pass

    def create_stack_set(self) -> ActionResult:
        pass

    def create_stack_instances(self) -> ActionResult:
        pass

    def delete_stack_set(self) -> ActionResult:
        pass

    def delete_stack_instances(self) -> ActionResult:
        pass

    def describe_stack_set(self) -> ActionResult:
        pass

    def describe_stack_instance(self) -> ActionResult:
        pass

    def list_stack_sets(self) -> ActionResult:
        pass

    def list_stack_instances(self) -> ActionResult:
        pass

    def list_stack_set_operations(self) -> ActionResult:
        pass

    def stop_stack_set_operation(self) -> ActionResult:
        pass

    def describe_stack_set_operation(self) -> ActionResult:
        pass

    def list_stack_set_operation_results(self) -> ActionResult:
        pass

    def update_stack_set(self) -> ActionResult:
        pass

    def update_stack_instances(self) -> ActionResult:
        pass

    def get_stack_policy(self) -> ActionResult:
        pass

    def set_stack_policy(self) -> ActionResult:
        pass
