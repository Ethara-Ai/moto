import json
import re
from typing import Any, Union
from urllib.parse import urlsplit

from moto.core.responses import BaseResponse

from .models import PollyBackend, polly_backends
from .resources import LANGUAGE_CODES, VOICE_IDS

LEXICON_NAME_REGEX = re.compile(r"^[0-9A-Za-z]{1,20}$")


class PollyResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="polly")

    @property
    def polly_backend(self) -> PollyBackend:
        pass

    @property
    def json(self) -> dict[str, Any]:  # type: ignore[misc]
        if not hasattr(self, "_json"):
            self._json = json.loads(self.body)
        return self._json

    def _error(self, code: str, message: str) -> tuple[str, dict[str, int]]:
        pass

    def _get_action(self) -> str:
        # Amazon is now naming things /v1/api_name
        url_parts = urlsplit(self.uri).path.lstrip("/").split("/")
        # [0] = 'v1'

        return url_parts[1]

    # DescribeVoices
    def voices(self) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    def lexicons(self) -> Union[str, tuple[str, dict[str, int]]]:
        # Dish out requests based on methods

        # anything after the /v1/lexicons/
        pass

    # PutLexicon
    def _put_lexicons(
        self, lexicon_name: str
    ) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # ListLexicons
    def _get_lexicons_list(self) -> str:
        pass

    # GetLexicon
    def _get_lexicon(self, lexicon_name: str) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # DeleteLexicon
    def _delete_lexicon(
        self, lexicon_name: str
    ) -> Union[str, tuple[str, dict[str, int]]]:
        pass

    # SynthesizeSpeech
    def speech(self) -> tuple[str, dict[str, Any]]:
        # Sanity check params
        pass
