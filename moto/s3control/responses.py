from typing import Any

from moto.core.responses import (
    ActionResult,
    BaseResponse,
    EmptyResult,
)

from .models import S3ControlBackend, s3control_backends


class S3ControlResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="s3control")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> S3ControlBackend:
        return s3control_backends[self.current_account][self.partition]

    def get_public_access_block(self) -> ActionResult:
        pass

    def put_public_access_block(self) -> EmptyResult:
        pass

    def delete_public_access_block(self) -> EmptyResult:
        pass

    def create_access_point(self) -> ActionResult:
        account_id = self._get_param("AccountId")
        name = self._get_param("Name")
        bucket = self._get_param("Bucket")
        vpc_configuration = self._get_param("VpcConfiguration")
        public_access_block_configuration = self._get_param(
            "PublicAccessBlockConfiguration"
        )
        access_point = self.backend.create_access_point(
            account_id=account_id,
            name=name,
            bucket=bucket,
            vpc_configuration=vpc_configuration,
            public_access_block_configuration=public_access_block_configuration,
        )
        return ActionResult(
            {
                "AccessPointArn": access_point.arn,
                "Alias": access_point.alias,
            }
        )

    def get_access_point(self) -> ActionResult:
        pass

    def delete_access_point(self) -> EmptyResult:
        account_id = self._get_param("AccountId")
        name = self._get_param("Name")
        self.backend.delete_access_point(account_id=account_id, name=name)
        return EmptyResult()

    def put_access_point_policy(self) -> EmptyResult:
        pass

    def get_access_point_policy(self) -> ActionResult:
        pass

    def delete_access_point_policy(self) -> EmptyResult:
        pass

    def get_access_point_policy_status(self) -> ActionResult:
        pass

    def put_storage_lens_configuration(self) -> EmptyResult:
        pass

    def get_storage_lens_configuration(self) -> ActionResult:
        pass

    def delete_storage_lens_configuration(self) -> EmptyResult:
        pass

    def list_storage_lens_configurations(self) -> ActionResult:
        pass

    def put_storage_lens_configuration_tagging(self) -> EmptyResult:
        pass

    def get_storage_lens_configuration_tagging(self) -> ActionResult:
        pass

    def list_access_points(self) -> ActionResult:
        pass

    def create_multi_region_access_point(self) -> ActionResult:
        pass

    def delete_multi_region_access_point(self) -> ActionResult:
        pass

    def describe_multi_region_access_point_operation(self) -> ActionResult:
        pass

    def get_multi_region_access_point(self) -> ActionResult:
        pass

    def get_multi_region_access_point_policy(self) -> ActionResult:
        pass

    def get_multi_region_access_point_policy_status(self) -> ActionResult:
        pass

    def list_multi_region_access_points(self) -> ActionResult:
        pass

    def put_multi_region_access_point_policy(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_arn = self._get_param("ResourceArn")
        tags = self.backend.list_tags_for_resource(resource_arn)
        return ActionResult(result={"Tags": tags})

    def tag_resource(self) -> EmptyResult:
        resource_arn = self._get_param("ResourceArn")
        tags = self._get_param("Tags", [])
        self.backend.tag_resource(resource_arn, tags=tags)
        return EmptyResult()

    def untag_resource(self) -> EmptyResult:
        pass
