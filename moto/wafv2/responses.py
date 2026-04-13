import json

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import GLOBAL_REGION, WAFV2Backend, wafv2_backends


class WAFV2Response(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="wafv2")

    @property
    def wafv2_backend(self) -> WAFV2Backend:
        pass

    def associate_web_acl(self) -> TYPE_RESPONSE:
        pass

    def disassociate_web_acl(self) -> TYPE_RESPONSE:
        pass

    def get_web_acl_for_resource(self) -> TYPE_RESPONSE:
        pass

    def create_web_acl(self) -> TYPE_RESPONSE:
        """https://docs.aws.amazon.com/waf/latest/APIReference/API_CreateWebACL.html (response syntax section)"""
        pass

    def delete_web_acl(self) -> TYPE_RESPONSE:
        pass

    def get_web_acl(self) -> TYPE_RESPONSE:
        pass

    def list_web_ac_ls(self) -> TYPE_RESPONSE:
        """https://docs.aws.amazon.com/waf/latest/APIReference/API_ListWebACLs.html (response syntax section)"""
        pass

    def list_rule_groups(self) -> TYPE_RESPONSE:
        pass

    def list_tags_for_resource(self) -> TYPE_RESPONSE:
        arn = self._get_param("ResourceARN")

        # select correct backend - ARN region is not indicative by itself in case of WAF for Cloudfront
        scope = "CLOUDFRONT" if arn.split(":")[5].startswith("global") else "REGIONAL"
        self.region = GLOBAL_REGION if scope == "CLOUDFRONT" else arn.split(":")[3]

        limit = self._get_int_param("Limit")
        next_marker = self._get_param("NextMarker")
        tags, next_marker = self.wafv2_backend.list_tags_for_resource(
            arn, limit=limit, next_marker=next_marker
        )
        response = {
            "TagInfoForResource": {"ResourceARN": arn, "TagList": tags},
            "NextMarker": next_marker,
        }
        response_headers = {"Content-Type": "application/json"}
        return 200, response_headers, json.dumps(response)

    def tag_resource(self) -> TYPE_RESPONSE:
        body = json.loads(self.body)
        arn = body.get("ResourceARN")

        # select correct backend - ARN region is not indicative by itself in case of WAF for Cloudfront
        scope = "CLOUDFRONT" if arn.split(":")[5].startswith("global") else "REGIONAL"
        self.region = GLOBAL_REGION if scope == "CLOUDFRONT" else arn.split(":")[3]

        tags = body.get("Tags")
        self.wafv2_backend.tag_resource(arn, tags)
        return 200, {}, "{}"

    def untag_resource(self) -> TYPE_RESPONSE:
        pass

    def update_web_acl(self) -> TYPE_RESPONSE:
        pass

    def create_ip_set(self) -> TYPE_RESPONSE:
        pass

    def delete_ip_set(self) -> TYPE_RESPONSE:
        pass

    def list_ip_sets(self) -> str:
        pass

    def get_ip_set(self) -> TYPE_RESPONSE:
        pass

    def update_ip_set(self) -> TYPE_RESPONSE:
        pass

    def put_logging_configuration(self) -> TYPE_RESPONSE:
        pass

    def get_logging_configuration(self) -> TYPE_RESPONSE:
        pass

    def list_logging_configurations(self) -> str:
        pass

    def delete_logging_configuration(self) -> TYPE_RESPONSE:
        pass

    def create_rule_group(self) -> TYPE_RESPONSE:
        pass

    def update_rule_group(self) -> TYPE_RESPONSE:
        pass

    def delete_rule_group(self) -> TYPE_RESPONSE:
        pass

    def get_rule_group(self) -> TYPE_RESPONSE:
        pass

    def create_regex_pattern_set(self) -> TYPE_RESPONSE:
        pass

    def get_regex_pattern_set(self) -> TYPE_RESPONSE:
        pass

    def update_regex_pattern_set(self) -> TYPE_RESPONSE:
        pass

    def delete_regex_pattern_set(self) -> TYPE_RESPONSE:
        pass

    def list_regex_pattern_sets(self) -> TYPE_RESPONSE:
        pass


# notes about region and scope
# --scope = CLOUDFRONT is ALWAYS us-east-1 (but we use "global" instead to differentiate between REGIONAL us-east-1)
# --scope = REGIONAL defaults to us-east-1, but could be anything if specified with --region=<anyRegion>
# region is grabbed from the auth header, NOT from the body - even with --region flag
# The CLOUDFRONT wacls in aws console are located in us-east-1 but the us-east-1 REGIONAL wacls are not included
