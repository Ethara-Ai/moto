from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class SpotFleets(EC2BaseResponse):
    def cancel_spot_fleet_requests(self) -> ActionResult:
        pass

    def describe_spot_fleet_instances(self) -> ActionResult:
        pass

    def describe_spot_fleet_requests(self) -> ActionResult:
        pass

    def modify_spot_fleet_request(self) -> ActionResult:
        pass

    def request_spot_fleet(self) -> ActionResult:
        spot_config = self._get_param("SpotFleetRequestConfig", {})
        spot_price = spot_config.get("SpotPrice")
        target_capacity = spot_config["TargetCapacity"]
        iam_fleet_role = spot_config["IamFleetRole"]
        allocation_strategy = spot_config["AllocationStrategy"]
        instance_interruption_behaviour = spot_config.get(
            "InstanceInterruptionBehavior"
        )

        launch_specs = spot_config.get("LaunchSpecifications")
        launch_template_config = self._get_param(
            "SpotFleetRequestConfig.LaunchTemplateConfigs", []
        )
        tag_specifications = spot_config.get("TagSpecifications", [])

        request = self.ec2_backend.request_spot_fleet(
            spot_price=spot_price,
            target_capacity=target_capacity,
            iam_fleet_role=iam_fleet_role,
            allocation_strategy=allocation_strategy,
            launch_specs=launch_specs,
            launch_template_config=launch_template_config,
            instance_interruption_behaviour=instance_interruption_behaviour,
            tag_specifications=tag_specifications,
        )
        return ActionResult({"SpotFleetRequestId": request.id})
