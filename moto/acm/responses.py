import base64
import json
from typing import Union

from moto.core.responses import BaseResponse

from .exceptions import AWSValidationException
from .models import AWSCertificateManagerBackend, acm_backends

GENERIC_RESPONSE_TYPE = Union[str, tuple[str, dict[str, int]]]


class AWSCertificateManagerResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="acm")

    @property
    def acm_backend(self) -> AWSCertificateManagerBackend:
        pass

    def add_tags_to_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def delete_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def describe_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def get_certificate(self) -> GENERIC_RESPONSE_TYPE:
        arn = self._get_param("CertificateArn")

        if arn is None:
            msg = "A required parameter for the specified action is not supplied."
            return (
                json.dumps({"__type": "MissingParameter", "message": msg}),
                {"status": 400},
            )

        cert_bundle = self.acm_backend.get_certificate(arn)

        result = {
            "Certificate": cert_bundle.cert.decode(),
            "CertificateChain": cert_bundle.chain.decode(),
        }
        return json.dumps(result)

    def import_certificate(self) -> str:
        """
        Returns errors on:
        Certificate, PrivateKey or Chain not being properly formatted
        Arn not existing if its provided
        PrivateKey size > 2048
        Certificate expired or is not yet in effect

        Does not return errors on:
        Checking Certificate is legit, or a selfsigned chain is provided

        :return: str(JSON) for response
        """
        pass

    def list_certificates(self) -> str:
        pass

    def list_tags_for_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def remove_tags_from_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def request_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def resend_validation_email(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def export_certificate(self) -> GENERIC_RESPONSE_TYPE:
        pass

    def get_account_configuration(self) -> str:
        pass

    def put_account_configuration(self) -> str:
        pass
