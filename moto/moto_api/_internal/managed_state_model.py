from datetime import datetime, timedelta
from typing import Optional

from moto.moto_api import state_manager


class ManagedState:
    """
    Subclass this class to configure state-transitions
    """

    def __init__(self, model_name: str, transitions: list[tuple[Optional[str], str]]):
        # Indicate the possible transitions for this model
        # Example: [(initializing,queued), (queued, starting), (starting, ready)]
        self._transitions = transitions
        # Current status of this model. Implementations should call `status`
        # The initial status is assumed to be the first transition
        self._status, _ = transitions[0]
        # Internal counter that keeps track of how often this model has been described
        # Used for transition-type=manual
        self._tick = 0
        # Time when the status was last progressed to this model
        # Used for transition-type=time
        self._time_progressed = datetime.now()
        # Name of this model. This will be used in the API
        self.model_name = model_name

    def advance(self) -> None:
        self._tick += 1

    @property
    def status(self) -> Optional[str]:
        """
        Transitions the status as appropriate before returning
        """
        pass

    @status.setter
    def status(self, value: str) -> None:
        pass

    def _get_next_status(self, previous: Optional[str]) -> Optional[str]:
        pass

    def _get_last_status(self, previous: Optional[str]) -> Optional[str]:
        pass
