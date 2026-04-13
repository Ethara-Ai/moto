import datetime
import json
from typing import Any, Union
from urllib.parse import urlsplit

from moto.core.exceptions import AWSError
from moto.core.responses import BaseResponse

from .exceptions import BadSegmentException
from .models import XRayBackend, xray_backends


class XRayResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="xray")

    def _error(self, code: str, message: str) -> tuple[str, dict[str, int]]:
        pass

    @property
    def xray_backend(self) -> XRayBackend:
        pass

    @property
    def request_params(self) -> Any:  # type: ignore[misc]
        pass

    def _get_param(self, param_name: str, if_none: Any = None) -> Any:
        return self.request_params.get(param_name, if_none)

    def _get_action(self) -> str:
        # Amazon is just calling urls like /TelemetryRecords etc...
        # This uses the value after / as the camalcase action, which then
        # gets converted in call_action to find the following methods
        return urlsplit(self.uri).path.lstrip("/")

    # PutTelemetryRecords
    def telemetry_records(self) -> str:
        pass

    # PutTraceSegments
    def trace_segments(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # GetTraceSummaries
    def trace_summaries(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # BatchGetTraces
    def traces(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # GetServiceGraph - just a dummy response for now
    def service_graph(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # GetTraceGraph - just a dummy response for now
    def trace_graph(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass
