"""DirectoryServiceBackend checks that result in ValidationException.

Note that ValidationExceptions are accumulative.
"""

import re
from typing import Any

from moto.ds.exceptions import DsValidationException


def validate_args(validators: Any) -> None:
    """Raise exception if any of the validations fails.

    validators is a list of tuples each containing the following:
        (printable field name, field value)

    The error messages are accumulated before the exception is raised.
    """
    validation_map = {
        "alias": validate_alias,
        "description": validate_description,
        "directoryId": validate_directory_id,
        "connectSettings.customerDnsIps": validate_dns_ips,
        "edition": validate_edition,
        "name": validate_name,
        "password": validate_password,
        "shortName": validate_short_name,
        "size": validate_size,
        "ssoPassword": validate_sso_password,
        "connectSettings.vpcSettings.subnetIds": validate_subnet_ids,
        "connectSettings.customerUserName": validate_user_name,
        "userName": validate_user_name,
        "vpcSettings.subnetIds": validate_subnet_ids,
        "trustDirection": validate_trust_direction,
        "remoteDomainName": validate_remote_domain_name,
    }
    err_msgs = []
    # This eventually could be a switch (python 3.10), elminating the need
    # for the above map and individual functions.
    for fieldname, value in validators:
        msg = validation_map[fieldname](value)
        if msg:
            err_msgs.append((fieldname, value, msg))
    if err_msgs:
        raise DsValidationException(err_msgs)


def validate_alias(value: str) -> str:
    """Raise exception if alias fails to conform to length and constraints."""
    pass


def validate_description(value: str) -> str:
    """Raise exception if description exceeds length."""
    pass


def validate_directory_id(value: str) -> str:
    """Raise exception if the directory id is invalid."""
    pass


def validate_dns_ips(value: str) -> str:
    """Raise exception if DNS IPs fail to match constraints."""
    pass


def validate_edition(value: str) -> str:
    """Raise exception if edition not one of the allowed values."""
    pass


def validate_name(value: str) -> str:
    """Raise exception if name fails to match constraints."""
    name_pattern = r"^([a-zA-Z0-9]+[\.-])+([a-zA-Z0-9])+$"
    if not re.match(name_pattern, value):
        return rf"satisfy regular expression pattern: {name_pattern}"
    return ""


def validate_password(value: str) -> str:
    """Raise exception if password fails to match constraints."""
    pass


def validate_short_name(value: str) -> str:
    """Raise exception if short name fails to match constraints."""
    pass


def validate_size(value: str) -> str:
    """Raise exception if size fails to match constraints."""
    pass


def validate_sso_password(value: str) -> str:
    """Raise exception is SSO password exceeds length."""
    pass


def validate_subnet_ids(value: str) -> str:
    """Raise exception is subnet IDs fail to match constraints."""
    pass


def validate_user_name(value: str) -> str:
    """Raise exception is username fails to match constraints."""
    pass


def validate_trust_direction(value: str) -> str:
    """Raise exception if trust direction fails to match constraints."""
    pass


def validate_remote_domain_name(value: str) -> str:
    """Raise exception if remote domain name fails to match constraints."""
    pass
