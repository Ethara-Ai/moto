import json

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import ForecastBackend, forecast_backends


class ForecastResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="forecast")

    @property
    def forecast_backend(self) -> ForecastBackend:
        pass

    def create_dataset_group(self) -> TYPE_RESPONSE:
        pass

    def describe_dataset_group(self) -> TYPE_RESPONSE:
        pass

    def delete_dataset_group(self) -> TYPE_RESPONSE:
        pass

    def update_dataset_group(self) -> TYPE_RESPONSE:
        pass

    def list_dataset_groups(self) -> TYPE_RESPONSE:
        pass
