import json

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import RedshiftDataAPIServiceBackend, redshiftdata_backends


class RedshiftDataAPIServiceResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="redshift-data")

    @property
    def redshiftdata_backend(self) -> RedshiftDataAPIServiceBackend:
        pass

    def cancel_statement(self) -> TYPE_RESPONSE:
        pass

    def describe_statement(self) -> TYPE_RESPONSE:
        pass

    def execute_statement(self) -> TYPE_RESPONSE:
        pass

    def get_statement_result(self) -> TYPE_RESPONSE:
        pass
