import json
from typing import Any

from moto.core.responses import BaseResponse
from moto.route53domains.models import Route53DomainsBackend, route53domains_backends
from moto.route53domains.validators import Route53Domain, Route53DomainsOperation


class Route53DomainsResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="route53-domains")

    @property
    def route53domains_backend(self) -> Route53DomainsBackend:
        pass

    def register_domain(self) -> str:
        pass

    def delete_domain(self) -> str:
        pass

    def get_domain_detail(self) -> str:
        pass

    def list_domains(self) -> str:
        pass

    @staticmethod
    def __map_domains_to_info(domain: Route53Domain) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def list_operations(self) -> str:
        pass

    def get_operation_detail(self) -> str:
        pass

    def update_domain_nameservers(self) -> str:
        pass
