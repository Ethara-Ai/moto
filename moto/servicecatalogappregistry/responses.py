"""Handles incoming servicecatalogappregistry requests, invokes methods, returns responses."""

import json
from urllib.parse import unquote

from moto.core.responses import BaseResponse
from moto.servicecatalogappregistry.exceptions import ValidationException

from .models import (
    Application,
    AppRegistryBackend,
    servicecatalogappregistry_backends,
)


class AppRegistryResponse(BaseResponse):
    """Handler for AppRegistry requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="servicecatalog-appregistry")

    @property
    def servicecatalogappregistry_backend(self) -> AppRegistryBackend:
        """Return backend instance specific for this region."""
        pass

    def create_application(self) -> str:
        pass

    def list_applications(self) -> str:
        pass

    def associate_resource(self) -> str:
        pass

    def list_associated_resources(self) -> str:
        pass

    def _find_app_by_any_value(self, search: str) -> Application:
        pass

    def put_configuration(self) -> None:
        pass

    def get_configuration(self) -> str:
        return json.dumps(
            {"configuration": self.servicecatalogappregistry_backend.configuration}
        )
