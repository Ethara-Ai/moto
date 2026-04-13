import abc
from typing import Final, Optional

from moto.stepfunctions.parser.api import ExecutionFailedEventDetails, Timestamp


class ProgramState(abc.ABC): ...


class ProgramEnded(ProgramState):
    pass


class ProgramStopped(ProgramState):
    def __init__(
        self, stop_date: Timestamp, error: Optional[str], cause: Optional[str]
    ):
        super().__init__()
        self.stop_date: Timestamp = stop_date
        self.error: Optional[str] = error
        self.cause: Optional[str] = cause


class ProgramRunning(ProgramState):
    _next_state_name: Optional[str]
    _next_field_name: Optional[str]

    def __init__(self):
        super().__init__()
        self._next_state_name = None
        self._next_field_name = None

    @property
    def next_state_name(self) -> str:
        pass

    @next_state_name.setter
    def next_state_name(self, next_state_name) -> None:
        pass

    @property
    def next_field_name(self) -> str:
        pass

    @next_field_name.setter
    def next_field_name(self, next_field_name) -> None:
        pass


class ProgramError(ProgramState):
    error: Final[Optional[ExecutionFailedEventDetails]]

    def __init__(self, error: Optional[ExecutionFailedEventDetails]):
        super().__init__()
        self.error = error


class ProgramTimedOut(ProgramState):
    pass
