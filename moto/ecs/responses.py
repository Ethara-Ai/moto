from __future__ import annotations

import json

from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.core.utils import camelcase_to_underscores

from .models import EC2ContainerServiceBackend, ecs_backends

DESCRIBE_CLUSTERS_TAGS = "DescribeClustersResponse.clusters.Cluster.tags"
DESCRIBE_SERVICES_TAGS = "DescribeServicesResponse.services.Service.tags"
DESCRIBE_TASKS_TAGS = "DescribeTasksResponse.tasks.Task.tags"
DESCRIBE_TASK_SETS_TAGS = "DescribeTaskSetsResponse.taskSets.TaskSet.tags"


# ContainerInstance.Attribute is a multi-field structure (name, value, targetType, targetId),
# but is currently stored as a dictionary (key=name, value=value) on the Moto ECS backend.
# For now, we use this transformer to convert the attributes dictionary into a data structure
# that matches the AWS spec.
# TODO: model ContainerInstance.Attribute properly on the backend and remove this transformer.
def format_attributes(attributes: dict[str, str] | None) -> list[dict[str, str]] | None:
    pass


class EC2ContainerServiceResponse(BaseResponse):
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "DescribeContainerInstancesResponse.containerInstances.ContainerInstance.attributes": format_attributes,
        "RegisterContainerInstanceResponse.containerInstance.attributes": format_attributes,
    }

    def __init__(self) -> None:
        super().__init__(service_name="ecs")
        self.automated_parameter_parsing = True

    @property
    def ecs_backend(self) -> EC2ContainerServiceBackend:
        pass

    def create_capacity_provider(self) -> ActionResult:
        pass

    def create_cluster(self) -> ActionResult:
        cluster_name = self._get_param("clusterName")
        tags = self._get_param("tags")
        settings = self._get_param("settings")
        configuration = self._get_param("configuration")
        capacity_providers = self._get_param("capacityProviders")
        default_capacity_provider_strategy = self._get_param(
            "defaultCapacityProviderStrategy"
        )
        service_connect_defaults = self._get_param("serviceConnectDefaults")
        if cluster_name is None:
            cluster_name = "default"
        cluster = self.ecs_backend.create_cluster(
            cluster_name,
            tags,
            settings,
            configuration,
            capacity_providers,
            default_capacity_provider_strategy,
            service_connect_defaults=service_connect_defaults,
        )
        return ActionResult({"cluster": cluster})

    def list_clusters(self) -> ActionResult:
        pass

    def update_cluster(self) -> ActionResult:
        pass

    def put_cluster_capacity_providers(self) -> ActionResult:
        pass

    def delete_capacity_provider(self) -> ActionResult:
        pass

    def update_capacity_provider(self) -> ActionResult:
        pass

    def describe_capacity_providers(self) -> ActionResult:
        pass

    def describe_clusters(self) -> ActionResult:
        cluster_names = self._get_param("clusters", [])
        clusters, failures = self.ecs_backend.describe_clusters(cluster_names)
        include = self._get_param("include", [])
        if "TAGS" in include:
            self._include_in_response(DESCRIBE_CLUSTERS_TAGS)
        else:
            self._exclude_from_response(DESCRIBE_CLUSTERS_TAGS)
        result = {
            "clusters": clusters,
            "failures": failures,
        }
        return ActionResult(result)

    def delete_cluster(self) -> ActionResult:
        cluster_str = self._get_param("cluster")
        cluster = self.ecs_backend.delete_cluster(cluster_str)
        return ActionResult({"cluster": cluster})

    def register_task_definition(self) -> ActionResult:
        family = self._get_param("family")
        container_definitions = self._get_param("containerDefinitions")
        volumes = self._get_param("volumes")
        tags = self._get_param("tags")
        network_mode = self._get_param("networkMode")
        placement_constraints = self._get_param("placementConstraints")
        requires_compatibilities = self._get_param("requiresCompatibilities")
        cpu = self._get_param("cpu")
        memory = self._get_param("memory")
        task_role_arn = self._get_param("taskRoleArn")
        execution_role_arn = self._get_param("executionRoleArn")
        proxy_configuration = self._get_param("proxyConfiguration")
        inference_accelerators = self._get_param("inferenceAccelerators")
        runtime_platform = self._get_param("runtimePlatform")
        ipc_mode = self._get_param("ipcMode")
        pid_mode = self._get_param("pidMode")
        ephemeral_storage = self._get_param("ephemeralStorage")

        task_definition = self.ecs_backend.register_task_definition(
            family,
            container_definitions,
            volumes=volumes,
            network_mode=network_mode,
            tags=tags,
            placement_constraints=placement_constraints,
            requires_compatibilities=requires_compatibilities,
            cpu=cpu,
            memory=memory,
            task_role_arn=task_role_arn,
            execution_role_arn=execution_role_arn,
            proxy_configuration=proxy_configuration,
            inference_accelerators=inference_accelerators,
            runtime_platform=runtime_platform,
            ipc_mode=ipc_mode,
            pid_mode=pid_mode,
            ephemeral_storage=ephemeral_storage,
        )
        return ActionResult({"taskDefinition": task_definition})

    def list_task_definitions(self) -> ActionResult:
        family_prefix = self._get_param("familyPrefix")
        status = self._get_param("status", "ACTIVE")
        task_definition_arns = self.ecs_backend.list_task_definitions(
            family_prefix, status
        )
        return ActionResult({"taskDefinitionArns": task_definition_arns})

    def describe_task_definition(self) -> ActionResult:
        task_definition_str = self._get_param("taskDefinition")
        task_definition = self.ecs_backend.describe_task_definition(task_definition_str)
        resp = {"taskDefinition": task_definition, "failures": []}
        if "TAGS" in self._get_param("include", []):
            resp["tags"] = self.ecs_backend.list_tags_for_resource(task_definition.arn)
        return ActionResult(resp)

    def deregister_task_definition(self) -> ActionResult:
        task_definition_str = self._get_param("taskDefinition")
        task_definition = self.ecs_backend.deregister_task_definition(
            task_definition_str
        )
        return ActionResult({"taskDefinition": task_definition})

    def run_task(self) -> ActionResult:
        pass

    def describe_tasks(self) -> ActionResult:
        cluster = self._get_param("cluster", "default")
        task_ids = self._get_param("tasks", [])
        tasks = self.ecs_backend.describe_tasks(cluster, task_ids)
        include = self._get_param("include", [])
        if "TAGS" in include:
            self._include_in_response(DESCRIBE_TASKS_TAGS)
        else:
            self._exclude_from_response(DESCRIBE_TASKS_TAGS)
        result = {
            "tasks": tasks,
            "failures": [],
        }
        return ActionResult(result)

    def start_task(self) -> ActionResult:
        pass

    def list_tasks(self) -> ActionResult:
        cluster_str = self._get_param("cluster", "default")
        container_instance = self._get_param("containerInstance")
        family = self._get_param("family")
        started_by = self._get_param("startedBy")
        service_name = self._get_param("serviceName")
        desired_status = self._get_param("desiredStatus")
        tasks = self.ecs_backend.list_tasks(
            cluster_str,
            container_instance,
            family,
            started_by,
            service_name,
            desired_status,
        )
        return ActionResult({"taskArns": [t.task_arn for t in tasks]})

    def stop_task(self) -> ActionResult:
        pass

    def create_service(self) -> ActionResult:
        cluster_str = self._get_param("cluster", "default")
        service_name = self._get_param("serviceName")
        task_definition_str = self._get_param("taskDefinition")
        desired_count = self._get_int_param("desiredCount")
        load_balancers = self._get_param("loadBalancers")
        scheduling_strategy = self._get_param("schedulingStrategy")
        service_registries = self._get_param("serviceRegistries")
        tags = self._get_param("tags")
        deployment_controller = self._get_param("deploymentController")
        launch_type = self._get_param("launchType")
        platform_version = self._get_param("platformVersion")
        propagate_tags = self._get_param("propagateTags") or "NONE"
        network_configuration = self._get_param("networkConfiguration")
        role = self._get_param("role")
        service = self.ecs_backend.create_service(
            cluster_str,
            service_name,
            desired_count,
            task_definition_str,
            load_balancers,
            scheduling_strategy,
            tags,
            deployment_controller,
            launch_type,
            network_configuration=network_configuration,
            service_registries=service_registries,
            platform_version=platform_version,
            propagate_tags=propagate_tags,
            role_arn=role,
        )
        return ActionResult({"service": service})

    def list_services(self) -> ActionResult:
        pass

    def describe_services(self) -> ActionResult:
        cluster_str = self._get_param("cluster", "default")
        service_names = self._get_param("services", [])
        services, failures = self.ecs_backend.describe_services(
            cluster_str, service_names
        )
        include = self._get_param("include", [])
        if "TAGS" in include:
            self._include_in_response(DESCRIBE_SERVICES_TAGS)
        else:
            self._exclude_from_response(DESCRIBE_SERVICES_TAGS)
        result = {
            "services": services,
            "failures": failures,
        }
        return ActionResult(result)

    def update_service(self) -> ActionResult:
        service_properties = self._get_params()
        parsed_props = {}
        for k, v in service_properties.items():
            parsed_props[camelcase_to_underscores(k)] = v

        service = self.ecs_backend.update_service(parsed_props)
        return ActionResult({"service": service})

    def delete_service(self) -> ActionResult:
        service_name = self._get_param("service")
        cluster_name = self._get_param("cluster", "default")
        force = self._get_param("force", False)
        service = self.ecs_backend.delete_service(cluster_name, service_name, force)
        return ActionResult({"service": service})

    def register_container_instance(self) -> ActionResult:
        pass

    def deregister_container_instance(self) -> ActionResult:
        pass

    def list_container_instances(self) -> ActionResult:
        pass

    def describe_container_instances(self) -> ActionResult:
        pass

    def update_container_instances_state(self) -> ActionResult:
        pass

    def put_attributes(self) -> ActionResult:
        pass

    def list_attributes(self) -> ActionResult:
        pass

    def delete_attributes(self) -> ActionResult:
        pass

    def discover_poll_endpoint(self) -> ActionResult:
        # Here are the arguments, this api is used by the ecs client so obviously no decent
        # documentation. Hence I've responded with valid but useless data
        # cluster_name = self._get_param('cluster')
        # instance = self._get_param('containerInstance')
        pass

    def list_task_definition_families(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        resource_arn = self._get_param("resourceArn")
        tags = self.ecs_backend.list_tags_for_resource(resource_arn)
        return ActionResult({"tags": tags})

    def tag_resource(self) -> ActionResult:
        resource_arn = self._get_param("resourceArn")
        tags = self._get_param("tags")
        self.ecs_backend.tag_resource(resource_arn, tags)
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    def create_task_set(self) -> ActionResult:
        pass

    def describe_task_sets(self) -> ActionResult:
        pass

    def delete_task_set(self) -> ActionResult:
        pass

    def update_task_set(self) -> ActionResult:
        pass

    def update_service_primary_task_set(self) -> ActionResult:
        pass

    def put_account_setting(self) -> ActionResult:
        pass

    def list_account_settings(self) -> ActionResult:
        pass

    def delete_account_setting(self) -> ActionResult:
        pass

    def delete_task_definitions(self) -> ActionResult:
        pass
