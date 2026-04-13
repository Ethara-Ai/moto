from typing import Any

from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.sagemaker.exceptions import AWSValidationException

from .models import SageMakerModelBackend, sagemaker_backends


def format_enum_error(value: str, attribute: str, allowed: Any) -> str:
    pass


class SageMakerResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="sagemaker")
        self.automated_parameter_parsing = True

    @property
    def sagemaker_backend(self) -> SageMakerModelBackend:
        pass

    def describe_model(self) -> ActionResult:
        pass

    def create_model(self) -> ActionResult:
        model_name = self._get_param("ModelName")
        execution_role_arn = self._get_param("ExecutionRoleArn")
        primary_container = self._get_param("PrimaryContainer")
        vpc_config = self._get_param("VpcConfig")
        containers = self._get_param("Containers")
        tags = self._get_param("Tags")
        model = self.sagemaker_backend.create_model(
            model_name=model_name,
            execution_role_arn=execution_role_arn,
            primary_container=primary_container,
            vpc_config=vpc_config,
            containers=containers,
            tags=tags,
        )
        return ActionResult(model.response_create)

    def delete_model(self) -> ActionResult:
        model_name = self._get_param("ModelName")
        self.sagemaker_backend.delete_model(model_name)
        return EmptyResult()

    def list_models(self) -> ActionResult:
        pass

    def create_notebook_instance(self) -> ActionResult:
        sagemaker_notebook = self.sagemaker_backend.create_notebook_instance(
            notebook_instance_name=self._get_param("NotebookInstanceName"),
            instance_type=self._get_param("InstanceType"),
            subnet_id=self._get_param("SubnetId"),
            security_group_ids=self._get_param("SecurityGroupIds"),
            role_arn=self._get_param("RoleArn"),
            kms_key_id=self._get_param("KmsKeyId"),
            tags=self._get_param("Tags"),
            lifecycle_config_name=self._get_param("LifecycleConfigName"),
            direct_internet_access=self._get_param("DirectInternetAccess"),
            volume_size_in_gb=self._get_param("VolumeSizeInGB"),
            accelerator_types=self._get_param("AcceleratorTypes"),
            default_code_repository=self._get_param("DefaultCodeRepository"),
            additional_code_repositories=self._get_param("AdditionalCodeRepositories"),
            root_access=self._get_param("RootAccess"),
        )
        return ActionResult({"NotebookInstanceArn": sagemaker_notebook.arn})

    def describe_notebook_instance(self) -> ActionResult:
        pass

    def start_notebook_instance(self) -> ActionResult:
        pass

    def stop_notebook_instance(self) -> ActionResult:
        notebook_instance_name = self._get_param("NotebookInstanceName")
        self.sagemaker_backend.stop_notebook_instance(notebook_instance_name)
        return EmptyResult()

    def delete_notebook_instance(self) -> ActionResult:
        notebook_instance_name = self._get_param("NotebookInstanceName")
        self.sagemaker_backend.delete_notebook_instance(notebook_instance_name)
        return EmptyResult()

    def list_notebook_instances(self) -> ActionResult:
        pass

    def list_tags(self) -> ActionResult:
        arn = self._get_param("ResourceArn")
        max_results = self._get_param("MaxResults")
        next_token = self._get_param("NextToken")
        paged_results, next_token = self.sagemaker_backend.list_tags(
            arn=arn, MaxResults=max_results, NextToken=next_token
        )
        response = {"Tags": paged_results, "NextToken": next_token}
        return ActionResult(response)

    def add_tags(self) -> ActionResult:
        arn = self._get_param("ResourceArn")
        tags = self._get_param("Tags")
        tags = self.sagemaker_backend.add_tags(arn, tags)
        return ActionResult({"Tags": tags})

    def delete_tags(self) -> ActionResult:
        pass

    def create_endpoint_config(self) -> ActionResult:
        endpoint_config = self.sagemaker_backend.create_endpoint_config(
            endpoint_config_name=self._get_param("EndpointConfigName"),
            async_inference_config=self._get_param("AsyncInferenceConfig"),
            production_variants=self._get_param("ProductionVariants"),
            data_capture_config=self._get_param("DataCaptureConfig"),
            tags=self._get_param("Tags"),
            kms_key_id=self._get_param("KmsKeyId"),
        )
        return ActionResult({"EndpointConfigArn": endpoint_config.endpoint_config_arn})

    def describe_endpoint_config(self) -> ActionResult:
        endpoint_config_name = self._get_param("EndpointConfigName")
        response = self.sagemaker_backend.describe_endpoint_config(endpoint_config_name)
        return ActionResult(response)

    def delete_endpoint_config(self) -> ActionResult:
        endpoint_config_name = self._get_param("EndpointConfigName")
        self.sagemaker_backend.delete_endpoint_config(endpoint_config_name)
        return EmptyResult()

    def create_endpoint(self) -> ActionResult:
        endpoint = self.sagemaker_backend.create_endpoint(
            endpoint_name=self._get_param("EndpointName"),
            endpoint_config_name=self._get_param("EndpointConfigName"),
            tags=self._get_param("Tags"),
        )
        return ActionResult({"EndpointArn": endpoint.arn})

    def describe_endpoint(self) -> ActionResult:
        pass

    def delete_endpoint(self) -> ActionResult:
        endpoint_name = self._get_param("EndpointName")
        self.sagemaker_backend.delete_endpoint(endpoint_name)
        return EmptyResult()

    def create_processing_job(self) -> ActionResult:
        pass

    def describe_processing_job(self) -> ActionResult:
        pass

    def create_transform_job(self) -> ActionResult:
        pass

    def describe_transform_job(self) -> ActionResult:
        pass

    def create_training_job(self) -> ActionResult:
        pass

    def describe_training_job(self) -> ActionResult:
        pass

    def create_notebook_instance_lifecycle_config(self) -> ActionResult:
        lifecycle_configuration = (
            self.sagemaker_backend.create_notebook_instance_lifecycle_config(
                notebook_instance_lifecycle_config_name=self._get_param(
                    "NotebookInstanceLifecycleConfigName"
                ),
                on_create=self._get_param("OnCreate"),
                on_start=self._get_param("OnStart"),
            )
        )
        response = {
            "NotebookInstanceLifecycleConfigArn": lifecycle_configuration.arn,
        }
        return ActionResult(response)

    def describe_notebook_instance_lifecycle_config(self) -> ActionResult:
        pass

    def delete_notebook_instance_lifecycle_config(self) -> ActionResult:
        self.sagemaker_backend.delete_notebook_instance_lifecycle_config(
            notebook_instance_lifecycle_config_name=self._get_param(
                "NotebookInstanceLifecycleConfigName"
            )
        )
        return EmptyResult()

    def search(self) -> ActionResult:
        response = self.sagemaker_backend.search(
            resource=self._get_param("Resource"),
            search_expression=self._get_param("SearchExpression"),
        )
        return ActionResult(response)

    def list_experiments(self) -> ActionResult:
        pass

    def delete_experiment(self) -> ActionResult:
        pass

    def create_experiment(self) -> ActionResult:
        pass

    def describe_experiment(self) -> ActionResult:
        pass

    def list_trials(self) -> ActionResult:
        pass

    def create_trial(self) -> ActionResult:
        pass

    def list_trial_components(self) -> ActionResult:
        pass

    def create_trial_component(self) -> ActionResult:
        pass

    def describe_trial(self) -> ActionResult:
        pass

    def delete_trial(self) -> ActionResult:
        pass

    def delete_trial_component(self) -> ActionResult:
        pass

    def describe_trial_component(self) -> ActionResult:
        pass

    def associate_trial_component(self) -> ActionResult:
        pass

    def disassociate_trial_component(self) -> ActionResult:
        pass

    def update_trial_component(self) -> ActionResult:
        pass

    def describe_pipeline(self) -> ActionResult:
        pass

    def start_pipeline_execution(self) -> ActionResult:
        pass

    def describe_pipeline_execution(self) -> ActionResult:
        pass

    def describe_pipeline_definition_for_execution(self) -> ActionResult:
        pass

    def list_pipeline_parameters_for_execution(self) -> ActionResult:
        pass

    def list_pipeline_executions(self) -> ActionResult:
        pass

    def create_pipeline(self) -> ActionResult:
        pipeline = self.sagemaker_backend.create_pipeline(
            pipeline_name=self._get_param("PipelineName"),
            pipeline_display_name=self._get_param("PipelineDisplayName"),
            pipeline_definition=self._get_param("PipelineDefinition"),
            pipeline_definition_s3_location=self._get_param(
                "PipelineDefinitionS3Location"
            ),
            pipeline_description=self._get_param("PipelineDescription"),
            role_arn=self._get_param("RoleArn"),
            tags=self._get_param("Tags"),
            parallelism_configuration=self._get_param("ParallelismConfiguration"),
        )
        response = {
            "PipelineArn": pipeline.arn,
        }

        return ActionResult(response)

    def delete_pipeline(self) -> ActionResult:
        pass

    def update_pipeline(self) -> ActionResult:
        pass

    def list_pipelines(self) -> ActionResult:
        pass

    def list_processing_jobs(self) -> ActionResult:
        pass

    def list_transform_jobs(self) -> ActionResult:
        pass

    def list_training_jobs(self) -> ActionResult:
        pass

    def update_endpoint_weights_and_capacities(self) -> ActionResult:
        pass

    def list_model_package_groups(self) -> ActionResult:
        pass

    def list_model_packages(self) -> ActionResult:
        pass

    def describe_model_package(self) -> ActionResult:
        pass

    def describe_model_package_group(self) -> ActionResult:
        pass

    def update_model_package(self) -> ActionResult:
        pass

    def create_model_package(self) -> ActionResult:
        pass

    def create_model_package_group(self) -> ActionResult:
        pass

    def create_feature_group(self) -> ActionResult:
        pass

    def describe_feature_group(self) -> ActionResult:
        pass

    def create_cluster(self) -> ActionResult:
        cluster_name = self._get_param("ClusterName")
        instance_groups = self._get_param("InstanceGroups")
        vpc_config = self._get_param("VpcConfig")
        tags = self._get_param("Tags")
        cluster_arn = self.sagemaker_backend.create_cluster(
            cluster_name=cluster_name,
            instance_groups=instance_groups,
            vpc_config=vpc_config,
            tags=tags,
        )
        return ActionResult({"ClusterArn": cluster_arn})

    def delete_cluster(self) -> ActionResult:
        cluster_name = self._get_param("ClusterName")
        cluster_arn = self.sagemaker_backend.delete_cluster(
            cluster_name=cluster_name,
        )
        return ActionResult({"ClusterArn": cluster_arn})

    def describe_cluster(self) -> ActionResult:
        cluster_name = self._get_param("ClusterName")
        cluster_description = self.sagemaker_backend.describe_cluster(
            cluster_name=cluster_name,
        )
        return ActionResult(cluster_description)

    def describe_cluster_node(self) -> ActionResult:
        pass

    def list_clusters(self) -> ActionResult:
        pass

    def list_cluster_nodes(self) -> ActionResult:
        pass

    def create_model_bias_job_definition(self) -> ActionResult:
        pass

    def list_model_bias_job_definitions(self) -> ActionResult:
        pass

    def describe_model_bias_job_definition(self) -> ActionResult:
        pass

    def delete_model_bias_job_definition(self) -> ActionResult:
        pass

    def create_data_quality_job_definition(self) -> ActionResult:
        pass

    def list_data_quality_job_definitions(self) -> ActionResult:
        pass

    def describe_data_quality_job_definition(self) -> ActionResult:
        pass

    def delete_data_quality_job_definition(self) -> ActionResult:
        pass

    def create_auto_ml_job_v2(self) -> ActionResult:
        pass

    def describe_auto_ml_job_v2(self) -> ActionResult:
        pass

    def list_auto_ml_jobs(self) -> ActionResult:
        pass

    def stop_auto_ml_job(self) -> ActionResult:
        pass

    def list_endpoints(self) -> ActionResult:
        pass

    def list_endpoint_configs(self) -> ActionResult:
        pass

    def create_compilation_job(self) -> ActionResult:
        pass

    def describe_compilation_job(self) -> ActionResult:
        pass

    def list_compilation_jobs(self) -> ActionResult:
        pass

    def delete_compilation_job(self) -> ActionResult:
        pass

    def create_domain(self) -> ActionResult:
        pass

    def describe_domain(self) -> ActionResult:
        pass

    def list_domains(self) -> ActionResult:
        pass

    def delete_domain(self) -> ActionResult:
        pass

    def create_model_explainability_job_definition(self) -> ActionResult:
        pass

    def describe_model_explainability_job_definition(self) -> ActionResult:
        pass

    def list_model_explainability_job_definitions(self) -> ActionResult:
        pass

    def delete_model_explainability_job_definition(self) -> ActionResult:
        pass

    def create_hyper_parameter_tuning_job(self) -> ActionResult:
        pass

    def describe_hyper_parameter_tuning_job(self) -> ActionResult:
        pass

    def list_hyper_parameter_tuning_jobs(self) -> ActionResult:
        pass

    def delete_hyper_parameter_tuning_job(self) -> ActionResult:
        pass

    def create_model_quality_job_definition(self) -> ActionResult:
        pass

    def describe_model_quality_job_definition(self) -> ActionResult:
        pass

    def list_model_quality_job_definitions(self) -> ActionResult:
        pass

    def delete_model_quality_job_definition(self) -> ActionResult:
        pass

    def create_model_card(self) -> ActionResult:
        pass

    def list_model_cards(self) -> ActionResult:
        pass

    def list_model_card_versions(self) -> ActionResult:
        pass

    def update_model_card(self) -> ActionResult:
        pass

    def describe_model_card(self) -> ActionResult:
        pass

    def delete_model_card(self) -> ActionResult:
        pass
