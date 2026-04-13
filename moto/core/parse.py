# mypy: ignore-errors
"""Request parsers for the various AWS protocol specifications."""

from __future__ import annotations

import base64
import json
import re
from collections import OrderedDict
from collections.abc import MutableMapping
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any, Optional, TypedDict
from urllib.parse import unquote
from xml.etree import ElementTree as ETree
from xml.etree.ElementTree import ParseError as XMLParseError

from botocore import xform_name
from botocore.utils import is_json_value_header
from botocore.utils import parse_timestamp as botocore_parse_timestamp

if TYPE_CHECKING:
    from werkzeug.datastructures import Headers, MultiDict

    from moto.core.model import OperationModel


class RequestParserError(Exception):
    pass


def default_timestamp_parser(value: str) -> datetime:
    """Parse a timestamp and return a naive datetime object in UTC.
    This matches Moto's internal representation of timestamps, based
    on moto.core.utils.utcnow().
    """
    pass


def default_blob_parser(value):
    # We don't decode this to a str because it's possible that
    # the blob contains binary data that can't be decoded.
    pass


def _text_content(func):
    # This decorator hides the difference between
    # an XML node with text or a plain string.  It's used
    # to ensure that scalar processing operates only on text
    # strings, which allows the same scalar handlers to be used
    # for XML nodes from the body and HTTP headers.
    pass


# Sentinel to signal the absence of a field in the input

UNDEFINED = object()


class RequestDict(TypedDict):
    body: str | bytes
    headers: Headers
    method: str
    url_params: dict[str, Any]
    url_path: str
    values: MultiDict


class RequestParser:
    DEFAULT_ENCODING = "utf-8"
    MAP_TYPE = dict

    def __init__(
        self,
        operation_model: OperationModel,
        timestamp_parser=None,
        blob_parser=None,
        map_type=None,
    ):
        self.operation_model = operation_model
        if timestamp_parser is None:
            timestamp_parser = default_timestamp_parser
        self._timestamp_parser = timestamp_parser
        if blob_parser is None:
            blob_parser = default_blob_parser
        self._blob_parser = blob_parser
        if map_type is not None:
            self.MAP_TYPE = map_type

    def parse(self, request_dict: RequestDict) -> dict[str, Any]:
        input_shape = self.operation_model.input_shape
        if input_shape is None:
            return {}
        parsed = self._do_parse(request_dict, input_shape)
        return parsed

    def _do_parse(self, request_dict, shape):
        raise NotImplementedError(f"{self.__class__.__name__}._do_parse")

    def _parse_shape(self, shape, node):
        handler = getattr(self, f"_parse_{shape.type_name}", self._default_handle)
        return handler(shape, node)

    def _parse_list(self, shape, node):
        # Enough implementations share list parsing that it's move up here to the base class.
        pass

    def _parse_map(self, shape, value):
        pass

    def _default_handle(self, shape, value):
        pass


class QueryParser(RequestParser):
    def _do_parse(self, request_dict, shape):
        parsed = self._parse_shape(shape, request_dict["values"])
        return parsed if parsed is not UNDEFINED else {}

    def _parse_shape(self, shape, node, prefix=""):
        handler = getattr(self, f"_parse_{shape.type_name}", self._default_handle)
        return handler(shape, node, prefix)

    def _gonna_recurse(self, query_params, prefix):
        pass

    def _parse_structure(self, shape, query_params, prefix=""):
        pass

    def _parse_list(self, shape, node, prefix=""):
        # The query protocol serializes empty lists as an empty string.
        pass

    def _parse_map(self, shape, query_params, prefix=""):
        pass

    def _parse_blob(self, shape, query_params, prefix=""):
        # Blob args must be base64 encoded.
        pass

    def _parse_timestamp(self, shape, query_params, prefix=""):
        pass

    def _parse_boolean(self, shape, query_params, prefix=""):
        pass

    def _parse_integer(self, shape, query_params, prefix=""):
        pass

    def _parse_float(self, shape, query_params, prefix=""):
        pass

    _parse_double = _parse_float
    _parse_long = _parse_integer

    def _default_handle(self, shape, value, prefix=""):
        pass

    def _get_serialized_name(self, shape, default_name):
        pass

    def _parsed_key_name(self, member_name):
        pass

    def _is_shape_flattened(self, shape):
        pass


class EC2QueryParser(QueryParser):
    def _get_serialized_name(self, shape, default_name):
        pass

    def _parse_list(self, shape, node, prefix=""):
        pass


