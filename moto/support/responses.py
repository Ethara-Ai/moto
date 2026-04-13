import json

from moto.core.responses import BaseResponse

from .models import SupportBackend, support_backends


class SupportResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="support")

    @property
    def support_backend(self) -> SupportBackend:
        pass

    def describe_trusted_advisor_checks(self) -> str:
        pass

    def refresh_trusted_advisor_check(self) -> str:
        pass

    def resolve_case(self) -> str:
        pass

    def create_case(self) -> str:
        pass

    def describe_cases(self) -> str:
        pass
