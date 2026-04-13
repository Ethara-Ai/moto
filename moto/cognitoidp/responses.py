import json
from typing import Any

from moto.core.responses import TYPE_RESPONSE, ActionResult, BaseResponse, EmptyResult
from moto.utilities.utils import load_resource

from .exceptions import InvalidParameterException
from .models import (
    CognitoIdpBackend,
    RegionAgnosticBackend,
    UserStatus,
    cognitoidp_backends,
    find_account_region_by_value,
)


class CognitoIdpResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="cognito-idp")

    def _get_region_agnostic_backend(self) -> RegionAgnosticBackend:
        return RegionAgnosticBackend(self.current_account, self.region)

    @property
    def parameters(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    @property
    def backend(self) -> CognitoIdpBackend:
        return cognitoidp_backends[self.current_account][self.region]

    # User pool
    def create_user_pool(self) -> ActionResult:
        name = self.parameters.pop("PoolName")
        user_pool = self.backend.create_user_pool(name, self.parameters)
        return ActionResult({"UserPool": user_pool.to_json(extended=True)})

    def set_user_pool_mfa_config(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        sms_config = self._get_param("SmsMfaConfiguration", None)
        token_config = self._get_param("SoftwareTokenMfaConfiguration", None)
        mfa_config = self._get_param("MfaConfiguration")

        if mfa_config not in ["ON", "OFF", "OPTIONAL"]:
            raise InvalidParameterException(
                "[MfaConfiguration] must be one of 'ON', 'OFF', or 'OPTIONAL'."
            )

        if mfa_config in ["ON", "OPTIONAL"]:
            if sms_config is None and token_config is None:
                raise InvalidParameterException(
                    "At least one of [SmsMfaConfiguration] or [SoftwareTokenMfaConfiguration] must be provided."
                )
            if sms_config is not None:
                if "SmsConfiguration" not in sms_config:
                    raise InvalidParameterException(
                        "[SmsConfiguration] is a required member of [SoftwareTokenMfaConfiguration]."
                    )

        response = self.backend.set_user_pool_mfa_config(
            user_pool_id, sms_config, token_config, mfa_config
        )
        return ActionResult(response)

    def get_user_pool_mfa_config(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        response = self.backend.get_user_pool_mfa_config(user_pool_id)
        return ActionResult(response)

    def list_user_pools(self) -> ActionResult:
        pass

    def describe_user_pool(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        user_pool = self.backend.describe_user_pool(user_pool_id)
        return ActionResult({"UserPool": user_pool.to_json(extended=True)})

    def update_user_pool(self) -> None:
        pass

    def delete_user_pool(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        self.backend.delete_user_pool(user_pool_id)
        return EmptyResult()

    # User pool domain
    def create_user_pool_domain(self) -> ActionResult:
        pass

    def describe_user_pool_domain(self) -> ActionResult:
        pass

    def delete_user_pool_domain(self) -> ActionResult:
        pass

    def update_user_pool_domain(self) -> ActionResult:
        pass

    # User pool client
    def create_user_pool_client(self) -> ActionResult:
        user_pool_id = self.parameters.pop("UserPoolId")
        generate_secret = self.parameters.pop("GenerateSecret", False)
        user_pool_client = self.backend.create_user_pool_client(
            user_pool_id, generate_secret, self.parameters
        )
        return ActionResult({"UserPoolClient": user_pool_client.to_json(extended=True)})

    def list_user_pool_clients(self) -> ActionResult:
        pass

    def describe_user_pool_client(self) -> ActionResult:
        pass

    def update_user_pool_client(self) -> ActionResult:
        pass

    def delete_user_pool_client(self) -> ActionResult:
        pass

    # Identity provider
    def create_identity_provider(self) -> ActionResult:
        pass

    def list_identity_providers(self) -> ActionResult:
        pass

    def describe_identity_provider(self) -> ActionResult:
        pass

    def update_identity_provider(self) -> ActionResult:
        pass

    def delete_identity_provider(self) -> ActionResult:
        pass

    # Group
    def create_group(self) -> ActionResult:
        pass

    def get_group(self) -> ActionResult:
        group_name = self._get_param("GroupName")
        user_pool_id = self._get_param("UserPoolId")
        group = self.backend.get_group(user_pool_id, group_name)
        return ActionResult({"Group": group.to_json()})

    def list_groups(self) -> ActionResult:
        pass

    def delete_group(self) -> ActionResult:
        pass

    def update_group(self) -> ActionResult:
        pass

    def admin_add_user_to_group(self) -> ActionResult:
        pass

    def list_users_in_group(self) -> ActionResult:
        pass

    def admin_list_groups_for_user(self) -> ActionResult:
        pass

    def admin_remove_user_from_group(self) -> ActionResult:
        pass

    def admin_reset_user_password(self) -> ActionResult:
        pass

    # User
    def admin_create_user(self) -> ActionResult:
        pass

    def admin_confirm_sign_up(self) -> ActionResult:
        pass

    def admin_get_user(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        username = self._get_param("Username")
        user = self.backend.admin_get_user(user_pool_id, username)
        return ActionResult(
            user.to_json(extended=True, attributes_key="UserAttributes")
        )

    def get_user(self) -> ActionResult:
        access_token = self._get_param("AccessToken")
        user = self._get_region_agnostic_backend().get_user(access_token=access_token)
        return ActionResult(
            user.to_json(extended=True, attributes_key="UserAttributes")
        )

    def list_users(self) -> ActionResult:
        user_pool_id = self._get_param("UserPoolId")
        limit = self._get_param("Limit")
        token = self._get_param("PaginationToken")
        filt = self._get_param("Filter")
        attributes_to_get = self._get_param("AttributesToGet")
        users, token = self.backend.list_users(
            user_pool_id, filt, limit=limit, pagination_token=token
        )
        response: dict[str, Any] = {
            "Users": [
                user.to_json(extended=True, attributes_to_get=attributes_to_get)
                for user in users
            ]
        }
        if token:
            response["PaginationToken"] = str(token)
        return ActionResult(response)

    def admin_disable_user(self) -> ActionResult:
        pass

    def admin_enable_user(self) -> ActionResult:
        pass

    def admin_delete_user(self) -> ActionResult:
        pass

    def admin_initiate_auth(self) -> ActionResult:
        pass

    def admin_respond_to_auth_challenge(self) -> ActionResult:
        pass

    def respond_to_auth_challenge(self) -> ActionResult:
        pass

    def forgot_password(self) -> ActionResult:
        pass

    # This endpoint receives no authorization header, so if moto-server is listening
    # on localhost (doesn't get a region in the host header), it doesn't know what
    # region's backend should handle the traffic, and we use `find_region_by_value` to
    # solve that problem.
    def confirm_forgot_password(self) -> ActionResult:
        pass

    # Ditto the comment on confirm_forgot_password.
    def change_password(self) -> ActionResult:
        pass

    def admin_update_user_attributes(self) -> ActionResult:
        pass

    def admin_delete_user_attributes(self) -> ActionResult:
        pass

    def admin_user_global_sign_out(self) -> ActionResult:
        pass

    def global_sign_out(self) -> ActionResult:
        pass

    # Resource Server
    def create_resource_server(self) -> ActionResult:
        pass

    def describe_resource_server(self) -> ActionResult:
        pass

    def list_resource_servers(self) -> ActionResult:
        pass

    def sign_up(self) -> ActionResult:
        pass

    def confirm_sign_up(self) -> ActionResult:
        pass

    def initiate_auth(self) -> ActionResult:
        pass

    def associate_software_token(self) -> ActionResult:
        pass

    def verify_software_token(self) -> ActionResult:
        pass

    def set_user_mfa_preference(self) -> ActionResult:
        pass

    def admin_set_user_mfa_preference(self) -> ActionResult:
        pass

    def admin_set_user_password(self) -> ActionResult:
        pass

    def add_custom_attributes(self) -> ActionResult:
        pass

    def update_user_attributes(self) -> ActionResult:
        pass


class CognitoIdpJsonWebKeyResponse(BaseResponse):
    json_web_key = json.dumps(
        load_resource(__name__, "resources/jwks-public.json")
    ).encode("utf-8")

    def __init__(self) -> None:
        super().__init__(service_name="cognito-idp")

    @staticmethod
    def serve_json_web_key(*args) -> TYPE_RESPONSE:  # type: ignore
        pass
