from moto.core.parse import XFormedDict
from moto.core.responses import ActionResult, BaseResponse, EmptyResult, PaginatedResult
from moto.ec2.models import ec2_backends

from .exceptions import DBParameterGroupNotFoundError
from .models import RDSBackend, rds_backends


class RDSResponse(BaseResponse):
    PROTOCOL_PARSER_MAP_TYPE = XFormedDict

    def __init__(self) -> None:
        super().__init__(service_name="rds")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> RDSBackend:
        return rds_backends[self.current_account][self.region]

    @property
    def global_backend(self) -> RDSBackend:
        """Return backend instance of the region that stores Global Clusters"""
        pass

    def create_db_instance(self) -> ActionResult:
        db_kwargs = self.params
        database = self.backend.create_db_instance(db_kwargs)
        result = {"DBInstance": database}
        return ActionResult(result)

    def create_db_instance_read_replica(self) -> ActionResult:
        db_kwargs = self.params
        database = self.backend.create_db_instance_read_replica(db_kwargs)
        result = {"DBInstance": database}
        return ActionResult(result)

    def describe_db_instances(self) -> ActionResult:
        db_instance_identifier = self.params.get("DBInstanceIdentifier")
        filters = self.params.get("Filters", [])
        filter_dict = {f["Name"]: f["Values"] for f in filters}
        db_instances = list(
            self.backend.describe_db_instances(
                db_instance_identifier, filters=filter_dict
            )
        )
        result = {"DBInstances": db_instances}
        return PaginatedResult(result)

    def modify_db_instance(self) -> ActionResult:
        pass

    def delete_db_instance(self) -> ActionResult:
        db_snapshot_name = self.params.get("FinalDBSnapshotIdentifier")
        if db_snapshot_name is not None:
            self.backend.validate_db_snapshot_identifier(
                db_snapshot_name, parameter_name="FinalDBSnapshotIdentifier"
            )
        database = self.backend.delete_db_instance(**self.params)
        result = {"DBInstance": database}
        return ActionResult(result)

    def reboot_db_instance(self) -> ActionResult:
        pass

    def create_db_snapshot(self) -> ActionResult:
        self.backend.validate_db_snapshot_identifier(
            self.params["DBSnapshotIdentifier"],
            parameter_name="DBSnapshotIdentifier",
        )
        snapshot = self.backend.create_db_snapshot(**self.params)
        result = {"DBSnapshot": snapshot}
        return ActionResult(result)

    def create_db_shard_group(self) -> ActionResult:
        pass

    def describe_db_shard_groups(self) -> ActionResult:
        pass

    def copy_db_snapshot(self) -> ActionResult:
        pass

    def describe_db_snapshots(self) -> ActionResult:
        db_instance_identifier = self.params.get("DBInstanceIdentifier")
        db_snapshot_identifier = self.params.get("DBSnapshotIdentifier")
        snapshot_type = self.params.get("SnapshotType")
        filters = self.params.get("Filters", [])
        filter_dict = {f["Name"]: f["Values"] for f in filters}
        snapshots = self.backend.describe_db_snapshots(
            db_instance_identifier, db_snapshot_identifier, snapshot_type, filter_dict
        )
        result = {"DBSnapshots": snapshots}
        return ActionResult(result)

    def promote_read_replica(self) -> ActionResult:
        pass

    def delete_db_snapshot(self) -> ActionResult:
        db_snapshot_identifier = self.params.get("DBSnapshotIdentifier")
        snapshot = self.backend.delete_db_snapshot(db_snapshot_identifier)
        result = {"DBSnapshot": snapshot}
        return ActionResult(result)

    def restore_db_instance_from_db_snapshot(self) -> ActionResult:
        pass

    def restore_db_instance_to_point_in_time(self) -> ActionResult:
        pass

    def restore_db_cluster_to_point_in_time(self) -> ActionResult:
        pass

    def failover_db_cluster(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        arn = self.params.get("ResourceName")
        tags = self.backend.list_tags_for_resource(arn)
        result = {"TagList": tags}
        return ActionResult(result)

    def add_tags_to_resource(self) -> ActionResult:
        arn = self.params.get("ResourceName")
        tags = self.params.get("Tags", [])
        self.backend.add_tags_to_resource(arn, tags)
        return EmptyResult()

    def remove_tags_from_resource(self) -> ActionResult:
        pass

    def stop_db_instance(self) -> ActionResult:
        pass

    def start_db_instance(self) -> ActionResult:
        pass

    def create_db_security_group(self) -> ActionResult:
        group_name = self.params.get("DBSecurityGroupName")
        description = self.params.get("DBSecurityGroupDescription")
        tags = self.params.get("Tags", [])
        security_group = self.backend.create_db_security_group(
            group_name, description, tags
        )
        result = {"DBSecurityGroup": security_group}
        return ActionResult(result)

    def describe_db_security_groups(self) -> ActionResult:
        pass

    def delete_db_security_group(self) -> ActionResult:
        pass

    def authorize_db_security_group_ingress(self) -> ActionResult:
        pass

    def create_db_subnet_group(self) -> ActionResult:
        pass

    def describe_db_subnet_groups(self) -> ActionResult:
        pass

    def modify_db_subnet_group(self) -> ActionResult:
        pass

    def delete_db_subnet_group(self) -> ActionResult:
        pass

    def create_option_group(self) -> ActionResult:
        pass

    def delete_option_group(self) -> ActionResult:
        pass

    def describe_option_groups(self) -> ActionResult:
        pass

    def describe_option_group_options(self) -> ActionResult:
        pass

    def modify_option_group(self) -> ActionResult:
        pass

    def create_db_parameter_group(self) -> ActionResult:
        kwargs = self.params
        db_parameter_group = self.backend.create_db_parameter_group(kwargs)
        result = {"DBParameterGroup": db_parameter_group}
        return ActionResult(result)

    def copy_db_parameter_group(self) -> ActionResult:
        pass

    def describe_db_parameter_groups(self) -> ActionResult:
        pass

    def modify_db_parameter_group(self) -> ActionResult:
        pass

    def modify_db_cluster_parameter_group(self) -> ActionResult:
        pass

    def describe_db_parameters(self) -> ActionResult:
        pass

    def delete_db_parameter_group(self) -> ActionResult:
        name = self.params["DBParameterGroupName"]
        db_parameter_group = self.backend.delete_db_parameter_group(name)
        return ActionResult(db_parameter_group)

    def describe_db_cluster_parameters(self) -> ActionResult:
        pass

    def create_db_cluster(self) -> ActionResult:
        kwargs = self.params
        cluster = self.backend.create_db_cluster(kwargs)
        result = {"DBCluster": cluster}
        return ActionResult(result)

    def modify_db_cluster(self) -> ActionResult:
        pass

    def describe_db_clusters(self) -> ActionResult:
        _id = self.params.get("DBClusterIdentifier")
        filters = self.params.get("Filters", [])
        filter_dict = {f["Name"]: f["Values"] for f in filters}
        clusters = self.backend.describe_db_clusters(
            db_cluster_identifier=_id, filters=filter_dict
        )
        result = {"DBClusters": clusters}
        return ActionResult(result)

    def delete_db_cluster(self) -> ActionResult:
        pass

    def start_db_cluster(self) -> ActionResult:
        pass

    def stop_db_cluster(self) -> ActionResult:
        pass

    def create_db_cluster_snapshot(self) -> ActionResult:
        snapshot = self.backend.create_db_cluster_snapshot(**self.params)
        result = {"DBClusterSnapshot": snapshot}
        return ActionResult(result)

    def copy_db_cluster_snapshot(self) -> ActionResult:
        pass

    def describe_db_cluster_snapshots(self) -> ActionResult:
        pass

    def delete_db_cluster_snapshot(self) -> ActionResult:
        pass

    def restore_db_cluster_from_snapshot(self) -> ActionResult:
        pass

    def start_export_task(self) -> ActionResult:
        pass

    def cancel_export_task(self) -> ActionResult:
        pass

    def describe_export_tasks(self) -> ActionResult:
        pass

    def create_event_subscription(self) -> ActionResult:
        pass

    def delete_event_subscription(self) -> ActionResult:
        pass

    def describe_event_subscriptions(self) -> ActionResult:
        pass

    def describe_orderable_db_instance_options(self) -> ActionResult:
        pass

    def describe_global_clusters(self) -> ActionResult:
        pass

    def create_global_cluster(self) -> ActionResult:
        pass

    def delete_global_cluster(self) -> ActionResult:
        pass

    def remove_from_global_cluster(self) -> ActionResult:
        pass

    def create_db_cluster_parameter_group(self) -> ActionResult:
        pass

    def describe_db_cluster_parameter_groups(self) -> ActionResult:
        pass

    def delete_db_cluster_parameter_group(self) -> ActionResult:
        pass

    def copy_db_cluster_parameter_group(self) -> ActionResult:
        pass

    def promote_read_replica_db_cluster(self) -> ActionResult:
        pass

    def describe_db_snapshot_attributes(self) -> ActionResult:
        pass

    def modify_db_snapshot_attribute(self) -> ActionResult:
        pass

    def describe_db_cluster_snapshot_attributes(self) -> ActionResult:
        pass

    def modify_db_cluster_snapshot_attribute(self) -> ActionResult:
        pass

    def describe_db_proxies(self) -> ActionResult:
        pass

    def create_db_proxy(self) -> ActionResult:
        pass

    def register_db_proxy_targets(self) -> ActionResult:
        pass

    def deregister_db_proxy_targets(self) -> ActionResult:
        pass

    def describe_db_proxy_targets(self) -> ActionResult:
        pass

    def delete_db_proxy(self) -> ActionResult:
        pass

    def describe_db_proxy_target_groups(self) -> ActionResult:
        pass

    def modify_db_proxy_target_group(self) -> ActionResult:
        pass

    def describe_db_instance_automated_backups(self) -> ActionResult:
        pass

    def describe_events(self) -> ActionResult:
        pass

    def describe_db_log_files(self) -> ActionResult:
        pass

    def create_blue_green_deployment(self) -> ActionResult:
        pass

    def describe_blue_green_deployments(self) -> ActionResult:
        pass

    def switchover_blue_green_deployment(self) -> ActionResult:
        pass

    def delete_blue_green_deployment(self) -> ActionResult:
        pass

    def add_role_to_db_instance(self) -> ActionResult:
        pass

    def add_role_to_db_cluster(self) -> ActionResult:
        pass
