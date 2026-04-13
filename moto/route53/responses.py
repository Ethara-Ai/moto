"""Handles Route53 API requests, invokes method and returns response."""

from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.core.utils import utcnow
from moto.route53.exceptions import InvalidChangeBatch, InvalidInput
from moto.route53.models import Route53Backend, route53_backends


class Route53(BaseResponse):
    """Handler for Route53 requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="route53")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> Route53Backend:
        return route53_backends[self.current_account][self.partition]

    def create_hosted_zone(self) -> ActionResult:
        vpcid = None
        vpcregion = None
        comment = self._get_param("HostedZoneConfig.Comment")
        private_zone = self._get_bool_param("HostedZoneConfig.PrivateZone", False)
        # It is possible to create a Private Hosted Zone without
        # associating VPC at the time of creation.
        if private_zone:
            vpcid = self._get_param("VPC.VPCId")
            vpcregion = self._get_param("VPC.VPCRegion")
        name = self._get_param("Name")
        caller_reference = self._get_param("CallerReference")
        if name[-1] != ".":
            name += "."
        delegation_set_id = self._get_param("DelegationSetId")
        new_zone = self.backend.create_hosted_zone(
            name,
            comment=comment,
            private_zone=private_zone,
            caller_reference=caller_reference,
            vpcid=vpcid,
            vpcregion=vpcregion,
            delegation_set_id=delegation_set_id,
        )
        result = {
            "HostedZone": new_zone,
            "ChangeInfo": {
                "Id": "/change/C1PA6795UKMFR9",
                "Status": "INSYNC",
                "SubmittedAt": utcnow(),
            },
            "DelegationSet": new_zone.delegation_set if not private_zone else None,
            "VPC": {
                "VPCRegion": new_zone.vpcs[0].get("vpc_region"),
                "VPCId": new_zone.vpcs[0].get("vpc_id"),
            }
            if new_zone.private_zone and new_zone.vpcs
            else None,
            "Location": f"https://route53.amazonaws.com/2013-04-01/hostedzone/{new_zone.resource_id}",
        }
        return ActionResult(result)

    def list_hosted_zones(self) -> ActionResult:
        pass

    def list_hosted_zones_by_name(self) -> ActionResult:
        pass

    def list_hosted_zones_by_vpc(self) -> ActionResult:
        pass

    def get_hosted_zone_count(self) -> ActionResult:
        pass

    def get_hosted_zone(self) -> ActionResult:
        zoneid = self._get_param("Id")
        the_zone = self.backend.get_hosted_zone(zoneid)
        result = {
            "HostedZone": the_zone,
            "DelegationSet": the_zone.delegation_set
            if not the_zone.private_zone
            else None,
            "VPCs": the_zone.vpcs if the_zone.private_zone else None,
        }
        return ActionResult(result)

    def delete_hosted_zone(self) -> ActionResult:
        zoneid = self._get_param("Id")
        self.backend.delete_hosted_zone(zoneid)
        result = {
            "ChangeInfo": {
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "INSYNC",
                "SubmittedAt": utcnow(),
            }
        }
        return ActionResult(result)

    def update_hosted_zone_comment(self) -> ActionResult:
        pass

    def get_dnssec(self) -> ActionResult:
        # TODO: implement enable/disable dnssec apis
        pass

    def associate_vpc_with_hosted_zone(self) -> ActionResult:
        pass

    def disassociate_vpc_from_hosted_zone(self) -> ActionResult:
        pass

    def change_resource_record_sets(self) -> ActionResult:
        pass

    def list_resource_record_sets(self) -> ActionResult:
        pass

    def create_health_check(self) -> ActionResult:
        caller_reference = self._get_param("CallerReference")
        config = self._get_param("HealthCheckConfig")
        health_check_args = {
            "ip_address": config.get("IPAddress"),
            "port": config.get("Port"),
            "type": config["Type"],
            "resource_path": config.get("ResourcePath"),
            "fqdn": config.get("FullyQualifiedDomainName"),
            "search_string": config.get("SearchString"),
            "request_interval": config.get("RequestInterval"),
            "failure_threshold": config.get("FailureThreshold"),
            "health_threshold": config.get("HealthThreshold"),
            "measure_latency": config.get("MeasureLatency"),
            "inverted": config.get("Inverted"),
            "disabled": config.get("Disabled"),
            "enable_sni": config.get("EnableSNI"),
            "children": config.get("ChildHealthChecks", []),
            "regions": config.get("Regions", []),
        }
        health_check = self.backend.create_health_check(
            caller_reference, health_check_args
        )
        result = {"HealthCheck": health_check}
        return ActionResult(result)

    def list_health_checks(self) -> ActionResult:
        pass

    def get_health_check(self) -> ActionResult:
        pass

    def delete_health_check(self) -> ActionResult:
        pass

    def update_health_check(self) -> ActionResult:
        pass

    def get_health_check_status(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_type = self._get_param("ResourceType")
        resource_id = self._get_param("ResourceId")
        self._validate_resource_id(resource_id, resource_type)
        tags = self.backend.list_tags_for_resource(resource_id)
        result = {
            "ResourceTagSet": {
                "ResourceType": resource_type,
                "ResourceId": resource_id,
                "Tags": [{"Key": key, "Value": value} for key, value in tags.items()],
            }
        }
        return ActionResult(result)

    def change_tags_for_resource(self) -> ActionResult:
        pass

    def list_tags_for_resources(self) -> ActionResult:
        resource_type = self._get_param("ResourceType")
        resource_ids = self._get_param("ResourceIds")
        tag_sets = self.backend.list_tags_for_resources(resource_type, resource_ids)
        result = {"ResourceTagSets": tag_sets}
        return ActionResult(result)

    def get_change(self) -> ActionResult:
        pass

    def create_query_logging_config(self) -> ActionResult:
        pass

    def list_query_logging_configs(self) -> ActionResult:
        pass

    def get_query_logging_config(self) -> ActionResult:
        pass

    def delete_query_logging_config(self) -> ActionResult:
        pass

    def list_reusable_delegation_sets(self) -> ActionResult:
        pass

    def create_reusable_delegation_set(self) -> ActionResult:
        caller_reference = self._get_param("CallerReference")
        hosted_zone_id = self._get_param("HostedZoneId")
        delegation_set = self.backend.create_reusable_delegation_set(
            caller_reference=caller_reference, hosted_zone_id=hosted_zone_id
        )
        result = {"DelegationSet": delegation_set, "Location": delegation_set.location}
        return ActionResult(result)

    def get_reusable_delegation_set(self) -> ActionResult:
        pass

    def delete_reusable_delegation_set(self) -> ActionResult:
        pass

    @staticmethod
    def _validate_resource_id(resource_id: str, resource_type: str) -> None:
        # Method extracted from https://github.com/getmoto/moto/pull/8984
        # From testing, it looks like Route53 creates ID's that are either 21 or 22 characters long
        # In practice, this error will typically appear when passing in the full ID: `/hostedzone/{id}`
        # Users should pass in {id} instead
        # NOTE: we don't know (yet) what kind of validation (if any) is in place for type_==healthcheck.
        if resource_type == "hostedzone" and len(resource_id) > 32:
            raise InvalidInput(
                f"1 validation error detected: Value '{resource_id}' at 'resourceId' failed to satisfy constraint: Member must have length less than or equal to 32"
            )
