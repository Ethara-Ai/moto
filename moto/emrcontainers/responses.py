"""Handles incoming emrcontainers requests, invokes methods, returns responses."""

from moto.core.responses import ActionResult, BaseResponse, PaginatedResult

from .models import EMRContainersBackend, emrcontainers_backends

DEFAULT_CONTAINER_PROVIDER_TYPE = "EKS"


class EMRContainersResponse(BaseResponse):
    """Handler for EMRContainers requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="emr-containers")
        self.automated_parameter_parsing = True

    @property
    def emrcontainers_backend(self) -> EMRContainersBackend:
        """Return backend instance specific for this region."""
        pass

    def create_virtual_cluster(self) -> ActionResult:
        pass

    def delete_virtual_cluster(self) -> ActionResult:
        pass

    def describe_virtual_cluster(self) -> ActionResult:
        pass

    def list_virtual_clusters(self) -> ActionResult:
        pass

    def start_job_run(self) -> ActionResult:
        pass

    def cancel_job_run(self) -> ActionResult:
        pass

    def list_job_runs(self) -> ActionResult:
        pass

    def describe_job_run(self) -> ActionResult:
        pass
