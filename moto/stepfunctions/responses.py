import json
from typing import Any

from moto.core.config import default_user_config
from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import ValidationException
from .models import StepFunctionBackend, stepfunctions_backends
from .parser.api import ExecutionStatus


def get_backend(account: str, region: str) -> StepFunctionBackend:
    sfn_config = default_user_config.get("stepfunctions", {})
    if sfn_config.get("execute_state_machine", False):
        from .parser.models import stepfunctions_parser_backends

        return stepfunctions_parser_backends[account][region]
    else:
        return stepfunctions_backends[account][region]


class StepFunctionResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="stepfunctions")

    @property
    def stepfunction_backend(self) -> StepFunctionBackend:
        pass

    def create_state_machine(self) -> ActionResult:
        name = self._get_param("name")
        definition = self._get_param("definition")
        roleArn = self._get_param("roleArn")
        tags = self._get_param("tags")
        publish = self._get_param("publish")
        encryptionConfiguration = self._get_param("encryptionConfiguration")
        loggingConfiguration = self._get_param("loggingConfiguration")
        tracingConfiguration = self._get_param("tracingConfiguration")
        version_description = self._get_param("versionDescription")

        if version_description and not publish:
            raise ValidationException(
                "Version description can only be set when publish is true"
            )

        state_machine = self.stepfunction_backend.create_state_machine(
            name=name,
            definition=definition,
            roleArn=roleArn,
            tags=tags,
            publish=publish,
            loggingConfiguration=loggingConfiguration,
            tracingConfiguration=tracingConfiguration,
            encryptionConfiguration=encryptionConfiguration,
            version_description=version_description,
        )
        response = {
            "creationDate": state_machine.creation_date,
            "stateMachineArn": state_machine.arn,
        }
        if state_machine.latest_version:
            response["stateMachineVersionArn"] = state_machine.latest_version.arn
        return ActionResult(response)

    def create_state_machine_alias(self) -> ActionResult:
        pass

    def list_state_machines(self) -> ActionResult:
        pass

    def list_state_machine_aliases(self) -> ActionResult:
        pass

    def describe_state_machine(self) -> ActionResult:
        arn = self._get_param("stateMachineArn")
        return self._describe_state_machine(arn)

    def describe_state_machine_alias(self) -> ActionResult:
        pass

    def _describe_state_machine(self, state_machine_arn: str) -> ActionResult:
        state_machine = self.stepfunction_backend.describe_state_machine(
            state_machine_arn
        )
        response = {
            "creationDate": state_machine.creation_date,
            "stateMachineArn": state_machine.arn,
            "definition": state_machine.definition,
            "name": state_machine.name,
            "roleArn": state_machine.roleArn,
            "status": "ACTIVE",
            "type": state_machine.type,
            "encryptionConfiguration": state_machine.encryptionConfiguration,
            "tracingConfiguration": state_machine.tracingConfiguration,
            "loggingConfiguration": state_machine.loggingConfiguration,
        }
        if state_machine.description:
            response["description"] = state_machine.description
        return ActionResult(response)

    def delete_state_machine(self) -> ActionResult:
        arn = self._get_param("stateMachineArn")
        self.stepfunction_backend.delete_state_machine(arn)
        return EmptyResult()

    def delete_state_machine_alias(self) -> ActionResult:
        pass

    def update_state_machine(self) -> ActionResult:
        arn = self._get_param("stateMachineArn")
        definition = self._get_param("definition")
        role_arn = self._get_param("roleArn")
        tracing_config = self._get_param("tracingConfiguration")
        encryption_config = self._get_param("encryptionConfiguration")
        logging_config = self._get_param("loggingConfiguration")
        publish = self._get_param("publish")
        version_description = self._get_param("versionDescription")

        if version_description and not publish:
            raise ValidationException(
                "Version description can only be set when publish is true"
            )

        state_machine = self.stepfunction_backend.update_state_machine(
            arn=arn,
            definition=definition,
            role_arn=role_arn,
            tracing_configuration=tracing_config,
            encryption_configuration=encryption_config,
            logging_configuration=logging_config,
            publish=publish,
            version_description=version_description,
        )
        response = {"updateDate": state_machine.update_date}
        if publish:
            response["stateMachineVersionArn"] = state_machine.latest_version.arn  # type: ignore
        return ActionResult(response)

    def update_state_machine_alias(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        arn = self._get_param("resourceArn")
        response = self.stepfunction_backend.list_tags_for_resource(arn)
        return ActionResult(response)

    def _validate_routing_configuration(
        self, routing_configuration: list[dict[str, Any]]
    ) -> None:
        pass

    def tag_resource(self) -> ActionResult:
        arn = self._get_param("resourceArn")
        tags = self._get_param("tags", [])
        self.stepfunction_backend.tag_resource(arn, tags)
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def start_execution(self) -> ActionResult:
        pass

    def list_executions(self) -> ActionResult:
        pass

    def describe_execution(self) -> ActionResult:
        arn = self._get_param("executionArn")
        execution = self.stepfunction_backend.describe_execution(arn)
        response = {
            "executionArn": arn,
            "input": execution.execution_input,
            "name": execution.name,
            "startDate": execution.start_date,
            "stateMachineArn": execution.state_machine_arn,
            "status": execution.status,
        }
        if execution.status in [
            ExecutionStatus.SUCCEEDED,
            ExecutionStatus.ABORTED,
            ExecutionStatus.FAILED,
        ]:
            response["stopDate"] = execution.stop_date
        if execution.status in [
            ExecutionStatus.SUCCEEDED,
            ExecutionStatus.SUCCEEDED.value,
        ]:
            if isinstance(execution.output, str):
                response["output"] = execution.output
            elif execution.output is not None:
                response["output"] = json.dumps(execution.output)
            response["outputDetails"] = execution.output_details
        if execution.error is not None:
            response["error"] = execution.error
        if execution.cause is not None:
            response["cause"] = execution.cause
        return ActionResult(response)

    def describe_state_machine_for_execution(self) -> ActionResult:
        pass

    def stop_execution(self) -> ActionResult:
        pass

    def get_execution_history(self) -> ActionResult:
        pass

    def send_task_failure(self) -> ActionResult:
        pass

    def send_task_heartbeat(self) -> ActionResult:
        pass

    def send_task_success(self) -> ActionResult:
        pass

    def list_map_runs(self) -> ActionResult:
        pass

    def describe_map_run(self) -> ActionResult:
        pass

    def update_map_run(self) -> ActionResult:
        pass

    def create_activity(self) -> ActionResult:
        name = self._get_param("name")
        tags = self._get_param("tags")
        encryption_configuration = self._get_param("encryptionConfiguration")
        activity = self.stepfunction_backend.create_activity(
            name=name, tags=tags, encryption_configuration=encryption_configuration
        )
        response = {
            "creationDate": activity.creation_date,
            "activityArn": activity.arn,
        }
        return ActionResult(response)

    def describe_activity(self) -> ActionResult:
        pass

    def delete_activity(self) -> ActionResult:
        activity_arn = self._get_param("activityArn")
        self.stepfunction_backend.delete_activity(activity_arn)
        return EmptyResult()

    def list_activities(self) -> ActionResult:
        pass
