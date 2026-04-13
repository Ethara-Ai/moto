"""SageMakerMetricsBackend class with methods for supported APIs."""

from datetime import datetime
from typing import Union, cast

from moto.core.base_backend import BackendDict, BaseBackend
from moto.sagemaker import sagemaker_backends
from moto.sagemaker.models import METRIC_STEP_TYPE

RESPONSE_TYPE = dict[str, list[dict[str, Union[str, int]]]]


class SageMakerMetricsBackend(BaseBackend):
    """Implementation of SageMakerMetrics APIs."""

    def __init__(self, region_name: str, account_id: str) -> None:
        super().__init__(region_name, account_id)
        self.sagemaker_backend = sagemaker_backends[account_id][region_name]

    def batch_put_metrics(
        self,
        trial_component_name: str,
        metric_data: list[dict[str, Union[str, int, float, datetime]]],
    ) -> RESPONSE_TYPE:
        pass


sagemakermetrics_backends = BackendDict(SageMakerMetricsBackend, "sagemaker-metrics")
