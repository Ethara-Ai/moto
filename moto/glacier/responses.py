import json
from typing import Any

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from .models import GlacierBackend, glacier_backends
from .utils import vault_from_glacier_url


class GlacierResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="glacier")

    def setup_class(
        self, request: Any, full_url: str, headers: Any, use_raw_body: bool = False
    ) -> None:
        pass

    @property
    def glacier_backend(self) -> GlacierBackend:
        pass

    def list_vaults(self) -> TYPE_RESPONSE:
        pass

    def describe_vault(self) -> TYPE_RESPONSE:
        pass

    def create_vault(self) -> TYPE_RESPONSE:
        pass

    def delete_vault(self) -> TYPE_RESPONSE:
        pass

    def upload_archive(self) -> TYPE_RESPONSE:
        pass

    def delete_archive(self) -> TYPE_RESPONSE:
        pass

    def list_jobs(self) -> TYPE_RESPONSE:
        pass

    def initiate_job(self) -> TYPE_RESPONSE:
        pass

    def describe_job(self) -> str:
        pass

    def get_job_output(self) -> TYPE_RESPONSE:
        pass
