"""Handles incoming servicecatalog requests, invokes methods, returns responses."""

import json

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import ServiceCatalogBackend, servicecatalog_backends


class ServiceCatalogResponse(BaseResponse):
    """Handler for ServiceCatalog requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="servicecatalog")

    @property
    def servicecatalog_backend(self) -> ServiceCatalogBackend:
        """Return backend instance specific for this region."""
        pass

    def list_portfolio_access(self) -> ActionResult:
        pass

    def delete_portfolio(self) -> ActionResult:
        pass

    def delete_portfolio_share(self) -> ActionResult:
        pass

    def create_portfolio(self) -> ActionResult:
        pass

    def create_portfolio_share(self) -> ActionResult:
        pass

    def list_portfolios(self) -> ActionResult:
        pass

    def describe_portfolio_shares(self) -> ActionResult:
        pass

    def describe_portfolio(self) -> ActionResult:
        """Handle describe_portfolio request."""
        pass

    def create_product(self) -> ActionResult:
        pass

    def describe_product(self) -> ActionResult:
        pass

    def delete_product(self) -> ActionResult:
        pass
