import json

from moto.core.responses import BaseResponse

from .models import DataSyncBackend, Location, datasync_backends


class DataSyncResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="datasync")

    @property
    def datasync_backend(self) -> DataSyncBackend:
        pass

    def list_locations(self) -> str:
        pass

    def _get_location(self, location_arn: str, typ: str) -> Location:
        pass

    def create_location_s3(self) -> str:
        # s3://bucket_name/folder/
        pass

    def describe_location_s3(self) -> str:
        pass

    def create_location_smb(self) -> str:
        # smb://smb.share.fqdn/AWS_Test/
        pass

    def describe_location_smb(self) -> str:
        pass

    def delete_location(self) -> str:
        pass

    def create_task(self) -> str:
        pass

    def update_task(self) -> str:
        pass

    def list_tasks(self) -> str:
        tasks = []
        for arn, task in self.datasync_backend.tasks.items():
            tasks.append({"Name": task.name, "Status": task.status, "TaskArn": arn})
        return json.dumps({"Tasks": tasks})

    def delete_task(self) -> str:
        pass

    def describe_task(self) -> str:
        pass

    def start_task_execution(self) -> str:
        pass

    def cancel_task_execution(self) -> str:
        pass

    def describe_task_execution(self) -> str:
        pass