class BaseJSONParser(RequestParser):
    def _parse_structure(self, shape, value):
        pass

    def _parse_blob(self, shape, value):
        pass

    def _parse_timestamp(self, shape, value):
        pass

    def _parse_float(self, shape, value):
        pass

    _parse_double = _parse_float

    def _parse_integer(self, _, value):
        pass

    _parse_byte = _parse_integer
    _parse_short = _parse_integer
    _parse_long = _parse_integer

    def _parse_body_as_json(self, body_contents):
        if not body_contents:
            return {}
        try:
            body = body_contents.decode(self.DEFAULT_ENCODING)
        except (UnicodeDecodeError, AttributeError):
            body = body_contents
        try:
            original_parsed = json.loads(body)
            return original_parsed
        except ValueError:
            # if the body cannot be parsed, include
            # the literal string as the message
            return {"message": body}


class JSONParser(BaseJSONParser):
    def _do_parse(self, request_dict, shape):
        parsed = self.MAP_TYPE()
        if shape is not None:
            parsed = self._parse_json_body(request_dict["body"], shape)
        return parsed

    def _parse_json_body(self, raw_body, shape):
        # The json.loads() gives us the primitive JSON types,
        # but we need to traverse the parsed JSON data to convert
        # to richer types (blobs, timestamps, etc.
        parsed_json = self._parse_body_as_json(raw_body)
        return self._parse_shape(shape, parsed_json)


class BaseRestParser(RequestParser):
    def _do_parse(self, request_dict, shape):
        final_parsed = {}
        self._add_modeled_parse(request_dict, shape, final_parsed)
        return final_parsed

    def _add_modeled_parse(self, request_dict, shape, final_parsed):
        if shape is None:
            return final_parsed
        member_shapes = shape.members
        self._parse_non_payload_attrs(request_dict, shape, member_shapes, final_parsed)
        self._parse_payload(request_dict, shape, member_shapes, final_parsed)

    def _parse_payload(self, response, shape, member_shapes, final_parsed):
        if "payload" in shape.serialization:
            # If a payload is specified in the output shape, then only that
            # shape is used for the body payload.
            payload_member_name = shape.serialization["payload"]
            body_shape = member_shapes[payload_member_name]
            if body_shape.type_name in ["string", "blob"]:
                # This is a stream
                body = response["body"]
                if isinstance(body, bytes):
                    body = body.decode(self.DEFAULT_ENCODING)
                if body != "":
                    final_parsed[payload_member_name] = body
            else:
                original_parsed = self._initial_body_parse(response["body"])
                value = self._parse_shape(body_shape, original_parsed)
                # Payload for empty dict is <foo /> for XML but not for JSON...
                # Need to utilize subclasses here...
                # may have to clean this up with UNDEFINED vs if value...
                # For now do this isinstance hack that only returns {} if body not empty!
                if value or (
                    response["body"] and value == {} and isinstance(self, RestXMLParser)
                ):
                    final_parsed[payload_member_name] = value
        else:
            original_parsed = self._initial_body_parse(response["body"])
            body_parsed = self._parse_shape(shape, original_parsed)
            final_parsed.update(body_parsed)

    def _parse_non_payload_attrs(self, response, shape, member_shapes, final_parsed):
        headers = response["headers"]
        for name in member_shapes:
            member_shape = member_shapes[name]
            location = member_shape.serialization.get("location")
            if location is None:
                continue
            elif location == "headers":
                final_parsed[name] = self._parse_header_map(member_shape, headers)
            elif location == "header":
                header_name = member_shape.serialization.get("name", name)
                if header_name in headers:
                    final_parsed[name] = self._parse_shape(
                        member_shape, headers[header_name]
                    )
            elif location == "uri":
                member_name = member_shape.serialization.get("name", name)
                uri_params = response["url_params"]
                value = uri_params.get(member_name)
                value = unquote(value)
                final_parsed[name] = self._parse_shape(member_shape, value)
            elif location == "querystring":
                qs = response["values"]
                member_name = member_shape.serialization.get("name", name)
                if member_shape.type_name == "list":
                    value = qs.getlist(member_name)
                elif member_shape.type_name == "map":
                    # Maintain querystring keys with multiple values as lists.
                    value = qs.to_dict(flat=False)
                    value = {k: v if len(v) > 1 else v[0] for k, v in value.items()}
                else:
                    value = qs.get(member_name, None)
                if value is None:
                    continue
                final_parsed[name] = self._parse_shape(member_shape, value)

    def _parse_header_map(self, shape, headers):
        # Note that headers are case-insensitive, so we .lower()
        # all header names and header prefixes.
        parsed = self.MAP_TYPE()
        prefix = shape.serialization.get("name", "").lower()
        for header_name in headers.keys():
            if header_name.lower().startswith(prefix):
                # The key name inserted into the parsed hash
                # strips off the prefix.
                name = header_name[len(prefix) :]
                parsed[name] = headers[header_name]
        return parsed

    def _initial_body_parse(self, body_contents):
        # This method should do the initial xml/json parsing of the
        # body.  We still need to walk the parsed body in order
        # to convert types, but this method will do the first round
        # of parsing.
        raise NotImplementedError("_initial_body_parse")

    def _parse_list(self, shape, node):
        pass


