from .generic_type import GenericType


class WorkflowType(GenericType):
    @property
    def _configuration_keys(self) -> list[str]:
        pass

    @property
    def kind(self) -> str:
        pass
