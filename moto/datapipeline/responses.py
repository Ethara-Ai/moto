import json

from moto.core.responses import BaseResponse

from .models import DataPipelineBackend, datapipeline_backends


class DataPipelineResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="datapipeline")

    @property
    def datapipeline_backend(self) -> DataPipelineBackend:
        pass

    def create_pipeline(self) -> str:
        name = self._get_param("name")
        unique_id = self._get_param("uniqueId")
        description = self._get_param("description", "")
        tags = self._get_param("tags", [])
        pipeline = self.datapipeline_backend.create_pipeline(
            name, unique_id, description=description, tags=tags
        )
        return json.dumps({"pipelineId": pipeline.pipeline_id})

    def list_pipelines(self) -> str:
        pass

    def describe_pipelines(self) -> str:
        pass

    def delete_pipeline(self) -> str:
        pass

    def put_pipeline_definition(self) -> str:
        pipeline_id = self._get_param("pipelineId")
        pipeline_objects = self._get_param("pipelineObjects")

        self.datapipeline_backend.put_pipeline_definition(pipeline_id, pipeline_objects)
        return json.dumps({"errored": False})

    def get_pipeline_definition(self) -> str:
        pass

    def describe_objects(self) -> str:
        pass

    def activate_pipeline(self) -> str:
        pass
