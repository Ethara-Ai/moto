import datetime
import json
import re
from collections import OrderedDict
from typing import Any, Optional

from moto.core.base_backend import BackendDict, BaseBackend
from moto.core.common_models import BaseModel
from moto.core.utils import utcnow

from .exceptions import InvalidNameException, ResourceNotFoundError
from .utils import get_random_identity_id


class CognitoIdentityPool(BaseModel):
    def __init__(self, region: str, identity_pool_name: str, **kwargs: Any):
        self.identity_pool_name = identity_pool_name

        if not re.fullmatch(r"[\w\s+=,.@-]+", identity_pool_name):
            raise InvalidNameException(identity_pool_name)

        self.allow_unauthenticated_identities = kwargs.get(
            "allow_unauthenticated_identities", ""
        )
        self.supported_login_providers = kwargs.get("supported_login_providers", {})
        self.developer_provider_name = kwargs.get("developer_provider_name", "")
        self.open_id_connect_provider_arns = kwargs.get(
            "open_id_connect_provider_arns", []
        )
        self.cognito_identity_providers = kwargs.get("cognito_identity_providers", [])
        self.saml_provider_arns = kwargs.get("saml_provider_arns", [])

        self.identity_pool_id = get_random_identity_id(region)
        self.creation_time = utcnow()

        self.tags = kwargs.get("tags") or {}

    def to_json(self) -> str:
        return json.dumps(
            {
                "IdentityPoolId": self.identity_pool_id,
                "IdentityPoolName": self.identity_pool_name,
                "AllowUnauthenticatedIdentities": self.allow_unauthenticated_identities,
                "SupportedLoginProviders": self.supported_login_providers,
                "DeveloperProviderName": self.developer_provider_name,
                "OpenIdConnectProviderARNs": self.open_id_connect_provider_arns,
                "CognitoIdentityProviders": self.cognito_identity_providers,
                "SamlProviderARNs": self.saml_provider_arns,
                "IdentityPoolTags": self.tags,
            }
        )


class CognitoIdentityBackend(BaseBackend):
    def __init__(self, region_name: str, account_id: str):
        super().__init__(region_name, account_id)
        self.identity_pools: dict[str, CognitoIdentityPool] = OrderedDict()
        self.pools_identities: dict[str, dict[str, Any]] = {}

    def describe_identity_pool(self, identity_pool_id: str) -> str:
        pass

    def create_identity_pool(
        self,
        identity_pool_name: str,
        allow_unauthenticated_identities: bool,
        supported_login_providers: dict[str, str],
        developer_provider_name: str,
        open_id_connect_provider_arns: list[str],
        cognito_identity_providers: list[dict[str, Any]],
        saml_provider_arns: list[str],
        tags: dict[str, str],
    ) -> str:
        pass

    def update_identity_pool(
        self,
        identity_pool_id: str,
        identity_pool_name: str,
        allow_unauthenticated: Optional[bool],
        login_providers: Optional[dict[str, str]],
        provider_name: Optional[str],
        provider_arns: Optional[list[str]],
        identity_providers: Optional[list[dict[str, Any]]],
        saml_providers: Optional[list[str]],
        tags: Optional[dict[str, str]],
    ) -> str:
        """
        The AllowClassic-parameter has not yet been implemented
        """
        pass

    def get_id(self, identity_pool_id: str) -> str:
        # This call does not have to be authenticated, which means we do not know to which region it was sent originally
        # But the identity_pool_id is always prefixed with the region, so we just that to determine the right region
        #
        # Note that this does mean that we lose a potential error scenario,
        # where the user requests an ID for identity pool `us-west-1:...` in us-west-2
        # But because we don't always know that the request was sent to us-west-2, there's nothing we can do
        #
        pass

    def get_credentials_for_identity(self, identity_id: str) -> str:
        pass

    def get_open_id_token_for_developer_identity(self, identity_id: str) -> str:
        pass

    def get_open_id_token(self, identity_id: str) -> str:
        pass

    def list_identities(self, identity_pool_id: str) -> str:
        """
        The MaxResults-parameter has not yet been implemented
        """
        pass

    def list_identity_pools(self) -> str:
        """
        The MaxResults-parameter has not yet been implemented
        """
        pass

    def delete_identity_pool(self, identity_pool_id: str) -> None:
        pass


cognitoidentity_backends = BackendDict(CognitoIdentityBackend, "cognito-identity")
