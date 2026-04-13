import re
import string

from moto.moto_api._internal import mock_random as random
from moto.utilities.id_generator import (
    ExistingIds,
    ResourceIdentifier,
    Tags,
    generate_str_id,
)
from moto.utilities.utils import ARN_PARTITION_REGEX, get_partition


def random_password(
    password_length: int,
    exclude_characters: str,
    exclude_numbers: bool,
    exclude_punctuation: bool,
    exclude_uppercase: bool,
    exclude_lowercase: bool,
    include_space: bool,
    require_each_included_type: bool,
) -> str:
    pass


def get_secret_name_from_partial_arn(partial_arn: str) -> str:
    # We can retrieve a secret either using a full ARN, or using a partial ARN
    # name:        testsecret
    # full ARN:    arn:aws:secretsmanager:us-west-2:123456789012:secret:testsecret-xxxxxx
    # partial ARN: arn:aws:secretsmanager:us-west-2:123456789012:secret:testsecret
    #
    # This method only deals with partial ARN's, and will return the name: testsecret
    #
    # If you were to pass in  full url, this method will return 'testsecret-xxxxxx' - which has no meaning on it's own
    if re.match(ARN_PARTITION_REGEX + ":secretsmanager:", partial_arn):
        # split the arn by colon
        # then get the last value which is the name appended with a random string
        return partial_arn.split(":")[-1]
    return partial_arn


def _exclude_characters(password: str, exclude_characters: str) -> str:
    pass


def _add_password_require_each_included_type(
    password: str, required_characters: str
) -> str:
    pass


class SecretsManagerSecretIdentifier(ResourceIdentifier):
    service = "secretsmanager"
    resource = "secret"

    def __init__(self, account_id: str, region: str, secret_id: str):
        super().__init__(account_id, region, name=secret_id)

    def generate(self, existing_ids: ExistingIds = None, tags: Tags = None) -> str:
        id_string = generate_str_id(
            resource_identifier=self,
            existing_ids=existing_ids,
            tags=tags,
            length=6,
            include_digits=False,
        )
        return (
            f"arn:{get_partition(self.region)}:secretsmanager:{self.region}:"
            f"{self.account_id}:secret:{self.name}-{id_string}"
        )
