from moto.core.common_models import BaseModel
from moto.moto_api._internal import mock_random as random


class WindowsBackend(BaseModel):
    def get_password_data(self, instance_id: str) -> str:
        pass
