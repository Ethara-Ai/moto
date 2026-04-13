from typing import Any

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import ParameterNotFound, ValidationException
from .models import SimpleSystemManagerBackend, ssm_backends


class SimpleSystemManagerResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="ssm")

    @property
    def ssm_backend(self) -> SimpleSystemManagerBackend:
        pass

    def create_document(self) -> ActionResult:
        content = self._get_param("Content")
        requires = self._get_param("Requires")
        attachments = self._get_param("Attachments")
        name = self._get_param("Name")
        version_name = self._get_param("VersionName")
        document_type = self._get_param("DocumentType")
        document_format = self._get_param("DocumentFormat", "JSON")
        target_type = self._get_param("TargetType")
        tags = self._get_param("Tags")

        document = self.ssm_backend.create_document(
            content=content,
            requires=requires,
            attachments=attachments,
            name=name,
            version_name=version_name,
            document_type=document_type,
            document_format=document_format,
            target_type=target_type,
            tags=tags,
        )

        return ActionResult({"DocumentDescription": document.describe(tags=tags)})

    def delete_document(self) -> ActionResult:
        name = self._get_param("Name")
        document_version = self._get_param("DocumentVersion")
        version_name = self._get_param("VersionName")
        force = self._get_param("Force", False)
        self.ssm_backend.delete_document(
            name=name,
            document_version=document_version,
            version_name=version_name,
            force=force,
        )

        return EmptyResult()

    def get_document(self) -> ActionResult:
        pass

    def describe_document(self) -> ActionResult:
        pass

    def update_document(self) -> ActionResult:
        pass

    def update_document_default_version(self) -> ActionResult:
        pass

    def list_documents(self) -> ActionResult:
        pass

    def describe_document_permission(self) -> ActionResult:
        pass

    def modify_document_permission(self) -> ActionResult:
        pass

    def delete_parameter(self) -> ActionResult:
        name = self._get_param("Name")
        self.ssm_backend.delete_parameter(name)
        return EmptyResult()

    def delete_parameters(self) -> ActionResult:
        pass

    def get_parameter(self) -> ActionResult:
        name = self._get_param("Name")
        with_decryption = self._get_param("WithDecryption")

        if (
            name.startswith("/aws/reference/secretsmanager/")
            and with_decryption is not True
        ):
            raise ValidationException(
                "WithDecryption flag must be True for retrieving a Secret Manager secret."
            )

        result = self.ssm_backend.get_parameter(name)

        if result is None:
            raise ParameterNotFound(f"Parameter {name} not found.")

        response = {"Parameter": result.response_object(with_decryption, self.region)}
        return ActionResult(response)

    def get_parameters(self) -> ActionResult:
        names = self._get_param("Names")
        with_decryption = self._get_param("WithDecryption")

        result = self.ssm_backend.get_parameters(names)

        response: dict[str, Any] = {"Parameters": [], "InvalidParameters": []}

        for parameter in result.values():
            param_data = parameter.response_object(with_decryption, self.region)
            response["Parameters"].append(param_data)

        valid_param_names = [name for name, parameter in result.items()]
        for name in names:
            if name not in valid_param_names:
                response["InvalidParameters"].append(name)
        return ActionResult(response)

    def get_parameters_by_path(self) -> ActionResult:
        pass

    def describe_parameters(self) -> ActionResult:
        pass

    def put_parameter(self) -> ActionResult:
        name = self._get_param("Name")
        description = self._get_param("Description")
        value = self._get_param("Value")
        type_ = self._get_param("Type")
        allowed_pattern = self._get_param("AllowedPattern")
        keyid = self._get_param("KeyId")
        overwrite = self._get_param("Overwrite", False)
        tags = self._get_param("Tags")
        data_type = self._get_param("DataType", "text")
        tier = self._get_param("Tier")
        policies = self._get_param("Policies")

        param = self.ssm_backend.put_parameter(
            name,
            description,
            value,
            type_,
            allowed_pattern,
            keyid,
            overwrite,
            tags,
            data_type,
            tier=tier,
            policies=policies,
        )

        response = {"Version": param.version, "Tier": param.tier}
        return ActionResult(response)

    def get_parameter_history(self) -> ActionResult:
        pass

    def label_parameter_version(self) -> ActionResult:
        pass

    def unlabel_parameter_version(self) -> ActionResult:
        pass

    def add_tags_to_resource(self) -> ActionResult:
        resource_id = self._get_param("ResourceId")
        resource_type = self._get_param("ResourceType")
        tags = {t["Key"]: t["Value"] for t in self._get_param("Tags")}
        self.ssm_backend.add_tags_to_resource(
            resource_type=resource_type, resource_id=resource_id, tags=tags
        )
        return EmptyResult()

    def remove_tags_from_resource(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_id = self._get_param("ResourceId")
        resource_type = self._get_param("ResourceType")
        tags = self.ssm_backend.list_tags_for_resource(
            resource_type=resource_type, resource_id=resource_id
        )
        tag_list = [{"Key": k, "Value": v} for (k, v) in tags.items()]
        response = {"TagList": tag_list}
        return ActionResult(response)

    def send_command(self) -> ActionResult:
        pass

    def list_commands(self) -> ActionResult:
        pass

    def get_command_invocation(self) -> ActionResult:
        pass

    def create_maintenance_window(self) -> ActionResult:
        pass

    def get_maintenance_window(self) -> ActionResult:
        pass

    def register_target_with_maintenance_window(self) -> ActionResult:
        pass

    def describe_maintenance_window_targets(self) -> ActionResult:
        pass

    def deregister_target_from_maintenance_window(self) -> ActionResult:
        pass

    def describe_maintenance_windows(self) -> ActionResult:
        pass

    def delete_maintenance_window(self) -> ActionResult:
        pass

    def create_patch_baseline(self) -> ActionResult:
        pass

    def describe_patch_baselines(self) -> ActionResult:
        pass

    def delete_patch_baseline(self) -> ActionResult:
        pass

    def register_task_with_maintenance_window(self) -> ActionResult:
        pass

    def describe_maintenance_window_tasks(self) -> ActionResult:
        pass

    def deregister_task_from_maintenance_window(self) -> ActionResult:
        pass

    def get_patch_baseline_for_patch_group(self) -> ActionResult:
        pass

    def deregister_patch_baseline_for_patch_group(self) -> ActionResult:
        pass

    def register_patch_baseline_for_patch_group(self) -> ActionResult:
        pass
