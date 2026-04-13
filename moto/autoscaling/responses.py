from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.ec2.utils import parse_user_data
from moto.utilities.aws_headers import amz_crc32

from .models import AutoScalingBackend, autoscaling_backends


class AutoScalingResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="autoscaling")
        self.automated_parameter_parsing = True

    @property
    def autoscaling_backend(self) -> AutoScalingBackend:
        pass

    @amz_crc32
    def call_action(self) -> TYPE_RESPONSE:
        pass

    def create_launch_configuration(self) -> ActionResult:
        params = self._get_params()
        user_data = parse_user_data(params.get("UserData"))
        self.autoscaling_backend.create_launch_configuration(
            name=params.get("LaunchConfigurationName"),  # type: ignore[arg-type]
            image_id=params.get("ImageId"),  # type: ignore[arg-type]
            key_name=params.get("KeyName"),
            ramdisk_id=params.get("RamdiskId"),  # type: ignore[arg-type]
            kernel_id=params.get("KernelId"),  # type: ignore[arg-type]
            security_groups=self._get_param("SecurityGroups", []),
            user_data=user_data,
            instance_type=params.get("InstanceType"),  # type: ignore[arg-type]
            instance_monitoring=self._get_param("InstanceMonitoring.Enabled", False),
            instance_profile_name=params.get("IamInstanceProfile"),
            spot_price=params.get("SpotPrice"),
            ebs_optimized=self._get_bool_param("EbsOptimized", False),
            associate_public_ip_address=self._get_bool_param(
                "AssociatePublicIpAddress", False
            ),
            block_device_mappings=params.get("BlockDeviceMappings"),  # type: ignore[arg-type]
            instance_id=params.get("InstanceId"),
            metadata_options=params.get("MetadataOptions"),
            classic_link_vpc_id=params.get("ClassicLinkVPCId"),
            classic_link_vpc_security_groups=params.get("ClassicLinkVPCSecurityGroups"),
        )
        return EmptyResult()

    def describe_launch_configurations(self) -> ActionResult:
        pass

    def delete_launch_configuration(self) -> ActionResult:
        launch_configurations_name = self._get_param("LaunchConfigurationName")
        self.autoscaling_backend.delete_launch_configuration(launch_configurations_name)
        return EmptyResult()

    def create_auto_scaling_group(self) -> ActionResult:
        params = self._get_params()
        self.autoscaling_backend.create_auto_scaling_group(
            name=self._get_param("AutoScalingGroupName"),
            availability_zones=self._get_param("AvailabilityZones", []),
            desired_capacity=self._get_int_param("DesiredCapacity"),
            max_size=self._get_int_param("MaxSize"),
            min_size=self._get_int_param("MinSize"),
            instance_id=self._get_param("InstanceId"),
            launch_config_name=self._get_param("LaunchConfigurationName"),
            launch_template=self._get_param("LaunchTemplate", {}),
            mixed_instances_policy=params.get("MixedInstancesPolicy"),
            vpc_zone_identifier=self._get_param("VPCZoneIdentifier"),
            default_cooldown=self._get_int_param("DefaultCooldown"),
            health_check_period=self._get_int_param("HealthCheckGracePeriod"),
            health_check_type=self._get_param("HealthCheckType"),
            load_balancers=self._get_param("LoadBalancerNames", []),
            target_group_arns=self._get_param("TargetGroupARNs", []),
            placement_group=self._get_param("PlacementGroup"),
            termination_policies=self._get_param("TerminationPolicies", []),
            tags=params.get("Tags", []),
            capacity_rebalance=self._get_bool_param("CapacityRebalance", False),
            new_instances_protected_from_scale_in=self._get_bool_param(
                "NewInstancesProtectedFromScaleIn", False
            ),
        )
        return EmptyResult()

    def put_scheduled_update_group_action(self) -> ActionResult:
        self.autoscaling_backend.put_scheduled_update_group_action(
            name=self._get_param("AutoScalingGroupName"),
            desired_capacity=self._get_int_param("DesiredCapacity"),
            max_size=self._get_int_param("MaxSize"),
            min_size=self._get_int_param("MinSize"),
            scheduled_action_name=self._get_param("ScheduledActionName"),
            start_time=self._get_param("StartTime"),
            end_time=self._get_param("EndTime"),
            recurrence=self._get_param("Recurrence"),
            timezone=self._get_param("TimeZone"),
        )
        return EmptyResult()

    def batch_put_scheduled_update_group_action(self) -> ActionResult:
        pass

    def describe_scheduled_actions(self) -> ActionResult:
        pass

    def delete_scheduled_action(self) -> ActionResult:
        pass

    def batch_delete_scheduled_action(self) -> ActionResult:
        pass

    def describe_scaling_activities(self) -> ActionResult:
        pass

    def attach_instances(self) -> ActionResult:
        pass

    def set_instance_health(self) -> ActionResult:
        pass

    def detach_instances(self) -> ActionResult:
        pass

    def attach_load_balancer_target_groups(self) -> ActionResult:
        pass

    def describe_load_balancer_target_groups(self) -> ActionResult:
        pass

    def detach_load_balancer_target_groups(self) -> ActionResult:
        pass

    def describe_auto_scaling_groups(self) -> ActionResult:
        names = self._get_param("AutoScalingGroupNames", [])
        token = self._get_param("NextToken")
        filters = self._get_param("Filters", [])
        all_groups = self.autoscaling_backend.describe_auto_scaling_groups(
            names, filters=filters
        )
        all_names = [group.name for group in all_groups]
        if token:
            start = all_names.index(token) + 1
        else:
            start = 0
        max_records = self._get_int_param("MaxRecords", 50)
        if max_records > 100:
            raise ValueError
        groups = all_groups[start : start + max_records]
        next_token = None
        if max_records and len(all_groups) > start + max_records:
            next_token = groups[-1].name
        result = {"AutoScalingGroups": groups, "NextToken": next_token}
        return ActionResult(result)

    def update_auto_scaling_group(self) -> ActionResult:
        pass

    def delete_auto_scaling_group(self) -> ActionResult:
        group_name = self._get_param("AutoScalingGroupName")
        self.autoscaling_backend.delete_auto_scaling_group(group_name)
        return EmptyResult()

    def set_desired_capacity(self) -> ActionResult:
        group_name = self._get_param("AutoScalingGroupName")
        desired_capacity = self._get_int_param("DesiredCapacity")
        self.autoscaling_backend.set_desired_capacity(group_name, desired_capacity)
        return EmptyResult()

    def create_or_update_tags(self) -> ActionResult:
        pass

    def delete_tags(self) -> ActionResult:
        pass

    def describe_auto_scaling_instances(self) -> ActionResult:
        pass

    def put_lifecycle_hook(self) -> ActionResult:
        pass

    def describe_lifecycle_hooks(self) -> ActionResult:
        pass

    def delete_lifecycle_hook(self) -> ActionResult:
        pass

    def put_scaling_policy(self) -> ActionResult:
        pass

    def describe_policies(self) -> ActionResult:
        pass

    def delete_policy(self) -> ActionResult:
        group_name = self._get_param("PolicyName")
        self.autoscaling_backend.delete_policy(group_name)
        return EmptyResult()

    def execute_policy(self) -> ActionResult:
        pass

    def attach_load_balancers(self) -> ActionResult:
        pass

    def describe_load_balancers(self) -> ActionResult:
        group_name = self._get_param("AutoScalingGroupName")
        load_balancers = self.autoscaling_backend.describe_load_balancers(group_name)
        result = {
            "LoadBalancers": [
                {"LoadBalancerName": name, "State": "Added"} for name in load_balancers
            ]
        }
        return ActionResult(result)

    def detach_load_balancers(self) -> ActionResult:
        pass

    def enter_standby(self) -> ActionResult:
        pass

    def exit_standby(self) -> ActionResult:
        pass

    def suspend_processes(self) -> ActionResult:
        pass

    def resume_processes(self) -> ActionResult:
        pass

    def set_instance_protection(self) -> ActionResult:
        pass

    def terminate_instance_in_auto_scaling_group(self) -> ActionResult:
        pass

    def describe_tags(self) -> ActionResult:
        filters = self._get_param("Filters", [])
        tags = self.autoscaling_backend.describe_tags(filters=filters)
        result = {"Tags": tags, "NextToken": None}
        return ActionResult(result)

    def enable_metrics_collection(self) -> ActionResult:
        pass

    def put_warm_pool(self) -> ActionResult:
        pass

    def describe_warm_pool(self) -> ActionResult:
        pass

    def delete_warm_pool(self) -> ActionResult:
        pass
