from collections import defaultdict
from typing import Any

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .exceptions import DuplicateTagKeysError, LoadBalancerNotFoundError
from .models import ELBBackend, LoadBalancer, elb_backends
from .policies import Policy


def transform_dict(data: dict[str, str]) -> list[dict[str, str]]:
    pass


def transform_tuple_list(data: list[tuple[str, str]]) -> list[dict[str, str]]:
    pass


def transform_policies(policies: list[Policy]) -> dict[str, Any]:
    pass


class ELBResponse(BaseResponse):
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "DescribeAccessPointsOutput.LoadBalancerDescriptions.LoadBalancerDescription.Policies": transform_policies,
        "DescribeLoadBalancerAttributesOutput.LoadBalancerAttributes.AdditionalAttributes": transform_tuple_list,
        "DescribeTagsOutput.TagDescriptions.TagDescription.Tags": transform_dict,
        "ModifyLoadBalancerAttributesOutput.LoadBalancerAttributes.AdditionalAttributes": transform_tuple_list,
    }

    def __init__(self) -> None:
        super().__init__(service_name="elb")
        self.automated_parameter_parsing = True

    @property
    def elb_backend(self) -> ELBBackend:
        pass

    def create_load_balancer(self) -> ActionResult:
        load_balancer_name = self._get_param("LoadBalancerName")
        availability_zones = self._get_param("AvailabilityZones", [])
        ports = self._get_param("Listeners", [])
        scheme = self._get_param("Scheme")
        subnets = self._get_param("Subnets", [])
        security_groups = self._get_param("SecurityGroups", [])
        tags = self._get_param("Tags", [])
        load_balancer = self.elb_backend.create_load_balancer(
            name=load_balancer_name,
            zones=availability_zones,
            ports=ports,
            scheme=scheme,
            subnets=subnets,
            security_groups=security_groups,
        )
        self._add_tags(load_balancer, tags)
        result = {"DNSName": load_balancer.dns_name}
        return ActionResult(result)

    def create_load_balancer_listeners(self) -> ActionResult:
        pass

    def describe_load_balancers(self) -> ActionResult:
        names = self._get_param("LoadBalancerNames", [])
        all_load_balancers = list(self.elb_backend.describe_load_balancers(names))
        marker = self._get_param("Marker")
        all_names = [balancer.name for balancer in all_load_balancers]
        if marker:
            start = all_names.index(marker) + 1
        else:
            start = 0
        page_size = self._get_int_param(
            "PageSize", 50
        )  # the default is 400, but using 50 to make testing easier
        load_balancers_resp = all_load_balancers[start : start + page_size]
        next_marker = None
        if len(all_load_balancers) > start + page_size:
            next_marker = load_balancers_resp[-1].name

        result = {
            "LoadBalancerDescriptions": load_balancers_resp,
            "NextMarker": next_marker,
        }
        return ActionResult(result)

    def delete_load_balancer_listeners(self) -> ActionResult:
        pass

    def delete_load_balancer(self) -> ActionResult:
        load_balancer_name = self._get_param("LoadBalancerName")
        self.elb_backend.delete_load_balancer(load_balancer_name)
        return EmptyResult()

    def delete_load_balancer_policy(self) -> ActionResult:
        pass

    def apply_security_groups_to_load_balancer(self) -> ActionResult:
        pass

    def configure_health_check(self) -> ActionResult:
        check = self.elb_backend.configure_health_check(
            load_balancer_name=self._get_param("LoadBalancerName"),
            timeout=self._get_param("HealthCheck.Timeout"),
            healthy_threshold=self._get_param("HealthCheck.HealthyThreshold"),
            unhealthy_threshold=self._get_param("HealthCheck.UnhealthyThreshold"),
            interval=self._get_param("HealthCheck.Interval"),
            target=self._get_param("HealthCheck.Target"),
        )
        result = {"HealthCheck": check}
        return ActionResult(result)

    def register_instances_with_load_balancer(self) -> ActionResult:
        pass

    def set_load_balancer_listener_ssl_certificate(self) -> ActionResult:
        pass

    def deregister_instances_from_load_balancer(self) -> ActionResult:
        pass

    def describe_load_balancer_attributes(self) -> ActionResult:
        pass

    def modify_load_balancer_attributes(self) -> ActionResult:
        pass

    def create_load_balancer_policy(self) -> ActionResult:
        load_balancer_name = self._get_param("LoadBalancerName")

        policy_name = self._get_param("PolicyName")
        policy_type_name = self._get_param("PolicyTypeName")
        policy_attrs = self._get_param("PolicyAttributes", [])

        self.elb_backend.create_load_balancer_policy(
            load_balancer_name, policy_name, policy_type_name, policy_attrs
        )
        return EmptyResult()

    def create_app_cookie_stickiness_policy(self) -> ActionResult:
        pass

    def create_lb_cookie_stickiness_policy(self) -> ActionResult:
        pass

    def set_load_balancer_policies_of_listener(self) -> ActionResult:
        pass

    def set_load_balancer_policies_for_backend_server(self) -> ActionResult:
        load_balancer_name = self._get_param("LoadBalancerName")
        load_balancer = self.elb_backend.get_load_balancer(load_balancer_name)
        instance_port = self._get_int_param("InstancePort")

        mb_backend = [
            b for b in load_balancer.backends if int(b.instance_port) == instance_port
        ]
        if mb_backend:
            policies = self._get_param("PolicyNames", [])
            self.elb_backend.set_load_balancer_policies_for_backend_server(
                load_balancer_name, instance_port, policies
            )
        # else: explode?

        return EmptyResult()

    def describe_load_balancer_policies(self) -> ActionResult:
        pass

    def describe_instance_health(self) -> ActionResult:
        pass

    def add_tags(self) -> ActionResult:
        load_balancer_names = self._get_param("LoadBalancerNames", [])
        tags = self._get_param("Tags", [])
        for load_balancer_name in load_balancer_names:
            elb = self.elb_backend.get_load_balancer(load_balancer_name)
            if not elb:
                raise LoadBalancerNotFoundError(load_balancer_name)
            self._add_tags(elb, tags)
        return EmptyResult()

    def remove_tags(self) -> ActionResult:
        pass

    def describe_tags(self) -> ActionResult:
        load_balancer_names = self._get_param("LoadBalancerNames", [])
        elbs = []
        for load_balancer_name in load_balancer_names:
            elb = self.elb_backend.get_load_balancer(load_balancer_name)
            if not elb:
                raise LoadBalancerNotFoundError(load_balancer_name)
            elbs.append(elb)
        result = {
            "TagDescriptions": [
                {"LoadBalancerName": elb.name, "Tags": elb.tags} for elb in elbs
            ]
        }
        return ActionResult(result)

    def _add_tags(self, elb: LoadBalancer, tags: list[dict[str, str]]) -> None:
        tag_keys = [t["Key"] for t in tags]
        count_dict = {}
        for i in tag_keys:
            count_dict[i] = tag_keys.count(i)

        counts = sorted(count_dict.items(), key=lambda i: i[1], reverse=True)

        if counts and counts[0][1] > 1:
            # We have dupes...
            raise DuplicateTagKeysError(counts[0])

        for tag in tags:
            elb.add_tag(tag["Key"], tag["Value"])

    def enable_availability_zones_for_load_balancer(self) -> ActionResult:
        pass

    def disable_availability_zones_for_load_balancer(self) -> ActionResult:
        pass

    def attach_load_balancer_to_subnets(self) -> ActionResult:
        pass

    def detach_load_balancer_from_subnets(self) -> ActionResult:
        pass
