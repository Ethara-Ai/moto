from typing import Any, Optional

from moto.core.responses import ActionResult, BaseResponse, EmptyResult, PaginatedResult
from moto.core.utils import utcnow

from .exceptions import ValidationError
from .models import SESBackend, ses_backends


class EmailResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="ses")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> SESBackend:
        return ses_backends[self.current_account][self.region]

    def verify_email_identity(self) -> ActionResult:
        pass

    def verify_email_address(self) -> ActionResult:
        pass

    def list_identities(self) -> ActionResult:
        pass

    def list_verified_email_addresses(self) -> ActionResult:
        pass

    def verify_domain_dkim(self) -> ActionResult:
        pass

    def verify_domain_identity(self) -> ActionResult:
        pass

    def delete_identity(self) -> ActionResult:
        pass

    def send_email(self) -> ActionResult:
        pass

    def send_templated_email(self) -> ActionResult:
        pass

    def send_bulk_templated_email(self) -> ActionResult:
        pass

    def send_raw_email(self) -> ActionResult:
        pass

    def get_send_quota(self) -> ActionResult:
        pass

    def get_identity_notification_attributes(self) -> ActionResult:
        pass

    def set_identity_feedback_forwarding_enabled(self) -> ActionResult:
        pass

    def set_identity_notification_topic(self) -> ActionResult:
        pass

    def get_send_statistics(self) -> ActionResult:
        pass

    def create_configuration_set(self) -> ActionResult:
        pass

    def describe_configuration_set(self) -> ActionResult:
        pass

    def create_configuration_set_event_destination(self) -> ActionResult:
        pass

    def create_template(self) -> ActionResult:
        pass

    def update_template(self) -> ActionResult:
        pass

    def get_template(self) -> ActionResult:
        template_name = self._get_param("TemplateName")
        template_data = self.backend.get_template(template_name)
        result = {"Template": template_data}
        return ActionResult(result)

    def list_templates(self) -> ActionResult:
        pass

    def test_render_template(self) -> ActionResult:
        pass

    def delete_template(self) -> ActionResult:
        pass

    def create_receipt_rule_set(self) -> ActionResult:
        pass

    def create_receipt_rule(self) -> ActionResult:
        pass

    def clone_receipt_rule_set(self) -> ActionResult:
        pass

    def set_active_receipt_rule_set(self) -> ActionResult:
        pass

    def describe_receipt_rule_set(self) -> ActionResult:
        pass

    def describe_active_receipt_rule_set(self) -> ActionResult:
        pass

    def delete_receipt_rule_set(self) -> ActionResult:
        pass

    def list_receipt_rule_sets(self) -> ActionResult:
        pass

    def describe_receipt_rule(self) -> ActionResult:
        pass

    def update_receipt_rule(self) -> ActionResult:
        pass

    def set_identity_mail_from_domain(self) -> ActionResult:
        pass

    def get_identity_mail_from_domain_attributes(self) -> ActionResult:
        pass

    def get_identity_verification_attributes(self) -> ActionResult:
        pass

    def delete_configuration_set(self) -> ActionResult:
        pass

    def list_configuration_sets(self) -> ActionResult:
        pass

    def update_configuration_set_reputation_metrics_enabled(self) -> ActionResult:
        pass

    def get_identity_dkim_attributes(self) -> ActionResult:
        pass
