from moto.core.responses import ActionResult, BaseResponse

from .exceptions import STSValidationError
from .models import STSBackend, sts_backends

MAX_FEDERATION_TOKEN_POLICY_LENGTH = 2048
MAX_ROLE_NAME_LENGTH = 64


class TokenResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="sts")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> STSBackend:
        return sts_backends[self.current_account][self.partition]

    def _determine_resource(self) -> str:
        pass

    def get_session_token(self) -> ActionResult:
        pass

    def get_federation_token(self) -> ActionResult:
        pass

    def assume_role(self) -> ActionResult:
        pass

    def assume_role_with_web_identity(self) -> ActionResult:
        pass

    def assume_role_with_saml(self) -> ActionResult:
        pass

    def get_caller_identity(self) -> ActionResult:
        access_key_id = self.get_access_key()
        user_id, arn, account_id = self.backend.get_caller_identity(
            access_key_id, self.region
        )
        result = {
            "UserId": user_id,
            "Account": account_id,
            "Arn": arn,
        }
        return ActionResult(result)

    def get_access_key_info(self) -> ActionResult:
        pass
