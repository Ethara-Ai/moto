from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import RedshiftBackend, redshift_backends


class RedshiftResponse(BaseResponse):
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "CreateClusterResult.Cluster.ClusterStatus": lambda _: "creating",
        "RestoreFromClusterSnapshotResult.Cluster.ClusterStatus": lambda _: "creating",
    }

    def __init__(self) -> None:
        super().__init__(service_name="redshift")
        self.automated_parameter_parsing = True

    @property
    def redshift_backend(self) -> RedshiftBackend:
        pass

    def create_cluster(self) -> ActionResult:
        cluster_kwargs = {
            "cluster_identifier": self._get_param("ClusterIdentifier"),
            "node_type": self._get_param("NodeType"),
            "master_username": self._get_param("MasterUsername"),
            "master_user_password": self._get_param("MasterUserPassword"),
            "db_name": self._get_param("DBName"),
            "cluster_type": self._get_param("ClusterType"),
            "cluster_security_groups": self._get_param("ClusterSecurityGroups", []),
            "vpc_security_group_ids": self._get_param("VpcSecurityGroupIds", []),
            "cluster_subnet_group_name": self._get_param("ClusterSubnetGroupName"),
            "availability_zone": self._get_param("AvailabilityZone"),
            "preferred_maintenance_window": self._get_param(
                "PreferredMaintenanceWindow"
            ),
            "cluster_parameter_group_name": self._get_param(
                "ClusterParameterGroupName"
            ),
            "automated_snapshot_retention_period": self._get_int_param(
                "AutomatedSnapshotRetentionPeriod"
            ),
            "port": self._get_int_param("Port"),
            "cluster_version": self._get_param("ClusterVersion"),
            "allow_version_upgrade": self._get_bool_param("AllowVersionUpgrade", True),
            "number_of_nodes": self._get_int_param("NumberOfNodes"),
            "publicly_accessible": self._get_bool_param("PubliclyAccessible", False),
            "encrypted": self._get_bool_param("Encrypted", False),
            "region_name": self.region,
            "tags": self._get_param("Tags", []),
            "iam_roles_arn": self._get_param("IamRoles", []),
            "enhanced_vpc_routing": self._get_bool_param("EnhancedVpcRouting", False),
            "kms_key_id": self._get_param("KmsKeyId"),
        }
        cluster = self.redshift_backend.create_cluster(**cluster_kwargs)
        return ActionResult({"Cluster": cluster})

    def pause_cluster(self) -> ActionResult:
        pass

    def resume_cluster(self) -> ActionResult:
        pass

    def restore_from_cluster_snapshot(self) -> ActionResult:
        pass

    def describe_clusters(self) -> ActionResult:
        cluster_identifier = self._get_param("ClusterIdentifier")
        tag_keys = self._get_param("TagKeys")
        clusters = self.redshift_backend.describe_clusters(cluster_identifier, tag_keys)

        return ActionResult({"Clusters": clusters})

    def modify_cluster(self) -> ActionResult:
        pass

    def delete_cluster(self) -> ActionResult:
        request_kwargs = {
            "cluster_identifier": self._get_param("ClusterIdentifier"),
            "final_cluster_snapshot_identifier": self._get_param(
                "FinalClusterSnapshotIdentifier"
            ),
            "skip_final_snapshot": self._get_bool_param("SkipFinalClusterSnapshot"),
        }

        cluster = self.redshift_backend.delete_cluster(**request_kwargs)

        return ActionResult({"Cluster": cluster})

    def create_cluster_subnet_group(self) -> ActionResult:
        cluster_subnet_group_name = self._get_param("ClusterSubnetGroupName")
        description = self._get_param("Description")
        subnet_ids = self._get_param("SubnetIds", [])
        tags = self._get_param("Tags", [])

        subnet_group = self.redshift_backend.create_cluster_subnet_group(
            cluster_subnet_group_name=cluster_subnet_group_name,
            description=description,
            subnet_ids=subnet_ids,
            region_name=self.region,
            tags=tags,
        )

        return ActionResult({"ClusterSubnetGroup": subnet_group})

    def describe_cluster_subnet_groups(self) -> ActionResult:
        pass

    def delete_cluster_subnet_group(self) -> ActionResult:
        pass

    def create_cluster_security_group(self) -> ActionResult:
        pass

    def describe_cluster_security_groups(self) -> ActionResult:
        pass

    def delete_cluster_security_group(self) -> ActionResult:
        pass

    def authorize_cluster_security_group_ingress(self) -> ActionResult:
        pass

    def create_cluster_parameter_group(self) -> ActionResult:
        cluster_parameter_group_name = self._get_param("ParameterGroupName")
        group_family = self._get_param("ParameterGroupFamily")
        description = self._get_param("Description")
        tags = self._get_param("Tags", [])

        parameter_group = self.redshift_backend.create_cluster_parameter_group(
            cluster_parameter_group_name, group_family, description, self.region, tags
        )

        return ActionResult({"ClusterParameterGroup": parameter_group})

    def describe_cluster_parameter_groups(self) -> ActionResult:
        pass

    def delete_cluster_parameter_group(self) -> ActionResult:
        pass

    def describe_default_cluster_parameters(self) -> ActionResult:
        pass

    def describe_cluster_parameters(self) -> ActionResult:
        pass

    def create_cluster_snapshot(self) -> ActionResult:
        cluster_identifier = self._get_param("ClusterIdentifier")
        snapshot_identifier = self._get_param("SnapshotIdentifier")
        tags = self._get_param("Tags", [])

        snapshot = self.redshift_backend.create_cluster_snapshot(
            cluster_identifier, snapshot_identifier, self.region, tags
        )
        return ActionResult({"Snapshot": snapshot})

    def describe_cluster_snapshots(self) -> ActionResult:
        cluster_identifier = self._get_param("ClusterIdentifier")
        snapshot_identifier = self._get_param("SnapshotIdentifier")
        snapshot_type = self._get_param("SnapshotType")
        snapshots = self.redshift_backend.describe_cluster_snapshots(
            cluster_identifier, snapshot_identifier, snapshot_type
        )
        return ActionResult({"Snapshots": snapshots})

    def delete_cluster_snapshot(self) -> ActionResult:
        pass

    def create_snapshot_copy_grant(self) -> ActionResult:
        pass

    def delete_snapshot_copy_grant(self) -> ActionResult:
        pass

    def describe_snapshot_copy_grants(self) -> ActionResult:
        pass

    def create_tags(self) -> ActionResult:
        resource_name = self._get_param("ResourceName")
        tags = self._get_param("Tags", [])

        self.redshift_backend.create_tags(resource_name, tags)

        return EmptyResult()

    def describe_tags(self) -> ActionResult:
        resource_name = self._get_param("ResourceName")
        resource_type = self._get_param("ResourceType")

        tagged_resources = self.redshift_backend.describe_tags(
            resource_name, resource_type
        )
        return ActionResult({"TaggedResources": tagged_resources})

    def delete_tags(self) -> ActionResult:
        pass

    def enable_snapshot_copy(self) -> ActionResult:
        pass

    def disable_snapshot_copy(self) -> ActionResult:
        pass

    def modify_snapshot_copy_retention_period(self) -> ActionResult:
        pass

    def get_cluster_credentials(self) -> ActionResult:
        pass

    def enable_logging(self) -> ActionResult:
        pass

    def disable_logging(self) -> ActionResult:
        pass

    def describe_logging_status(self) -> ActionResult:
        pass
