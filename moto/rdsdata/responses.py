import json

from moto.core.responses import BaseResponse

from .models import RDSDataServiceBackend, rdsdata_backends


class RDSDataServiceResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="rds-data")

    @property
    def rdsdata_backend(self) -> RDSDataServiceBackend:
        """Return backend instance specific for this region."""
        pass

    def execute_statement(self) -> str:
        pass
