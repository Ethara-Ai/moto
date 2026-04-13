from moto.core.responses import BaseResponse

from .models import CognitoIdentityBackend, cognitoidentity_backends
from .utils import get_random_identity_id


class CognitoIdentityResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="cognito-identity")

    @property
    def backend(self) -> CognitoIdentityBackend:
        return cognitoidentity_backends[self.current_account][self.region]

    def create_identity_pool(self) -> str:
        pass

    def update_identity_pool(self) -> str:
        pass

    def get_id(self) -> str:
        pass

    def describe_identity_pool(self) -> str:
        pass

    def get_credentials_for_identity(self) -> str:
        pass

    def get_open_id_token_for_developer_identity(self) -> str:
        pass

    def get_open_id_token(self) -> str:
        pass

    def list_identities(self) -> str:
        pass

    def list_identity_pools(self) -> str:
        pass

    def delete_identity_pool(self) -> str:
        pass
