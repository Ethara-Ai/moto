"""Handles incoming sagemakermetrics requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import SageMakerMetricsBackend, sagemakermetrics_backends


class SageMakerMetricsResponse(BaseResponse):
    """Handler for SageMakerMetrics requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="sagemaker-metrics")

    @property
    def sagemakermetrics_backend(self) -> SageMakerMetricsBackend:
        """Return backend instance specific for this region."""
        pass

    def batch_put_metrics(self) -> str:
        pass
