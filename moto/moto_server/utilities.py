import gzip
import json
from typing import Any
from urllib.parse import urlencode

from flask import current_app, request
from flask.testing import FlaskClient
from werkzeug.routing import BaseConverter


class RegexConverter(BaseConverter):
    # http://werkzeug.pocoo.org/docs/routing/#custom-converters

    part_isolating = False

    def __init__(self, url_map: Any, *items: Any):
        super().__init__(url_map)
        self.regex = items[0]


class AWSTestHelper(FlaskClient):
    def action_data(self, action_name: str, **kwargs: Any) -> str:
        """
        Method calls resource with action_name and returns data of response.
        """
        pass

    def action_json(self, action_name: str, **kwargs: Any) -> dict[str, Any]:
        """
        Method calls resource with action_name and returns object obtained via
        deserialization of output.
        """
        pass


def decompress_request_body() -> None:
    """Intended to be used as a `before_request` handler in the Moto Server Flask app."""
    pass
