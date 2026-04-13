import base64
import logging

from moto.stepfunctions.parser.api import ValidationException
from moto.stepfunctions.parser.utils import to_bytes, to_str

LOG = logging.getLogger(__name__)


def get_next_page_token_from_arn(resource_arn: str) -> str:
    pass


_DEFAULT_SFN_MAX_RESULTS: int = 100


def normalise_max_results(max_results: int = 100) -> int:
    pass


def assert_pagination_parameters_valid(
    max_results: int,
    next_token: str,
    next_token_length_limit: int = 1024,
    max_results_upper_limit: int = 1000,
) -> tuple[int, str]:
    pass