class RestJSONParser(BaseRestParser, BaseJSONParser):
    def _initial_body_parse(self, body_contents):
        return self._parse_body_as_json(body_contents)

    def _parse_string(self, shape, value):
        pass

    # Has to handle text from query string or JSON value
    def _parse_boolean(self, shape, value):
        pass


class BaseXMLParser(RequestParser):
    _namespace_re = re.compile("{.*}")

    def _parse_map(self, shape, node):
        pass

    def _node_tag(self, node):
        pass

    def _parse_list(self, shape, node):
        # When we use _build_name_to_xml_node, repeated elements are aggregated
        # into a list.  However, we can't tell the difference between a scalar
        # value and a single element flattened list.  So before calling the
        # real _parse_list, we know that "node" should actually be a list if
        # it's flattened, and if it's not, then we make it a one element list.
        pass

    def _parse_structure(self, shape, node):
        pass

    def _member_key_name(self, shape, member_name):
        # This method is needed because we have to special case flattened list
        # with a serialization name.  If this is the case we use the
        # locationName from the list's member shape as the key name for the
        # surrounding structure.
        pass

    def _build_name_to_xml_node(self, parent_node):
        # If the parent node is actually a list. We should not be trying
        # to serialize it to a dictionary. Instead, return the first element
        # in the list.
        pass

    def _parse_xml_string_to_dom(self, xml_string):
        try:
            parser = ETree.XMLParser(
                target=ETree.TreeBuilder(), encoding=self.DEFAULT_ENCODING
            )
            parser.feed(xml_string)
            root = parser.close()
        except XMLParseError as e:
            raise RequestParserError(
                f"Unable to parse response ({e}), "
                f"invalid XML received. Further retries may succeed:\n{xml_string}"
            )
        return root

    @_text_content
    def _parse_boolean(self, shape, value):
        pass

    @_text_content
    def _parse_float(self, shape, text):
        pass

    @_text_content
    def _parse_timestamp(self, shape, text):
        pass

    @_text_content
    def _parse_integer(self, shape, text):
        pass

    @_text_content
    def _parse_string(self, shape, text):
        pass

    @_text_content
    def _parse_blob(self, shape, text):
        pass

    _parse_character = _parse_string
    _parse_double = _parse_float
    _parse_long = _parse_integer


class RestXMLParser(BaseRestParser, BaseXMLParser):
    def _initial_body_parse(self, body_contents):
        if not body_contents:
            return ETree.Element("")
        return self._parse_xml_string_to_dom(body_contents)

    def _parse_map(self, shape, node):
        pass

    @_text_content
    def _parse_string(self, shape, text):
        pass


PROTOCOL_PARSERS = {
    "ec2": EC2QueryParser,
    "json": JSONParser,
    "query": QueryParser,
    "rest-json": RestJSONParser,
    "rest-xml": RestXMLParser,
}


class XFormedDict(MutableMapping[str, Any]):
    """
    A Pascal/Snake case-insensitive  ``dict``-like object.

        xfd = XFormedDict()
        xfd['DBInstanceIdentifier'] = 'identifier'
        xfd['DBInstanceIdentifier'] == 'identifier'  # True
        xfd['db_instance_identifier'] == 'identifier'  # True
        list(xfd) == ['db_instance_identifier']  # True

    ***Do Not Import*** This class is deprecated and will be removed in a future release.
    """

    def __init__(
        self, data: Optional[dict[str, Any]] = None, **kwargs: dict[str, Any]
    ) -> None:
        self._xform_cache: dict[str, Any] = {}
        self._store: MutableMapping[str, Any] = OrderedDict()
        if data is None:
            data = {}
        self.update(data, **kwargs)

    def _xformed(self, key: str) -> str:
        return xform_name(key, _xform_cache=self._xform_cache)

    def __setitem__(self, key: str, value: Any) -> None:
        # Use the xformed key for lookups, but store the actual key alongside the value.
        self._store[self._xformed(key)] = (key, value)

    def __getitem__(self, key: str) -> Any:
        return self._store[self._xformed(key)][1]

    def __delitem__(self, key: str) -> None:
        del self._store[self._xformed(key)]

    def __iter__(self) -> Any:
        return (key for key in self._store.keys())

    def __len__(self) -> int:
        return len(self._store)

    def original_dict(self) -> dict[str, Any]:
        original_dict = {}
        for _, keyval in self._store.items():
            key = keyval[0]
            value = keyval[1]
            if isinstance(value, XFormedDict):
                value = value.original_dict()
            if isinstance(value, list):
                value = [
                    v.original_dict() if isinstance(v, XFormedDict) else v
                    for v in value
                ]
            original_dict[key] = value
        return original_dict

    def __eq__(self, other: object) -> bool:
        if isinstance(other, dict):
            other = XFormedDict(other)
        else:
            return NotImplemented
        return dict(self.items()) == dict(other.items())
