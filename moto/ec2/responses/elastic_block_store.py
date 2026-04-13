from moto.core.responses import ActionResult, EmptyResult

from ._base_response import EC2BaseResponse


class ElasticBlockStore(EC2BaseResponse):
    def attach_volume(self) -> ActionResult:
        volume_id = self._get_param("VolumeId")
        instance_id = self._get_param("InstanceId")
        device_path = self._get_param("Device")

        self.error_on_dryrun()

        attachment = self.ec2_backend.attach_volume(volume_id, instance_id, device_path)
        return ActionResult(
            {
                "VolumeId": attachment.volume.id,
                "InstanceId": attachment.instance.id,
                "Device": attachment.device,
                "State": "attaching",
                "AttachTime": attachment.attach_time,
            }
        )

    def copy_snapshot(self) -> ActionResult:
        pass

    def create_snapshot(self) -> ActionResult:
        volume_id = self._get_param("VolumeId")
        description = self._get_param("Description")
        tags = self._parse_tag_specification()
        snapshot_tags = tags.get("snapshot", {})

        self.error_on_dryrun()

        snapshot = self.ec2_backend.create_snapshot(volume_id, description)
        snapshot.add_tags(snapshot_tags)
        return ActionResult(snapshot)

    def create_snapshots(self) -> ActionResult:
        pass

    def create_volume(self) -> ActionResult:
        size = self._get_param("Size")
        zone = self._get_param("AvailabilityZone")
        snapshot_id = self._get_param("SnapshotId")
        volume_type = self._get_param("VolumeType")
        tags = self._parse_tag_specification()
        volume_tags = tags.get("volume", {})
        encrypted = self._get_bool_param("Encrypted", False)
        kms_key_id = self._get_param("KmsKeyId")
        iops = self._get_param("Iops")
        throughput = self._get_param("Throughput")
        multi_attach_enabled = self._get_param("MultiAttachEnabled")

        self.error_on_dryrun()

        volume = self.ec2_backend.create_volume(
            size=size,
            zone_name=zone,
            snapshot_id=snapshot_id,
            encrypted=encrypted,
            kms_key_id=kms_key_id,
            volume_type=volume_type,
            iops=iops,
            throughput=throughput,
            multi_attach_enabled=multi_attach_enabled,
        )
        volume.add_tags(volume_tags)
        return ActionResult(volume)

    def modify_volume(self) -> ActionResult:
        pass

    def describe_volumes_modifications(self) -> ActionResult:
        pass

    def delete_snapshot(self) -> ActionResult:
        pass

    def delete_volume(self) -> ActionResult:
        volume_id = self._get_param("VolumeId")

        self.error_on_dryrun()

        self.ec2_backend.delete_volume(volume_id)
        return EmptyResult()

    def describe_snapshots(self) -> ActionResult:
        pass

    def describe_volumes(self) -> ActionResult:
        filters = self._filters_from_querystring()
        volume_ids = self._get_param("VolumeIds", [])
        volumes = self.ec2_backend.describe_volumes(
            volume_ids=volume_ids, filters=filters
        )
        return ActionResult({"Volumes": volumes})

    def describe_volume_attribute(self) -> str:
        raise NotImplementedError(
            "ElasticBlockStore.describe_volume_attribute is not yet implemented"
        )

    def describe_volume_status(self) -> str:
        raise NotImplementedError(
            "ElasticBlockStore.describe_volume_status is not yet implemented"
        )

    def detach_volume(self) -> ActionResult:
        volume_id = self._get_param("VolumeId")
        instance_id = self._get_param("InstanceId")
        device_path = self._get_param("Device")

        self.error_on_dryrun()

        attachment = self.ec2_backend.detach_volume(volume_id, instance_id, device_path)
        return ActionResult(
            {
                "VolumeId": attachment.volume.id,
                "InstanceId": attachment.instance.id,
                "Device": attachment.device,
                "State": "detaching",
                "AttachTime": attachment.attach_time,
            }
        )

    def enable_volume_io(self) -> str:
        pass

    def import_volume(self) -> str:
        pass

    def describe_snapshot_attribute(self) -> ActionResult:
        pass

    def modify_snapshot_attribute(self) -> ActionResult:
        pass

    def modify_volume_attribute(self) -> str:
        pass

    def reset_snapshot_attribute(self) -> str:
        pass

    def modify_ebs_default_kms_key_id(self) -> ActionResult:
        pass
