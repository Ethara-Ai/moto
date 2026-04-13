import io
import re
import urllib.parse
from collections.abc import Iterator
from typing import Any, Optional, Union
from urllib.parse import parse_qs, unquote, urlencode, urlparse, urlunparse
from xml.dom import minidom
from xml.parsers.expat import ExpatError

import xmltodict

from moto import settings
from moto.core.common_types import TYPE_RESPONSE
from moto.core.mime_types import APP_XML
from moto.core.responses import ActionResult, BaseResponse, EmptyResult
from moto.core.utils import (
    ALT_DOMAIN_SUFFIXES,
    ensure_boolean,
    extract_region_from_aws_authorization,
    path_url,
    str_to_rfc_1123_datetime,
)
from moto.s3bucket_path.utils import (
    bucket_name_from_url as bucketpath_bucket_name_from_url,
)
from moto.s3bucket_path.utils import (
    parse_key_name as bucketpath_parse_key_name,
)
from moto.utilities.utils import PARTITION_NAMES, get_partition

from ..core.exceptions import SignatureDoesNotMatchError
from .exceptions import (
    AccessForbidden,
    BucketAccessDeniedError,
    BucketAlreadyExists,
    BucketAlreadyOwnedByYou,
    BucketNotEmpty,
    DuplicateTagKeys,
    HeadOnDeleteMarker,
    IllegalLocationConstraintException,
    IncompatibleLocationConstraintException,
    InvalidContinuationToken,
    InvalidLocationConstraintException,
    InvalidMaxPartArgument,
    InvalidMaxPartNumberArgument,
    InvalidNamespaceHeaderException,
    InvalidNotificationARN,
    InvalidObjectState,
    InvalidPartOrder,
    InvalidRange,
    LockNotEnabled,
    MalformedACLError,
    MalformedXML,
    MethodNotAllowed,
    MissingBucket,
    MissingKey,
    MissingRequestBody,
    MissingUploadObjectWithObjectLockHeaders,
    MissingVersion,
    NoSuchBucketPolicy,
    NoSuchCORSConfiguration,
    NoSuchLifecycleConfiguration,
    NoSuchTagSet,
    NoSuchWebsiteConfiguration,
    NoSystemTags,
    NotAnIntegerException,
    ObjectNotInActiveTierError,
    OwnershipControlsNotFoundError,
    PreconditionFailed,
    RangeNotSatisfiable,
    ReplicationConfigurationNotFoundError,
    S3AclAndGrantError,
    S3ClientError,
    ServerSideEncryptionConfigurationNotFoundError,
    VersioningNotEnabledForReplication,
)
from .models import (
    FakeAcl,
    FakeBucket,
    FakeDeleteMarker,
    FakeGrant,
    FakeGrantee,
    FakeKey,
    S3Backend,
    TransitionDefaultMinimumObjectSize,
    get_canned_acl,
    s3_backends,
)
from .select_object_content import serialize_select
from .utils import (
    ARCHIVE_STORAGE_CLASSES,
    bucket_name_from_url,
    compute_checksum,
    cors_matches_origin,
    metadata_from_headers,
    parse_region_from_url,
)

DEFAULT_REGION_NAME = "us-east-1"

ACTION_MAP = {
    "BUCKET": {
        "HEAD": {"DEFAULT": "HeadBucket"},
        "GET": {
            "uploads": "ListBucketMultipartUploads",
            "location": "GetBucketLocation",
            "lifecycle": "GetLifecycleConfiguration",
            "versioning": "GetBucketVersioning",
            "policy": "GetBucketPolicy",
            "website": "GetBucketWebsite",
            "acl": "GetBucketAcl",
            "tagging": "GetBucketTagging",
            "logging": "GetBucketLogging",
            "cors": "GetBucketCORS",
            "notification": "GetBucketNotification",
            "accelerate": "GetAccelerateConfiguration",
            "versions": "ListBucketVersions",
            "public_access_block": "GetPublicAccessBlock",
            "DEFAULT": "ListBucket",
        },
        "PUT": {
            "lifecycle": "PutLifecycleConfiguration",
            "versioning": "PutBucketVersioning",
            "policy": "PutBucketPolicy",
            "website": "PutBucketWebsite",
            "acl": "PutBucketAcl",
            "tagging": "PutBucketTagging",
            "logging": "PutBucketLogging",
            "cors": "PutBucketCORS",
            "notification": "PutBucketNotification",
            "accelerate": "PutAccelerateConfiguration",
            "public_access_block": "PutPublicAccessBlock",
            "DEFAULT": "CreateBucket",
        },
        "DELETE": {
            "lifecycle": "PutLifecycleConfiguration",
            "policy": "DeleteBucketPolicy",
            "website": "DeleteBucketWebsite",
            "tagging": "PutBucketTagging",
            "cors": "PutBucketCORS",
            "public_access_block": "DeletePublicAccessBlock",
            "DEFAULT": "DeleteBucket",
        },
    },
    "KEY": {
        "HEAD": {"DEFAULT": "GetObject"},
        "GET": {
            "uploadId": "ListMultipartUploadParts",
            "acl": "GetObjectAcl",
            "tagging": "GetObjectTagging",
            "versionId": "GetObjectVersion",
            "DEFAULT": "GetObject",
        },
        "PUT": {
            "acl": "PutObjectAcl",
            "tagging": "PutObjectTagging",
            "DEFAULT": "PutObject",
        },
        "DELETE": {
            "uploadId": "AbortMultipartUpload",
            "versionId": "DeleteObjectVersion",
            "DEFAULT": "DeleteObject",
        },
        "POST": {
            "uploads": "PutObject",
            "restore": "RestoreObject",
            "uploadId": "PutObject",
            "select": "SelectObject",
        },
    },
    "CONTROL": {
        "GET": {"publicAccessBlock": "GetPublicAccessBlock"},
        "PUT": {"publicAccessBlock": "PutPublicAccessBlock"},
        "DELETE": {"publicAccessBlock": "DeletePublicAccessBlock"},
    },
}


