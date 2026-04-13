from ..batch.responses import BatchResponse
from .models import BatchBackend, batch_simple_backends


class BatchSimpleResponse(BatchResponse):
    @property
    def batch_backend(self) -> BatchBackend:
        """
        :return: Batch Backend
        :rtype: moto.batch.models.BatchBackend
        """
        pass
