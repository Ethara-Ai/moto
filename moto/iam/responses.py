from __future__ import annotations

from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.core.serialize import never_return, return_if_not_empty, url_encode

from .exceptions import NotFoundException
from .models import IAMBackend, User, iam_backends
from .utils import is_role_resource


class IamResponse(BaseResponse):
    # IAM is inconsistent in which attributes it returns for different operations,
    # and some attributes require specialized processing, so we need to explicitly
    # transform some individual response elements using specialized functions.
    #
    # IAM resource-listing operations, for example, return a subset of the available
    # attributes for the resource.
    # See: https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListRoles.html
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "CreatePolicyResponse.Policy.Description": never_return,
        "CreatePolicyResponse.Policy.Tags": return_if_not_empty,
        "CreateRoleResponse.Role.AssumeRolePolicyDocument": url_encode,
        "CreateRoleResponse.Role.PermissionsBoundary": return_if_not_empty,
        "CreateRoleResponse.Role.Tags": return_if_not_empty,
        "GetGroupPolicyResponse.PolicyDocument": url_encode,
        "GetPolicyResponse.Policy.Description": return_if_not_empty,
        "GetRolePolicyResponse.PolicyDocument": url_encode,
        "GetRoleResponse.Role.AssumeRolePolicyDocument": url_encode,
        "GetRoleResponse.Role.PermissionsBoundary": return_if_not_empty,
        "GetRoleResponse.Role.Tags": return_if_not_empty,
        "GetUserPolicyResponse.PolicyDocument": url_encode,
        "ListPoliciesResponse.Policies.Policy.Description": never_return,
        "ListPoliciesResponse.Policies.Policy.Tags": never_return,
        "ListRolesResponse.Roles.Role.PermissionsBoundary": never_return,
        "ListRolesResponse.Roles.Role.RoleLastUsed": never_return,
        "ListRolesResponse.Roles.Role.Tags": never_return,
        "ListUsersResponse.Users.User.Tags": never_return,
    }

    def __init__(self) -> None:
        super().__init__(service_name="iam")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> IAMBackend:
        return iam_backends[self.current_account][self.partition]

    def _determine_resource(self) -> str:
        pass

    def _resolve_resource_arn(self, role_name: str) -> str:
        pass

    def attach_role_policy(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        role_name = self._get_param("RoleName")
        self.backend.attach_role_policy(policy_arn, role_name)
        return EmptyResult()

    def detach_role_policy(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        policy_arn = self._get_param("PolicyArn")
        self.backend.detach_role_policy(policy_arn, role_name)
        return EmptyResult()

    def attach_group_policy(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        group_name = self._get_param("GroupName")
        self.backend.attach_group_policy(policy_arn, group_name)
        return EmptyResult()

    def detach_group_policy(self) -> ActionResult:
        pass

    def attach_user_policy(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        user_name = self._get_param("UserName")
        self.backend.attach_user_policy(policy_arn, user_name)
        return EmptyResult()

    def detach_user_policy(self) -> ActionResult:
        pass

    def create_policy(self) -> ActionResult:
        description = self._get_param("Description")
        path = self._get_param("Path")
        policy_document = self._get_param("PolicyDocument")
        policy_name = self._get_param("PolicyName")
        tags = self._get_param("Tags", [])
        policy = self.backend.create_policy(
            description, path, policy_document, policy_name, tags
        )
        result = {"Policy": policy}
        return ActionResult(result)

    def get_policy(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        policy = self.backend.get_policy(policy_arn)
        result = {"Policy": policy}
        return ActionResult(result)

    def list_attached_role_policies(self) -> ActionResult:
        marker = self._get_param("Marker")
        max_items = self._get_int_param("MaxItems", 100)
        path_prefix = self._get_param("PathPrefix", "/")
        role_name = self._get_param("RoleName")
        policies, marker = self.backend.list_attached_role_policies(
            role_name, marker=marker, max_items=max_items, path_prefix=path_prefix
        )
        result = {
            "AttachedPolicies": [
                {"PolicyName": p.name, "PolicyArn": p.arn} for p in policies
            ],
            "Marker": marker,
            "IsTruncated": bool(marker),
        }
        return ActionResult(result)

    def list_attached_group_policies(self) -> ActionResult:
        pass

    def list_attached_user_policies(self) -> ActionResult:
        pass

    def list_policies(self) -> ActionResult:
        pass

    def list_entities_for_policy(self) -> ActionResult:
        pass

    def set_default_policy_version(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        version_id = self._get_param("VersionId")
        self.backend.set_default_policy_version(policy_arn, version_id)
        return EmptyResult()

    def create_role(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        path = self._get_param("Path")
        assume_role_policy_document = self._get_param("AssumeRolePolicyDocument")
        permissions_boundary = self._get_param("PermissionsBoundary")
        description = self._get_param("Description")
        tags = self._get_param("Tags", [])
        max_session_duration = self._get_param("MaxSessionDuration", 3600)

        role = self.backend.create_role(
            role_name,
            assume_role_policy_document,
            path,
            permissions_boundary,
            description,
            tags,
            max_session_duration,
        )
        result = {"Role": role}
        return ActionResult(result)

    def get_role(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        role = self.backend.get_role(role_name)
        result = {"Role": role}
        return ActionResult(result)

    def delete_role(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        self.backend.delete_role(role_name)
        return EmptyResult()

    def list_role_policies(self) -> ActionResult:
        pass

    def put_role_policy(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        policy_name = self._get_param("PolicyName")
        policy_document = self._get_param("PolicyDocument")
        self.backend.put_role_policy(role_name, policy_name, policy_document)
        return EmptyResult()

    def delete_role_policy(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        policy_name = self._get_param("PolicyName")
        self.backend.delete_role_policy(role_name, policy_name)
        return EmptyResult()

    def get_role_policy(self) -> ActionResult:
        pass

    def update_assume_role_policy(self) -> ActionResult:
        pass

    def update_role_description(self) -> ActionResult:
        pass

    def update_role(self) -> ActionResult:
        role_name = self._get_param("RoleName")
        description = self._get_param("Description")
        max_session_duration = self._get_param("MaxSessionDuration", 3600)
        self.backend.update_role(role_name, description, max_session_duration)
        return EmptyResult()

    def put_role_permissions_boundary(self) -> ActionResult:
        pass

    def delete_role_permissions_boundary(self) -> ActionResult:
        pass

    def create_policy_version(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        policy_document = self._get_param("PolicyDocument")
        set_as_default = self._get_param("SetAsDefault", False)
        policy_version = self.backend.create_policy_version(
            policy_arn, policy_document, set_as_default
        )
        result = {"PolicyVersion": policy_version}
        return ActionResult(result)

    def get_policy_version(self) -> ActionResult:
        pass

    def list_policy_versions(self) -> ActionResult:
        pass

    def list_policy_tags(self) -> ActionResult:
        pass

    def tag_policy(self) -> ActionResult:
        pass

    def untag_policy(self) -> ActionResult:
        pass

    def delete_policy_version(self) -> ActionResult:
        pass

    def create_instance_profile(self) -> ActionResult:
        profile_name = self._get_param("InstanceProfileName")
        path = self._get_param("Path", "/")
        tags = self._get_param("Tags", [])

        profile = self.backend.create_instance_profile(
            profile_name, path, role_names=[], tags=tags
        )
        result = {"InstanceProfile": profile}
        return ActionResult(result)

    def delete_instance_profile(self) -> ActionResult:
        profile_name = self._get_param("InstanceProfileName")

        self.backend.delete_instance_profile(profile_name)
        return EmptyResult()

    def get_instance_profile(self) -> ActionResult:
        profile_name = self._get_param("InstanceProfileName")
        profile = self.backend.get_instance_profile(profile_name)

        result = {"InstanceProfile": profile}
        return ActionResult(result)

    def add_role_to_instance_profile(self) -> ActionResult:
        profile_name = self._get_param("InstanceProfileName")
        role_name = self._get_param("RoleName")

        self.backend.add_role_to_instance_profile(profile_name, role_name)
        return EmptyResult()

    def remove_role_from_instance_profile(self) -> ActionResult:
        pass

    def list_roles(self) -> ActionResult:
        pass

    def list_instance_profiles(self) -> ActionResult:
        pass

    def list_instance_profiles_for_role(self) -> ActionResult:
        pass

    def upload_server_certificate(self) -> ActionResult:
        pass

    def list_server_certificates(self) -> ActionResult:
        pass

    def get_server_certificate(self) -> ActionResult:
        pass

    def delete_server_certificate(self) -> ActionResult:
        pass

    def create_group(self) -> ActionResult:
        pass

    def get_group(self) -> ActionResult:
        group_name = self._get_param("GroupName")

        group = self.backend.get_group(group_name)
        result = {"Group": group, "Users": group.users}
        return ActionResult(result)

    def list_groups(self) -> ActionResult:
        pass

    def list_groups_for_user(self) -> ActionResult:
        pass

    def put_group_policy(self) -> ActionResult:
        group_name = self._get_param("GroupName")
        policy_name = self._get_param("PolicyName")
        policy_document = self._get_param("PolicyDocument")
        self.backend.put_group_policy(group_name, policy_name, policy_document)
        return EmptyResult()

    def list_group_policies(self) -> ActionResult:
        pass

    def get_group_policy(self) -> ActionResult:
        pass

    def delete_group_policy(self) -> ActionResult:
        group_name = self._get_param("GroupName")
        policy_name = self._get_param("PolicyName")
        self.backend.delete_group_policy(group_name, policy_name)
        return EmptyResult()

    def delete_group(self) -> ActionResult:
        pass

    def update_group(self) -> ActionResult:
        pass

    def create_user(self) -> ActionResult:
        user_name = self._get_param("UserName")
        path = self._get_param("Path")
        tags = self._get_param("Tags", [])
        user = self.backend.create_user(
            self.region, user_name=user_name, path=path, tags=tags
        )
        result = {"User": user}
        return ActionResult(result)

    def get_user(self) -> ActionResult:
        user_name = self._get_param("UserName")
        if not user_name:
            access_key_id = self.get_access_key()
            user = self.backend.get_user_from_access_key_id(access_key_id)
            if user is None:
                user = User(
                    self.current_account, region_name=self.region, name="default_user"
                )
        else:
            user = self.backend.get_user(user_name)
        result = {"User": user}
        return ActionResult(result)

    def list_users(self) -> ActionResult:
        path_prefix = self._get_param("PathPrefix")
        marker = self._get_param("Marker")
        max_items = self._get_param("MaxItems")
        users = self.backend.list_users(path_prefix, marker, max_items)
        result = {"Users": users, "IsTruncated": False}
        return ActionResult(result)

    def update_user(self) -> ActionResult:
        pass

    def create_login_profile(self) -> ActionResult:
        pass

    def get_login_profile(self) -> ActionResult:
        pass

    def update_login_profile(self) -> ActionResult:
        pass

    def add_user_to_group(self) -> ActionResult:
        pass

    def remove_user_from_group(self) -> ActionResult:
        pass

    def get_user_policy(self) -> ActionResult:
        pass

    def list_user_policies(self) -> ActionResult:
        pass

    def list_user_tags(self) -> ActionResult:
        pass

    def put_user_policy(self) -> ActionResult:
        user_name = self._get_param("UserName")
        policy_name = self._get_param("PolicyName")
        policy_document = self._get_param("PolicyDocument")

        self.backend.put_user_policy(user_name, policy_name, policy_document)
        return EmptyResult()

    def delete_user_policy(self) -> ActionResult:
        user_name = self._get_param("UserName")
        policy_name = self._get_param("PolicyName")

        self.backend.delete_user_policy(user_name, policy_name)
        return EmptyResult()

    def create_access_key(self) -> ActionResult:
        user_name = self._get_param("UserName")
        if not user_name:
            access_key_id = self.get_access_key()
            access_key = self.backend.get_access_key_last_used(access_key_id)
            user_name = access_key["user_name"]

        key = self.backend.create_access_key(user_name)
        result = {"AccessKey": key}
        return ActionResult(result)

    def update_access_key(self) -> ActionResult:
        user_name = self._get_param("UserName")
        access_key_id = self._get_param("AccessKeyId")
        status = self._get_param("Status")
        if not user_name:
            access_key = self.backend.get_access_key_last_used(access_key_id)
            user_name = access_key["user_name"]

        self.backend.update_access_key(user_name, access_key_id, status)
        return EmptyResult()

    def get_access_key_last_used(self) -> ActionResult:
        access_key_id = self._get_param("AccessKeyId")
        last_used_response = self.backend.get_access_key_last_used(access_key_id)
        user_name = last_used_response["user_name"]
        last_used = last_used_response["last_used"]
        if last_used:
            last_used = {
                "LastUsedDate": last_used.timestamp,
                "Region": last_used.region,
                "ServiceName": last_used.service,
            }
        else:
            last_used = {"LastUsedDate": None, "Region": "N/A", "ServiceName": "N/A"}
        result = {
            "UserName": user_name,
            "AccessKeyLastUsed": last_used,
        }
        return ActionResult(result)

    def list_access_keys(self) -> ActionResult:
        user_name = self._get_param("UserName")
        if not user_name:
            access_key_id = self.get_access_key()
            access_key = self.backend.get_access_key_last_used(access_key_id)
            user_name = access_key["user_name"]
        keys = self.backend.list_access_keys(user_name)
        result = {"UserName": user_name, "AccessKeyMetadata": keys}
        return ActionResult(result)

    def delete_access_key(self) -> ActionResult:
        user_name = self._get_param("UserName")
        access_key_id = self._get_param("AccessKeyId")
        if not user_name:
            access_key = self.backend.get_access_key_last_used(access_key_id)
            user_name = access_key["user_name"]

        self.backend.delete_access_key(access_key_id, user_name)
        return EmptyResult()

    def upload_ssh_public_key(self) -> ActionResult:
        pass

    def get_ssh_public_key(self) -> ActionResult:
        pass

    def list_ssh_public_keys(self) -> ActionResult:
        pass

    def update_ssh_public_key(self) -> ActionResult:
        pass

    def delete_ssh_public_key(self) -> ActionResult:
        pass

    def deactivate_mfa_device(self) -> ActionResult:
        pass

    def enable_mfa_device(self) -> ActionResult:
        pass

    def list_mfa_devices(self) -> ActionResult:
        pass

    def create_virtual_mfa_device(self) -> ActionResult:
        pass

    def delete_virtual_mfa_device(self) -> ActionResult:
        pass

    def list_virtual_mfa_devices(self) -> ActionResult:
        pass

    def delete_user(self) -> ActionResult:
        user_name = self._get_param("UserName")
        self.backend.delete_user(user_name)
        return EmptyResult()

    def delete_policy(self) -> ActionResult:
        policy_arn = self._get_param("PolicyArn")
        self.backend.delete_policy(policy_arn)
        return EmptyResult()

    def delete_login_profile(self) -> ActionResult:
        pass

    def generate_credential_report(self) -> ActionResult:
        pass

    def get_credential_report(self) -> ActionResult:
        pass

    def list_account_aliases(self) -> ActionResult:
        pass

    def create_account_alias(self) -> ActionResult:
        pass

    def delete_account_alias(self) -> ActionResult:
        pass

    def get_account_authorization_details(self) -> ActionResult:
        pass

    def create_saml_provider(self) -> ActionResult:
        pass

    def update_saml_provider(self) -> ActionResult:
        pass

    def delete_saml_provider(self) -> ActionResult:
        pass

    def list_saml_providers(self) -> ActionResult:
        pass

    def get_saml_provider(self) -> ActionResult:
        pass

    def upload_signing_certificate(self) -> ActionResult:
        pass

    def update_signing_certificate(self) -> ActionResult:
        pass

    def delete_signing_certificate(self) -> ActionResult:
        user_name = self._get_param("UserName")
        cert_id = self._get_param("CertificateId")

        self.backend.delete_signing_certificate(user_name, cert_id)
        return EmptyResult()

    def list_signing_certificates(self) -> ActionResult:
        user_name = self._get_param("UserName")

        certs = self.backend.list_signing_certificates(user_name)
        result = {"UserName": user_name, "Certificates": certs}
        return ActionResult(result)

    def list_role_tags(self) -> ActionResult:
        pass

    def tag_role(self) -> ActionResult:
        pass

    def untag_role(self) -> ActionResult:
        pass

    def create_open_id_connect_provider(self) -> ActionResult:
        pass

    def update_open_id_connect_provider_thumbprint(self) -> ActionResult:
        pass

    def tag_open_id_connect_provider(self) -> ActionResult:
        pass

    def untag_open_id_connect_provider(self) -> ActionResult:
        pass

    def list_open_id_connect_provider_tags(self) -> ActionResult:
        pass

    def delete_open_id_connect_provider(self) -> ActionResult:
        pass

    def get_open_id_connect_provider(self) -> ActionResult:
        pass

    def list_open_id_connect_providers(self) -> ActionResult:
        pass

    def update_account_password_policy(self) -> ActionResult:
        pass

    def get_account_password_policy(self) -> ActionResult:
        pass

    def delete_account_password_policy(self) -> ActionResult:
        pass

    def get_account_summary(self) -> ActionResult:
        pass

    def tag_user(self) -> ActionResult:
        pass

    def untag_user(self) -> ActionResult:
        pass

    def create_service_linked_role(self) -> ActionResult:
        pass

    def delete_service_linked_role(self) -> ActionResult:
        pass

    def get_service_linked_role_deletion_status(self) -> ActionResult:
        pass

    def tag_instance_profile(self) -> ActionResult:
        pass

    def untag_instance_profile(self) -> ActionResult:
        pass
