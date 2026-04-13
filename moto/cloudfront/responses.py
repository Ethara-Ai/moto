from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import CloudFrontBackend, cloudfront_backends


class CloudFrontResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="cloudfront")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> CloudFrontBackend:
        return cloudfront_backends[self.current_account][self.partition]

    def _get_action(self) -> str:
        # This is needed because the uri matcher doesn't take queryargs into account
        action = super()._get_action()
        if action == "CreateDistribution" and "WithTags" in self.querystring:
            action = "CreateDistributionWithTags"
        elif action is None and "Operation" in self.querystring:
            op_to_action = {"Tag": "TagResource", "Untag": "UntagResource"}
            operation = self.querystring.get("Operation")[0]
            action = op_to_action.get(operation, action)
        return action

    def create_distribution(self) -> ActionResult:
        pass

    def create_distribution_with_tags(self) -> ActionResult:
        pass

    def list_distributions(self) -> ActionResult:
        pass

    def delete_distribution(self) -> ActionResult:
        pass

    def get_distribution(self) -> ActionResult:
        pass

    def get_distribution_config(self) -> ActionResult:
        pass

    def update_distribution(self) -> ActionResult:
        pass

    def create_invalidation(self) -> ActionResult:
        pass

    def list_invalidations(self) -> ActionResult:
        pass

    def get_invalidation(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource = self._get_param("Resource")
        tags = self.backend.list_tags_for_resource(resource=resource)["Tags"]
        result = {"Tags": {"Items": tags}}
        return ActionResult(result)

    def tag_resource(self) -> ActionResult:
        resource = self._get_param("Resource")
        tags = self._get_param("Tags.Items", [])
        self.backend.tag_resource(resource=resource, tags=tags)
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def create_origin_access_control(self) -> ActionResult:
        pass

    def get_origin_access_control(self) -> ActionResult:
        pass

    def list_origin_access_controls(self) -> ActionResult:
        pass

    def update_origin_access_control(self) -> ActionResult:
        pass

    def delete_origin_access_control(self) -> ActionResult:
        pass

    def create_public_key(self) -> ActionResult:
        pass

    def get_public_key(self) -> ActionResult:
        pass

    def delete_public_key(self) -> ActionResult:
        pass

    def list_public_keys(self) -> ActionResult:
        pass

    def create_key_group(self) -> ActionResult:
        pass

    def get_key_group(self) -> ActionResult:
        pass

    def list_key_groups(self) -> ActionResult:
        pass
