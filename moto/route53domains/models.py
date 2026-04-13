from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.route53 import route53_backends
from moto.route53.models import Route53Backend
from moto.utilities.paginator import paginate
from moto.utilities.utils import PARTITION_NAMES

from .exceptions import (
    DomainLimitExceededException,
    DuplicateRequestException,
    InvalidInputException,
)
from .validators import (
    DOMAIN_OPERATION_STATUSES,
    DOMAIN_OPERATION_TYPES,
    DomainFilterField,
    DomainsFilter,
    DomainSortOrder,
    DomainsSortCondition,
    NameServer,
    Route53Domain,
    Route53DomainsContactDetail,
    Route53DomainsOperation,
    ValidationException,
)


class Route53DomainsBackend(BaseBackend):
    """Implementation of Route53Domains APIs."""

    DEFAULT_MAX_DOMAINS_COUNT = 20
    PAGINATION_MODEL = {
        "list_domains": {
            "input_token": "marker",
            "limit_key": "max_items",
            "limit_default": 20,
            "unique_attribute": "domain_name",
        },
        "list_operations": {
            "input_token": "marker",
            "limit_key": "max_items",
            "limit_default": 20,
            "unique_attribute": "id",
        },
    }

    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.__route53_backend: Route53Backend = route53_backends[account_id][
            self.partition
        ]
        self.__domains: dict[str, Route53Domain] = {}
        self.__operations: dict[str, Route53DomainsOperation] = {}

    def register_domain(
        self,
        domain_name: str,
        duration_in_years: int,
        auto_renew: bool,
        admin_contact: dict[str, Any],
        registrant_contact: dict[str, Any],
        tech_contact: dict[str, Any],
        private_protect_admin_contact: bool,
        private_protect_registrant_contact: bool,
        private_protect_tech_contact: bool,
        extra_params: list[dict[str, Any]],
    ) -> Route53DomainsOperation:
        """Register a domain"""
        pass

    def delete_domain(self, domain_name: str) -> Route53DomainsOperation:
        pass

    def __validate_duplicate_operations(
        self, requested_operation: Route53DomainsOperation
    ) -> None:
        pass

    def get_domain(self, domain_name: str) -> Route53Domain:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_domains(
        self,
        filter_conditions: Optional[list[dict[str, Any]]] = None,
        sort_condition: Optional[dict[str, Any]] = None,
    ) -> list[Route53Domain]:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_operations(
        self,
        submitted_since_timestamp: Optional[int] = None,
        statuses: Optional[list[str]] = None,
        types: Optional[list[str]] = None,
        sort_by: Optional[str] = None,
        sort_order: Optional[str] = None,
    ) -> list[Route53DomainsOperation]:
        pass

    def get_operation(self, operation_id: str) -> Route53DomainsOperation:
        pass

    def update_domain_nameservers(
        self, domain_name: str, nameservers: list[dict[str, Any]]
    ) -> Route53DomainsOperation:
        pass


route53domains_backends = BackendDict(
    Route53DomainsBackend,
    "route53domains",
    use_boto3_regions=False,
    additional_regions=PARTITION_NAMES,
)
