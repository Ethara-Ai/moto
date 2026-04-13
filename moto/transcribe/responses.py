from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import TranscribeBackend, transcribe_backends


class TranscribeResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="transcribe")

    @property
    def transcribe_backend(self) -> TranscribeBackend:
        pass

    def start_transcription_job(self) -> ActionResult:
        pass

    def start_medical_transcription_job(self) -> ActionResult:
        pass

    def list_transcription_jobs(self) -> ActionResult:
        pass

    def list_medical_transcription_jobs(self) -> ActionResult:
        pass

    def get_transcription_job(self) -> ActionResult:
        pass

    def get_medical_transcription_job(self) -> ActionResult:
        pass

    def delete_transcription_job(self) -> ActionResult:
        pass

    def delete_medical_transcription_job(self) -> ActionResult:
        pass

    def create_vocabulary(self) -> ActionResult:
        pass

    def create_medical_vocabulary(self) -> ActionResult:
        pass

    def get_vocabulary(self) -> ActionResult:
        pass

    def get_medical_vocabulary(self) -> ActionResult:
        pass

    def list_vocabularies(self) -> ActionResult:
        pass

    def list_medical_vocabularies(self) -> ActionResult:
        pass

    def delete_vocabulary(self) -> ActionResult:
        pass

    def delete_medical_vocabulary(self) -> ActionResult:
        pass
