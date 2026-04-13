import json
from urllib.parse import unquote, urlsplit

from moto.core.models import default_user_config
from moto.core.responses import BaseResponse

from .models import BatchBackend, batch_backends


class BatchResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="batch")

    @property
    def batch_backend(self) -> BatchBackend:
        pass

    def _get_action(self) -> str:
        # Return element after the /v1/*
        return urlsplit(self.uri).path.lstrip("/").split("/")[1]

    def createcomputeenvironment(self) -> str:
        pass

    def describecomputeenvironments(self) -> str:
        pass

    def deletecomputeenvironment(self) -> str:
        pass

    def updatecomputeenvironment(self) -> str:
        pass

    def createjobqueue(self) -> str:
        pass

    def describejobqueues(self) -> str:
        pass

    def updatejobqueue(self) -> str:
        pass

    def deletejobqueue(self) -> str:
        pass

    def registerjobdefinition(self) -> str:
        pass

    def deregisterjobdefinition(self) -> str:
        pass

    def describejobdefinitions(self) -> str:
        pass

    def submitjob(self) -> str:
        pass

    def describejobs(self) -> str:
        pass

    def listjobs(self) -> str:
        pass

    def terminatejob(self) -> str:
        pass

    def canceljob(self) -> str:
        pass

    def tags(self) -> str:
        pass

    def createschedulingpolicy(self) -> str:
        pass

    def describeschedulingpolicies(self) -> str:
        pass

    def listschedulingpolicies(self) -> str:
        pass

    def deleteschedulingpolicy(self) -> str:
        pass

    def updateschedulingpolicy(self) -> str:
        pass
