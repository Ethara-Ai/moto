"""Handles incoming emrserverless requests, invokes methods, returns responses."""

from moto.core.responses import ActionResult, BaseResponse, EmptyResult, PaginatedResult

from .models import EMRServerlessBackend, emrserverless_backends


class EMRServerlessResponse(BaseResponse):
    """Handler for EMRServerless requests and responses."""

    def __init__(self) -> None:
        super().__init__("emr-serverless")
        self.automated_parameter_parsing = True

    @property
    def emrserverless_backend(self) -> EMRServerlessBackend:
        """Return backend instance specific for this region."""
        pass

    def create_application(self) -> ActionResult:
        pass

    def delete_application(self) -> ActionResult:
        pass

    def get_application(self) -> ActionResult:
        application_id = self._get_param("applicationId")
        application = self.emrserverless_backend.get_application(
            application_id=application_id
        )
        response = {"application": application}
        return ActionResult(response)

    def list_applications(self) -> ActionResult:
        pass

    def start_application(self) -> ActionResult:
        pass

    def stop_application(self) -> ActionResult:
        pass

    def update_application(self) -> ActionResult:
        pass

    def start_job_run(self) -> ActionResult:
        pass

    def get_job_run(self) -> ActionResult:
        pass

    def cancel_job_run(self) -> ActionResult:
        pass

    def list_job_runs(self) -> ActionResult:
        pass