def parse_key_name(pth: str) -> str:
    # strip the first '/' left by urlparse
    return pth[1:] if pth.startswith("/") else pth


class S3Response(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="s3")
        # Whatever format requests come in, we should never touch them
        # There are some nuances here - this decision should be method-specific, instead of service-specific
        # E.G.: we don't want to touch put_object(), but we might have to decompress put_object_configuration()
        # Taking the naive approach to never decompress anything from S3 for now
        self.allow_request_decompression = False

    def setup_class(self, request: Any, full_url: str, headers: Any) -> None:  # type: ignore[override]
        pass

    def get_safe_path(self) -> str:
        return unquote(self.raw_path)

    @property
    def is_access_point(self) -> bool:
        pass

    @property
    def backend(self) -> S3Backend:
        return s3_backends[self.current_account][get_partition(self.region)]

    @property
    def should_autoescape(self) -> bool:
        pass

    def abort_multipart_upload(self) -> TYPE_RESPONSE:
        pass

    def all_buckets(self) -> TYPE_RESPONSE:
        pass

    def subdomain_based_buckets(self, request: Any) -> bool:
        if settings.S3_IGNORE_SUBDOMAIN_BUCKETNAME:
            return False
        host = request.headers.get("host", request.headers.get("Host"))
        if not host:
            host = urlparse(request.url).netloc

        custom_endpoints = settings.get_s3_custom_endpoints()
        if (
            host
            and custom_endpoints
            and any(host in endpoint for endpoint in custom_endpoints)
        ):
            # Default to path-based buckets for S3-compatible SDKs (Ceph, DigitalOcean Spaces, etc)
            return False

        if (
            not host
            or host.startswith("localhost")
            or host.startswith("localstack")
            or host.startswith("host.docker.internal")
            or re.match(r"^[^.]+$", host)
            or re.match(r"^.*\.svc\.cluster\.local:?\d*$", host)
        ):
            # Default to path-based buckets for (1) localhost, (2) localstack hosts (e.g. localstack.dev),
            # (3) local host names that do not contain a "." (e.g., Docker container host names), or
            # (4) kubernetes host names
            return False

        match = re.match(r"^([^\[\]:]+)(:\d+)?$", host)
        if match:
            match = re.match(
                r"((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)(\.|$)){4}", match.groups()[0]
            )
            if match:
                return False

        match = re.match(r"^\[(.+)\](:\d+)?$", host)
        if match:
            match = re.match(
                r"^(((?=.*(::))(?!.*\3.+\3))\3?|[\dA-F]{1,4}:)([\dA-F]{1,4}(\3|:\b)|\2){5}(([\dA-F]{1,4}(\3|:\b|$)|\2){2}|(((2[0-4]|1\d|[1-9])?\d|25[0-5])\.?\b){4})\Z",
                match.groups()[0],
                re.IGNORECASE,
            )
            if match:
                return False

        path_based = (
            host == "s3.amazonaws.com"
            or re.match(
                r"s3[\.\-](?:(?:dualstack|fips)[\.\-])?([^.]*)\.amazonaws\.com", host
            )
            or any(
                re.match(
                    r"s3[\.\-](?:(?:dualstack|fips)[\.\-])?([^.]*)\." + suffix, host
                )
                for suffix in ALT_DOMAIN_SUFFIXES
            )
        )
        return not path_based

    def is_delete_keys(self) -> bool:
        pass

    def parse_bucket_name_from_url(self, request: Any, url: str) -> str:
        pass

    def parse_key_name(self) -> str:
        url = self.get_safe_path()
        if self.subdomain_based_buckets(self.request):
            return parse_key_name(url)
        else:
            return bucketpath_parse_key_name(url)

    @classmethod
    def ambiguous_dispatch(cls, *args: Any, **kwargs: Any) -> TYPE_RESPONSE:
        pass

    @classmethod
    def bucket_dispatch(cls, *args: Any, **kwargs: Any) -> TYPE_RESPONSE:
        pass

    @classmethod
    def key_dispatch(cls, *args: Any, **kwargs: Any) -> TYPE_RESPONSE:
        pass

    def ambiguous_response(
        self, request: Any, full_url: str, headers: Any
    ) -> TYPE_RESPONSE:
        # Depending on which calling format the client is using, we don't know
        # if this is a bucket or key request so we have to check
        pass

    def bucket_response(
        self, request: Any, full_url: str, headers: Any
    ) -> TYPE_RESPONSE:
        pass

    @classmethod
    def _send_response(
        cls, response: Union[TYPE_RESPONSE, str, bytes]
    ) -> TYPE_RESPONSE:  # type: ignore
        pass

    def _bucket_response(
        self, request: Any, full_url: str
    ) -> Union[str, TYPE_RESPONSE]:
        pass

    def _get_querystring(self, request: Any, full_url: str) -> dict[str, Any]:
        # Flask's Request has the querystring already parsed
        # In ServerMode, we can use this, instead of manually parsing this
        if hasattr(request, "args"):
            query_dict = {}
            for key, val in dict(request.args).items():
                # The parse_qs-method returns List[str, List[Any]]
                # Ensure that we confirm to the same response-type here
                query_dict[key] = val if isinstance(val, list) else [val]
            return query_dict

        parsed_url = urlparse(full_url)
        # full_url can be one of two formats, depending on the version of werkzeug used:
        # http://foobaz.localhost:5000/?prefix=bar%2Bbaz
        # http://foobaz.localhost:5000/?prefix=bar+baz
        # Werkzeug helpfully encodes the plus-sign for us, from >= 2.1.0
        # However, the `parse_qs` method will (correctly) replace '+' with a space
        #
        # Workaround - manually reverse the encoding.
        # Keep the + encoded, ensuring that parse_qsl doesn't replace it, and parse_qsl will unquote it afterwards
        qs = (parsed_url.query or "").replace("+", "%2B")
        return parse_qs(qs, keep_blank_values=True)

    def head_bucket(self) -> TYPE_RESPONSE:
        pass

    def _set_cors_headers_options(
        self, headers: dict[str, str], bucket: FakeBucket
    ) -> None:
        """
        TODO: smarter way of matching the right CORS rule:
        See https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html

        "When Amazon S3 receives a preflight request from a browser, it evaluates
        the CORS configuration for the bucket and uses the first CORSRule rule
        that matches the incoming browser request to enable a cross-origin request."
        This here just uses all rules and the last rule will override the previous ones
        if they are re-defining the same headers.
        """
        pass

    def _response_options(
        self, headers: dict[str, str], bucket_name: str
    ) -> TYPE_RESPONSE:
        # Return 200 with the headers from the bucket CORS configuration
        pass

    @staticmethod
    def _acl_to_dict(acl: Any) -> dict[str, Any]:
        """Convert an ACL object to a dict matching the botocore shape.

        Mirrors the logic and hardcoded values from the original
        S3_OBJECT_ACL_RESPONSE Jinja template.
        """
        pass

    def _get_cors_headers_other(self) -> dict[str, Any]:
        """
        Returns a dictionary with the appropriate CORS headers
        Should be used for non-OPTIONS requests only
        Applicable if the 'Origin' header matches one of a CORS-rules - returns an empty dictionary otherwise
        """
        response_headers: dict[str, Any] = {}
        try:
            origin = self.headers.get("Origin")
            if not origin:
                return response_headers
            bucket = self.backend.get_bucket(self.bucket_name)

            def _to_string(header: Union[list[str], str]) -> str:
                # We allow list and strs in header values. Transform lists in comma-separated strings
                if isinstance(header, list):
                    return ", ".join(header)
                return header

            for cors_rule in bucket.cors:
                if cors_rule.allowed_origins is not None:
                    if cors_matches_origin(origin, cors_rule.allowed_origins):
                        response_headers["Access-Control-Allow-Origin"] = origin
                        if cors_rule.allowed_methods is not None:
                            response_headers["Access-Control-Allow-Methods"] = (
                                _to_string(cors_rule.allowed_methods)
                            )
                        if cors_rule.allowed_headers is not None:
                            response_headers["Access-Control-Allow-Headers"] = (
                                _to_string(cors_rule.allowed_headers)
                            )
                        if cors_rule.exposed_headers is not None:
                            response_headers["Access-Control-Expose-Headers"] = (
                                _to_string(cors_rule.exposed_headers)
                            )
                        if cors_rule.max_age_seconds is not None:
                            response_headers["Access-Control-Max-Age"] = _to_string(
                                cors_rule.max_age_seconds
                            )

                        return response_headers
        except S3ClientError:
            pass
        return response_headers

    def _bucket_response_get(
        self, bucket_name: str, querystring: dict[str, Any]
    ) -> Union[str, TYPE_RESPONSE]:
        pass

    def _set_action(
        self, action_resource_type: str, method: str, querystring: dict[str, Any]
    ) -> None:
        pass

    def list_multipart_uploads(self) -> TYPE_RESPONSE:
        pass

    def list_objects(self) -> TYPE_RESPONSE:
        bucket = self.backend.get_bucket(self.bucket_name)
        querystring = self._get_querystring(self.request, self.uri)
        prefix = querystring.get("prefix", [None])[0]
        if prefix and isinstance(prefix, bytes):
            prefix = prefix.decode("utf-8")
        delimiter = self.querystring.get("delimiter", [None])[0]
        max_keys = int(
            self.querystring.get("max-keys", [settings.get_s3_default_max_keys()])[0]
        )
        marker = self.querystring.get("marker", [None])[0]
        encoding_type = self.querystring.get("encoding-type", [None])[0]

        (
            result_keys,
            result_folders,
            is_truncated,
            next_marker,
        ) = self.backend.list_objects(
            bucket=bucket,
            prefix=prefix,
            delimiter=delimiter,
            marker=marker,
            max_keys=max_keys,
        )

        contents = [
            {
                "Key": key.safe_name(encoding_type),
                "LastModified": key.last_modified_ISO8601,
                "ETag": key.etag,
                "Size": key.size,
                "StorageClass": key.storage_class,
                "Owner": {
                    "ID": "75aa57f09aa0c8caeab4f8c24e99d10f8e7faeebf76c078efc7c6caea54ba06a",
                    "DisplayName": "webfile",
                },
            }
            for key in result_keys
        ]

        result: dict[str, Any] = {
            "Name": bucket.name,
            "MaxKeys": max_keys,
            "IsTruncated": is_truncated,
            "Contents": contents,
        }
        if prefix is not None:
            result["Prefix"] = prefix
        if delimiter:
            result["Delimiter"] = delimiter
            result["CommonPrefixes"] = [{"Prefix": folder} for folder in result_folders]
        if encoding_type:
            result["EncodingType"] = encoding_type
        if next_marker:
            result["NextMarker"] = next_marker

        self.data["Action"] = "ListObjects"
        return self.serialized(ActionResult(result))

    def list_objects_v2(self) -> TYPE_RESPONSE:
        pass

    def list_object_versions(self) -> TYPE_RESPONSE:
        delimiter = self.querystring.get("delimiter", [None])[0]
        key_marker = self.querystring.get("key-marker", [None])[0]
        max_keys = int(
            self.querystring.get("max-keys", [settings.get_s3_default_max_keys()])[0]
        )
        querystring = self._get_querystring(self.request, self.uri)
        prefix = querystring.get("prefix", [""])[0]
        version_id_marker = self.querystring.get("version-id-marker", [None])[0]

        bucket = self.backend.get_bucket(self.bucket_name)
        (
            versions,
            common_prefixes,
            delete_markers,
            next_key_marker,
            next_version_id_marker,
        ) = self.backend.list_object_versions(
            self.bucket_name,
            delimiter=delimiter,
            key_marker=key_marker,
            max_keys=max_keys,
            prefix=prefix,
            version_id_marker=version_id_marker,
        )
        key_list = versions

        is_truncated = next_key_marker is not None

        owner = {
            "ID": "75aa57f09aa0c8caeab4f8c24e99d10f8e7faeebf76c078efc7c6caea54ba06a",
            "DisplayName": "webfile",
        }
        version_list = [
            {
                "Key": key.name,
                "VersionId": key.version_id if key.version_id is not None else "null",
                "IsLatest": getattr(key, "is_latest", False),
                "LastModified": key.last_modified_ISO8601,
                "ETag": key.etag,
                "Size": key.size,
                "StorageClass": key.storage_class,
                "Owner": owner,
            }
            for key in key_list
        ]
        delete_marker_list = [
            {
                "Key": marker.name,
                "VersionId": marker.version_id,
                "IsLatest": getattr(marker, "is_latest", False),
                "LastModified": marker.last_modified_ISO8601,
                "Owner": owner,
            }
            for marker in delete_markers
        ]

        result: dict[str, Any] = {
            "Name": bucket.name,
            "Prefix": prefix if prefix is not None else None,
            "Delimiter": delimiter,
            "KeyMarker": key_marker or "",
            "VersionIdMarker": version_id_marker or "",
            "MaxKeys": max_keys,
            "IsTruncated": is_truncated,
            "Versions": version_list,
            "DeleteMarkers": delete_marker_list,
        }
        if common_prefixes:
            result["CommonPrefixes"] = [{"Prefix": p} for p in common_prefixes]
        if is_truncated:
            result["NextKeyMarker"] = next_key_marker
            result["NextVersionIdMarker"] = next_version_id_marker

        self.data["Action"] = "ListObjectVersions"
        return self.serialized(ActionResult(result))

    @staticmethod
    def _split_truncated_keys(truncated_keys: Any) -> Any:  # type: ignore[misc]
        pass

    def _get_location_constraint(self) -> Optional[str]:
        pass

    def _parse_pab_config(self) -> dict[str, Any]:
        pass

    def _bucket_response_put(
        self,
        request: Any,
        bucket_name: str,
        querystring: dict[str, Any],
    ) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_accelerate_configuration(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_acl(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_cors(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_encryption(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_lifecycle(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_location(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_logging(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_notification(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_ownership_controls(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_policy(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_replication(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_tags(self) -> Union[str, TYPE_RESPONSE]:
        pass

    def get_bucket_versioning(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_website(self) -> TYPE_RESPONSE:
        pass

    def get_object_acl(self) -> TYPE_RESPONSE:
        pass

    def get_object_lock_configuration(self) -> TYPE_RESPONSE:
        (
            lock_enabled,
            mode,
            days,
            years,
        ) = self.backend.get_object_lock_configuration(self.bucket_name)
        config: dict[str, Any] = {
            "ObjectLockEnabled": "Enabled" if lock_enabled else "Disabled",
        }
        if mode:
            config["Rule"] = {
                "DefaultRetention": {
                    "Mode": mode,
                    "Days": days,
                    "Years": years,
                },
            }
        self.data["Action"] = "GetObjectLockConfiguration"
        return self.serialized(ActionResult({"ObjectLockConfiguration": config}))

    def get_public_access_block(self) -> TYPE_RESPONSE:
        pass

    def get_bucket_inventory_configuration(self) -> TYPE_RESPONSE:
        pass

    def list_bucket_inventory_configurations(self) -> TYPE_RESPONSE:
        pass

    def _bucket_response_delete(
        self, bucket_name: str, querystring: dict[str, Any]
    ) -> TYPE_RESPONSE:
        pass

    def delete_bucket(self) -> TYPE_RESPONSE:
        self.data["Action"] = "DeleteBucket"
        removed_bucket = self.backend.delete_bucket(self.bucket_name)
        if removed_bucket:
            # Bucket exists
            return self.serialized(EmptyResult())
        else:
            # Tried to delete a bucket that still has keys
            raise BucketNotEmpty(bucket_name=self.bucket_name)

    def delete_bucket_ownership_controls(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_replication(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_encryption(self) -> TYPE_RESPONSE:
        pass

    def delete_public_access_block(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_lifecycle(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_cors(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_website(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_tagging(self) -> TYPE_RESPONSE:
        pass

    def delete_bucket_policy(self) -> TYPE_RESPONSE:
        pass

    def _bucket_response_post(self, request: Any, bucket_name: str) -> TYPE_RESPONSE:
        pass

    @staticmethod
    def _get_path(request: Any) -> str:  # type: ignore[misc]
        pass

    def _bucket_response_delete_keys(
        self, bucket_name: str, authenticated: bool = True
    ) -> TYPE_RESPONSE:
        pass

    def _handle_range_header(
        self, request: Any, response_headers: dict[str, Any], response_content: Any
    ) -> TYPE_RESPONSE:
        pass

    def _handle_v4_chunk_signatures(self, body: bytes, content_length: int) -> bytes:
        pass

    def _handle_encoded_body(self, body: Union[io.BufferedIOBase, bytes]) -> bytes:
        pass
        # last line should equal
        # amz-checksum-sha256:<..>\r\n

    def key_response(
        self, request: Any, full_url: str, headers: dict[str, Any]
    ) -> TYPE_RESPONSE:
        # Key and Control are lumped in because splitting out the regex is too much of a pain :/
        pass

    def _key_response(self, request: Any, full_url: str) -> TYPE_RESPONSE:
        pass

    def _key_response_get(self, query: dict[str, Any], key_name: str) -> TYPE_RESPONSE:
        pass

    def get_object(self) -> TYPE_RESPONSE:
        key, not_modified = self._get_key()
        response_headers = self._get_cors_headers_other()

        if key.version_id != "null":
            response_headers["x-amz-version-id"] = key.version_id

        response_headers.update(key.response_dict)

        if not_modified:
            # Real S3 omits any content-* headers for a 304
            for header in list(response_headers.keys()):
                if header.startswith("content-"):
                    response_headers.pop(header)
            return 304, response_headers, "Not Modified"

        # set the checksum after not_modified has been checked
        if (
            self.headers.get("x-amz-checksum-mode") == "ENABLED"
            and key.checksum_algorithm
        ):
            qualified_checksum = key.checksum_value
            if key.checksum_type == "COMPOSITE":
                qualified_checksum = f"{key.checksum_value}-{key.checksum_parts}"

            response_headers[f"x-amz-checksum-{key.checksum_algorithm.lower()}"] = (
                qualified_checksum
            )

            if key.checksum_type:
                response_headers["x-amz-checksum-type"] = key.checksum_type

        response_headers.update(key.metadata)
        response_headers.update({"Accept-Ranges": "bytes"})

        part_number = self._get_int_param("partNumber")
        if part_number:
            if key.multipart:
                # TODO
                pass
            else:
                if part_number > 1:
                    raise RangeNotSatisfiable
                response_headers["content-range"] = f"bytes 0-{key.size - 1}/{key.size}"
                return 206, response_headers, key.value
        return 200, response_headers, key.value

    def get_object_attributes(self) -> TYPE_RESPONSE:
        # Get the Key, but do not validate StorageClass - we can retrieve the attributes of Glacier-objects
        pass

    def get_object_legal_hold(self) -> TYPE_RESPONSE:
        pass

    def get_object_tagging(self) -> TYPE_RESPONSE:
        pass

    def list_parts(self) -> TYPE_RESPONSE:
        pass

    def _get_key(self, validate_storage_class: bool = True) -> tuple[FakeKey, bool]:
        key_name = self.parse_key_name()
        version_id = self.querystring.get("versionId", [None])[0]
        if_modified_since = self.headers.get("If-Modified-Since")
        if_match = self.headers.get("If-Match")
        if_none_match = self.headers.get("If-None-Match")
        if_unmodified_since = self.headers.get("If-Unmodified-Since")

        key = self.backend.get_object(self.bucket_name, key_name, version_id=version_id)
        if key is None and version_id is None:
            raise MissingKey(key=key_name)
        elif key is None:
            raise MissingVersion()
        if validate_storage_class and key.storage_class in ARCHIVE_STORAGE_CLASSES:
            if 'ongoing-request="false"' not in key.response_dict.get(
                "x-amz-restore", ""
            ):
                raise InvalidObjectState(storage_class=key.storage_class)
        if if_unmodified_since:
            if_unmodified_since = str_to_rfc_1123_datetime(if_unmodified_since)
            if key.last_modified.replace(microsecond=0) > if_unmodified_since:
                raise PreconditionFailed("If-Unmodified-Since")
        if if_match and key.etag not in [if_match, f'"{if_match}"']:
            raise PreconditionFailed("If-Match")
        not_modified = False
        if if_modified_since:
            if_modified_since = str_to_rfc_1123_datetime(if_modified_since)
            if key.last_modified.replace(microsecond=0) <= if_modified_since:
                not_modified = True
        if if_none_match and key.etag in [if_none_match, f'"{if_none_match}"']:
            not_modified = True
        return key, not_modified

    def _key_response_put(self, query: dict[str, Any], key_name: str) -> TYPE_RESPONSE:
        pass

    def put_object(self) -> TYPE_RESPONSE:
        key_name = self.parse_key_name()
        response_headers = self._get_cors_headers_other()

        storage_class = self.headers.get("x-amz-storage-class", "STANDARD")
        encryption = self.headers.get("x-amz-server-side-encryption")
        kms_key_id = self.headers.get("x-amz-server-side-encryption-aws-kms-key-id")
        if_match = self.headers.get("If-Match")
        if_none_match = self.headers.get("If-None-Match")
        bucket_key_enabled = self.headers.get(
            "x-amz-server-side-encryption-bucket-key-enabled"
        )
        if bucket_key_enabled is not None:
            bucket_key_enabled = str(bucket_key_enabled).lower()

        if if_match:
            if not (obj := self.backend.get_object(self.bucket_name, key_name)):
                raise MissingKey
            # Check if the ETags are the same. S3 doesn't seem to care about quotes, so we shouldn't either
            elif if_match.replace('"', "") != obj.etag.replace('"', ""):
                raise PreconditionFailed("If-Match")
        if (
            if_none_match == "*"
            and self.backend.get_object(self.bucket_name, key_name) is not None
        ):
            raise PreconditionFailed("If-None-Match")

        checksum_algorithm, checksum_value = self._get_checksum(response_headers)

        bucket = self.backend.get_bucket(self.bucket_name)
        lock_enabled = bucket.object_lock_enabled

        legal_hold, lock_mode, lock_until = self._get_lock_details(bucket, lock_enabled)

        acl = self._acl_from_headers(self.headers)
        if acl is None:
            acl = bucket.acl
        tagging = self._tagging_from_headers(self.headers)

        new_key = self.backend.put_object(
            self.bucket_name,
            key_name,
            self.body or b"",
            storage=storage_class,
            encryption=encryption,
            kms_key_id=kms_key_id,
            bucket_key_enabled=bucket_key_enabled,
            lock_mode=lock_mode,
            lock_legal_status=legal_hold,
            lock_until=lock_until,
            checksum_value=checksum_value,
        )
        metadata = metadata_from_headers(self.headers)
        metadata.update(metadata_from_headers(self.querystring))
        new_key.set_metadata(metadata)
        new_key.set_acl(acl)
        new_key.website_redirect_location = self.headers.get(
            "x-amz-website-redirect-location"
        )
        if checksum_algorithm:
            new_key.checksum_algorithm = checksum_algorithm
        self.backend.put_object_tagging(new_key, tagging)
        response_headers.update(new_key.response_dict)
        # Remove content-length - the response body is empty for this request
        response_headers.pop("content-length", None)
        return 200, response_headers, ""

    def _get_checksum(
        self, response_headers: dict[str, Any]
    ) -> tuple[str, Optional[str]]:
        checksum_algorithm = self.headers.get("x-amz-sdk-checksum-algorithm", "")
        checksum_header = f"x-amz-checksum-{checksum_algorithm.lower()}"
        checksum_value = self.headers.get(checksum_header)
        if not checksum_value and checksum_algorithm:
            # Extract the checksum-value from the body first
            search = re.search(rb"x-amz-checksum-\w+:(.+={1,2})", self.raw_body)
            checksum_value = search.group(1) if search else None
        if checksum_value:
            # TODO: AWS computes the provided value and verifies it's the same
            # Afterwards, it should be returned in every subsequent call
            if isinstance(checksum_value, bytes):
                checksum_value = checksum_value.decode("utf-8")
            response_headers.update({checksum_header: checksum_value})
        elif checksum_algorithm:
            # If the value is not provided, we compute it and only return it as part of this request
            checksum_value = compute_checksum(
                self.raw_body, algorithm=checksum_algorithm
            )
            if isinstance(checksum_value, bytes):
                checksum_value = checksum_value.decode("utf-8")
            response_headers.update({checksum_header: checksum_value})
        return checksum_algorithm, checksum_value

    def copy_object(self) -> TYPE_RESPONSE:
        # you can have a quoted ?version=abc with a version Id, so work on
        # we need to parse the unquoted string first
        pass

    def _get_lock_details(
        self, bucket: "FakeBucket", lock_enabled: bool
    ) -> tuple[Optional[str], Optional[str], Optional[str]]:
        lock_mode = self.headers.get("x-amz-object-lock-mode")
        lock_until = self.headers.get("x-amz-object-lock-retain-until-date")
        legal_hold = self.headers.get("x-amz-object-lock-legal-hold")
        if lock_mode or lock_until or legal_hold == "ON":
            pass
        elif lock_enabled and bucket.has_default_lock:
            lock_until = bucket.default_retention()
            lock_mode = bucket.default_lock_mode
        return legal_hold, lock_mode, lock_until

    def put_object_tagging(self) -> TYPE_RESPONSE:
        key_name = self.parse_key_name()
        version_id = self._get_param("versionId")
        key_to_tag = self.backend.get_object(
            self.bucket_name, key_name, version_id=version_id, return_delete_marker=True
        )

        if isinstance(key_to_tag, FakeDeleteMarker):
            raise MethodNotAllowed(method="PUT", resource_type="DeleteMarker")
        elif key_to_tag is None and version_id is None:
            raise MissingKey(key=key_name)
        elif key_to_tag is None:
            raise MissingVersion(key=key_name, version_id=version_id)

        tagging = self._tagging_from_xml()
        self.backend.put_object_tagging(key=key_to_tag, tags=tagging)

        response_headers = self._get_cors_headers_other()
        self._get_checksum(response_headers)
        return 200, response_headers, ""

    def put_object_acl(self) -> TYPE_RESPONSE:
        pass

    def put_object_legal_hold(self) -> TYPE_RESPONSE:
        pass

    def put_object_retention(self) -> TYPE_RESPONSE:
        pass

    def upload_part(self) -> TYPE_RESPONSE:
        pass

    def upload_part_copy(self) -> TYPE_RESPONSE:
        pass

    def head_object(
        self,
        bucket_name: str,
        query: dict[str, Any],
        key_name: str,
        headers: dict[str, Any],
    ) -> TYPE_RESPONSE:
        pass

    def _process_lock_config_from_body(self) -> dict[str, Any]:
        pass

    def _lock_config_from_body(self) -> dict[str, Any]:
        pass

    def _acl_from_body(self) -> Optional[FakeAcl]:
        pass

    def _get_grants_from_xml(
        self,
        grant_list: list[dict[str, Any]],
        exception_type: type[S3ClientError],
        permissions: list[str],
    ) -> list[FakeGrant]:
        pass

    def _acl_from_headers(self, headers: dict[str, str]) -> Optional[FakeAcl]:
        canned_acl = headers.get("x-amz-acl", "")

        grants = []
        for header, value in headers.items():
            header = header.lower()
            if not header.startswith("x-amz-grant-"):
                continue

            permission = {
                "read": "READ",
                "write": "WRITE",
                "read-acp": "READ_ACP",
                "write-acp": "WRITE_ACP",
                "full-control": "FULL_CONTROL",
            }[header[len("x-amz-grant-") :]]

            grantees = []
            for key_and_value in value.split(","):
                key, value = re.match(  # type: ignore
                    '([^=]+)="?([^"]+)"?', key_and_value.strip()
                ).groups()
                if key.lower() == "id":
                    grantees.append(FakeGrantee(grantee_id=value))
                else:
                    grantees.append(FakeGrantee(uri=value))
            grants.append(FakeGrant(grantees, [permission]))

        if canned_acl and grants:
            raise S3AclAndGrantError()
        if canned_acl:
            return get_canned_acl(canned_acl)
        if grants:
            return FakeAcl(grants)
        else:
            return None

    def _tagging_from_headers(self, headers: dict[str, Any]) -> dict[str, str]:
        tags = {}
        if headers.get("x-amz-tagging"):
            parsed_header = parse_qs(headers["x-amz-tagging"], keep_blank_values=True)
            for tag in parsed_header.items():
                tags[tag[0]] = tag[1][0]
        return tags

    def _tagging_from_xml(self) -> dict[str, str]:
        parsed_xml = xmltodict.parse(self.body, force_list={"Tag": True})

        tags = {}
        for tag in parsed_xml["Tagging"]["TagSet"]["Tag"]:
            tags[tag["Key"]] = tag["Value"] or ""

        return tags

    def _bucket_tagging_from_body(self) -> dict[str, str]:
        pass

    def _cors_from_body(self) -> list[dict[str, Any]]:
        pass

    def _mode_until_from_body(self) -> tuple[Optional[str], Optional[str]]:
        pass

    def _legal_hold_status_from_xml(self, xml: bytes) -> dict[str, Any]:
        pass

    def _encryption_config_from_body(self) -> dict[str, Any]:
        pass

    def _ownership_rule_from_body(self) -> dict[str, Any]:
        pass

    def _logging_from_body(self) -> dict[str, Any]:
        pass

    def _notification_config_from_body(self) -> dict[str, Any]:
        pass

    def _accelerate_config_from_body(self) -> str:
        pass

    def _replication_config_from_xml(self, xml: str) -> dict[str, Any]:
        pass

    def _inventory_config_from_body(self) -> dict[str, Any]:
        pass

    def _key_response_delete(
        self, bucket_name: str, query: dict[str, Any], key_name: str
    ) -> TYPE_RESPONSE:
        pass

    def delete_object(self) -> TYPE_RESPONSE:
        bypass = self.headers.get("X-Amz-Bypass-Governance-Retention")
        key_name = self.parse_key_name()
        version_id = self._get_param("versionId")
        if_match = self.headers.get("If-Match")

        if if_match:
            if not (obj := self.backend.get_object(self.bucket_name, key_name)):
                raise MissingKey
            # Check if the ETags are the same. S3 doesn't seem to care about quotes, so we shouldn't either
            elif if_match.replace('"', "") != obj.etag.replace('"', ""):
                raise PreconditionFailed("If-Match")

        _, response_meta = self.backend.delete_object(
            self.bucket_name, key_name, version_id=version_id, bypass=bypass
        )
        response_headers = {}
        for k in response_meta:
            response_headers[f"x-amz-{k}"] = response_meta[k]
        return 204, response_headers, ""

    def delete_object_tagging(self) -> TYPE_RESPONSE:
        pass

    def _complete_multipart_body(self, body: bytes) -> Iterator[tuple[int, str]]:
        pass

    def _key_response_post(
        self,
        request: Any,
        body: bytes,
        bucket_name: str,
        query: dict[str, Any],
        key_name: str,
    ) -> TYPE_RESPONSE:
        pass

    def _invalid_headers(self, url: str, headers: dict[str, str]) -> bool:
        """
        Verify whether the provided metadata in the URL is also present in the headers
        :param url: .../file.txt&content-type=app%2Fjson&Signature=..
        :param headers: Content-Type=app/json
        :return: True or False
        """
        pass


S3ResponseInstance = S3Response()
