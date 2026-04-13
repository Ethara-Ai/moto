from moto.core.responses import ActionResult, BaseResponse, EmptyResult, PaginatedResult

from .exceptions import (
    InvalidParameterCombinationException,
    InvalidParameterValueException,
    PasswordTooShort,
)
from .models import ElastiCacheBackend, elasticache_backends
from .utils import VALID_AUTH_MODE_KEYS, VALID_ENGINE_TYPES, AuthenticationTypes


class ElastiCacheResponse(BaseResponse):
    """Handler for ElastiCache requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="elasticache")
        self.automated_parameter_parsing = True

    @property
    def elasticache_backend(self) -> ElastiCacheBackend:
        """Return backend instance specific for this region."""
        pass

    def create_user(self) -> ActionResult:
        params = self._get_params()
        user_id = params.get("UserId")
        user_name = params.get("UserName")
        engine = params.get("Engine", "").lower()
        passwords = params.get("Passwords", [])
        no_password_required = self._get_bool_param("NoPasswordRequired")
        authentication_mode = params.get("AuthenticationMode")
        authentication_type = "null"
        tags = params.get("Tags")

        if no_password_required is not None:
            authentication_type = (
                AuthenticationTypes.NOPASSWORD.value
                if no_password_required
                else AuthenticationTypes.PASSWORD.value
            )

        if passwords:
            authentication_type = AuthenticationTypes.PASSWORD.value

        if engine not in VALID_ENGINE_TYPES:
            raise InvalidParameterValueException(
                f'Unknown parameter for Engine: "{engine}", must be one of: {", ".join(VALID_ENGINE_TYPES)}'
            )

        if authentication_mode:
            for key, _ in authentication_mode.items():
                if key not in VALID_AUTH_MODE_KEYS:
                    raise InvalidParameterValueException(
                        f'Unknown parameter in AuthenticationMode: "{key}", must be one of: {", ".join(VALID_AUTH_MODE_KEYS)}'
                    )

            authentication_type = authentication_mode.get("Type")
            authentication_passwords = authentication_mode.get("Passwords", [])

            if passwords and authentication_passwords:
                raise InvalidParameterCombinationException(
                    "Passwords provided via multiple arguments. Use only one argument"
                )

            # if passwords is empty, then we can use the authentication_passwords
            passwords = passwords if passwords else authentication_passwords

        if any(len(p) < 16 for p in passwords):
            raise PasswordTooShort

        access_string = params.get("AccessString")
        user = self.elasticache_backend.create_user(
            user_id=user_id,  # type: ignore[arg-type]
            user_name=user_name,  # type: ignore[arg-type]
            engine=engine,  # type: ignore[arg-type]
            passwords=passwords,
            access_string=access_string,  # type: ignore[arg-type]
            no_password_required=no_password_required,
            authentication_type=authentication_type,
            tags=tags,
        )
        return ActionResult(user)

    def delete_user(self) -> ActionResult:
        params = self._get_params()
        user_id = params.get("UserId")
        user = self.elasticache_backend.delete_user(user_id=user_id)  # type: ignore[arg-type]
        return ActionResult(user)

    def describe_users(self) -> ActionResult:
        pass

    def create_cache_cluster(self) -> ActionResult:
        pass

    def describe_cache_clusters(self) -> ActionResult:
        pass

    def delete_cache_cluster(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        arn = self._get_param("ResourceName")
        result = self.elasticache_backend.list_tags_for_resource(arn)
        return ActionResult({"TagList": result["Tags"]})

    def add_tags_to_resource(self) -> ActionResult:
        arn = self._get_param("ResourceName")
        tags = self._get_param("Tags", [])
        self.elasticache_backend.add_tags_to_resource(arn, tags)
        return EmptyResult()

    def remove_tags_from_resource(self) -> ActionResult:
        pass

    def create_cache_subnet_group(self) -> ActionResult:
        pass

    def describe_cache_subnet_groups(self) -> ActionResult:
        pass

    def create_replication_group(self) -> ActionResult:
        pass

    def describe_replication_groups(self) -> ActionResult:
        pass

    def delete_replication_group(self) -> ActionResult:
        pass

    def create_snapshot(self) -> ActionResult:
        snapshot_name = self._get_param("SnapshotName")
        replication_group_id = self._get_param("ReplicationGroupId")
        cache_cluster_id = self._get_param("CacheClusterId")
        kms_key_id = self._get_param("KmsKeyId")
        tags = self._get_param("Tags", [])

        snapshot = self.elasticache_backend.create_snapshot(
            snapshot_name=snapshot_name,
            replication_group_id=replication_group_id,
            cache_cluster_id=cache_cluster_id,
            kms_key_id=kms_key_id,
            tags=tags,
        )

        return ActionResult({"Snapshot": snapshot})

    def describe_snapshots(self) -> ActionResult:
        pass

    def delete_snapshot(self) -> ActionResult:
        pass
