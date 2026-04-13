from typing import Any

from moto.core.common_types import TYPE_RESPONSE
from moto.core.responses import BaseResponse

from ... import recorder


class RecorderResponse(BaseResponse):
    def reset_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass

    def start_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass

    def stop_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass

    def upload_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass

    def download_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass

    # NOTE: Replaying assumes, for simplicity, that it is the only action
    # running against moto at the time. No recording happens while replaying.
    def replay_recording(
        self,
        req: Any,
        url: str,
        headers: Any,
    ) -> TYPE_RESPONSE:
        pass
