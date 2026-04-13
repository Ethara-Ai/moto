import base64
import re
from collections import defaultdict
from typing import Any

from moto.core.responses import TYPE_RESPONSE, ActionResult, BaseResponse, EmptyResult
from moto.core.utils import camelcase_to_underscores, ensure_boolean

from .exceptions import InvalidParameterValue, SNSInvalidParameter, SNSNotFoundError
from .models import SNSBackend, sns_backends
from .utils import is_e164


def transform_tags(tags: dict[str, str]) -> list[dict[str, str]]:
    pass


def transform_attributes(attributes: dict[str, str]) -> dict[str, str]:
    # Botocore models this as dict[str, str], but responses from AWS serialize boolean values
    # as `true` not `True`, so we have to do a bit of manipulation here.
    pass


class SNSResponse(BaseResponse):
    SMS_ATTR_REGEX = re.compile(
        r"^attributes\.entry\.(?P<index>\d+)\.(?P<type>key|value)$"
    )
    OPT_OUT_PHONE_NUMBER_REGEX = re.compile(r"^\+?\d+$")
    RESPONSE_KEY_PATH_TO_TRANSFORMER = {
        "GetEndpointAttributesResponse.Attributes": transform_attributes,
        "GetPlatformApplicationAttributesResponse.Attributes": transform_attributes,
        "GetSMSAttributesResponse.Attributes": transform_attributes,
        "GetSubscriptionAttributesResponse.Attributes": transform_attributes,
        "GetTopicAttributesResponse.Attributes": transform_attributes,
        "ListEndpointsByPlatformApplicationResponse.Endpoints.Endpoint.Attributes": transform_attributes,
        "ListPlatformApplicationsResponse.PlatformApplications.PlatformApplication.Attributes": transform_attributes,
        "ListTagsForResourceResponse.Tags": transform_tags,
    }

    def __init__(self) -> None:
        super().__init__(service_name="sns")
        self.automated_parameter_parsing = True

    @property
    def backend(self) -> SNSBackend:
        return sns_backends[self.current_account][self.region]

    def _get_attributes(self) -> dict[str, Any]:
        attributes = self._get_param("Attributes", {})
        boolean_attributes = [
            "ContentBasedDeduplication",
            "Enabled",
            "FifoTopic",
            "RawMessageDelivery",
        ]
        for attribute in boolean_attributes:
            if attribute in attributes:
                attributes[attribute] = ensure_boolean(attributes[attribute])
        return attributes

    def _get_tags(self) -> dict[str, str]:
        tags = self._get_param("Tags", [])
        return {tag["Key"]: tag["Value"] for tag in tags}

    def _parse_message_attributes(self) -> dict[str, Any]:
        message_attributes = self._get_param("MessageAttributes", {})
        return self._transform_message_attributes(message_attributes)

    def _transform_message_attributes(
        self, message_attributes: dict[str, Any]
    ) -> dict[str, Any]:
        # SNS converts some key names before forwarding messages
        # DataType -> Type, StringValue -> Value, BinaryValue -> Value
        transformed_message_attributes = {}
        for name, value in message_attributes.items():
            # validation
            data_type = value["DataType"]
            if not data_type:
                raise InvalidParameterValue(
                    f"The message attribute '{name}' must contain non-empty message attribute value."
                )

            data_type_parts = data_type.split(".")
            if data_type_parts[0] not in [
                "String",
                "Binary",
                "Number",
            ]:
                raise InvalidParameterValue(
                    f"The message attribute '{name}' has an invalid message "
                    "attribute type, the set of supported type prefixes is "
                    "Binary, Number, and String."
                )

            transform_value = None
            if "StringValue" in value:
                transform_value = value["StringValue"]
                if data_type == "Number":
                    try:
                        int(transform_value)
                    except ValueError:
                        try:
                            float(transform_value)
                        except ValueError:
                            raise InvalidParameterValue(
                                "An error occurred (ParameterValueInvalid) "
                                "when calling the Publish operation: "
                                f"Could not cast message attribute '{name}' value to number."
                            )
            elif "BinaryValue" in value:
                transform_value = base64.b64encode(value["BinaryValue"]).decode()
            if transform_value == "":
                raise InvalidParameterValue(
                    f"The message attribute '{name}' must contain non-empty "
                    "message attribute value for message attribute "
                    f"type '{data_type[0]}'."
                )

            # transformation
            transformed_message_attributes[name] = {
                "Type": data_type,
                "Value": transform_value,
            }

        return transformed_message_attributes

    def create_topic(self) -> ActionResult:
        name = self._get_param("Name")
        attributes = self._get_attributes()
        tags = self._get_tags()
        topic = self.backend.create_topic(name, attributes, tags)
        result = {"TopicArn": topic.arn}
        return ActionResult(result)

    def list_topics(self) -> ActionResult:
        pass

    def delete_topic(self) -> ActionResult:
        topic_arn = self._get_param("TopicArn")
        self.backend.delete_topic(topic_arn)
        return EmptyResult()

    def get_topic_attributes(self) -> ActionResult:
        pass

    def set_topic_attributes(self) -> ActionResult:
        pass

    def subscribe(self) -> ActionResult:
        topic_arn = self._get_param("TopicArn")
        endpoint = self._get_param("Endpoint")
        protocol = self._get_param("Protocol")
        attributes = self._get_attributes()

        subscription = self.backend.subscribe(topic_arn, endpoint, protocol)

        if attributes is not None:
            # We need to set the FilterPolicyScope first, as the validation of the FilterPolicy will depend on it
            if "FilterPolicyScope" in attributes:
                filter_policy_scope = attributes.pop("FilterPolicyScope")
                self.backend.set_subscription_attributes(
                    subscription.arn, "FilterPolicyScope", filter_policy_scope
                )

            for attr_name, attr_value in attributes.items():
                self.backend.set_subscription_attributes(
                    subscription.arn, attr_name, attr_value
                )

        result = {"SubscriptionArn": subscription.arn}
        return ActionResult(result)

    def unsubscribe(self) -> ActionResult:
        subscription_arn = self._get_param("SubscriptionArn")
        self.backend.unsubscribe(subscription_arn)
        return EmptyResult()

    def list_subscriptions(self) -> ActionResult:
        pass

    def list_subscriptions_by_topic(self) -> ActionResult:
        topic_arn = self._get_param("TopicArn")
        next_token = self._get_param("NextToken")
        subscriptions, next_token = self.backend.list_subscriptions_by_topic(
            topic_arn, next_token=next_token
        )
        result = {"Subscriptions": subscriptions, "NextToken": next_token}
        return ActionResult(result)

    def publish(self) -> ActionResult:
        target_arn = self._get_param("TargetArn")
        topic_arn = self._get_param("TopicArn")
        phone_number = self._get_param("PhoneNumber")
        subject = self._get_param("Subject")
        message_group_id = self._get_param("MessageGroupId")
        message_deduplication_id = self._get_param("MessageDeduplicationId")
        message_structure = self._get_param("MessageStructure")

        message_attributes = self._parse_message_attributes()

        arn = None
        if phone_number is not None:
            # Check phone is correct syntax (e164)
            if not is_e164(phone_number):
                raise SNSInvalidParameter("Phone number does not meet the E164 format")
        elif target_arn is not None:
            arn = target_arn
        else:
            arn = topic_arn

        message = self._get_param("Message")

        try:
            message_id = self.backend.publish(
                message,
                arn=arn,
                phone_number=phone_number,
                subject=subject,
                message_attributes=message_attributes,
                group_id=message_group_id,
                deduplication_id=message_deduplication_id,
                message_structure=message_structure,
            )
        except ValueError as err:
            raise SNSInvalidParameter(str(err))

        result = {"MessageId": message_id}
        return ActionResult(result)

    def publish_batch(self) -> ActionResult:
        pass

    def create_platform_application(self) -> ActionResult:
        pass

    def get_platform_application_attributes(self) -> ActionResult:
        pass

    def set_platform_application_attributes(self) -> ActionResult:
        pass

    def list_platform_applications(self) -> ActionResult:
        pass

    def delete_platform_application(self) -> ActionResult:
        pass

    def create_platform_endpoint(self) -> ActionResult:
        pass

    def list_endpoints_by_platform_application(self) -> ActionResult:
        pass

    def get_endpoint_attributes(self) -> ActionResult:
        pass

    def set_endpoint_attributes(self) -> ActionResult:
        pass

    def delete_endpoint(self) -> ActionResult:
        arn = self._get_param("EndpointArn")
        self.backend.delete_endpoint(arn)
        return EmptyResult()

    def get_subscription_attributes(self) -> ActionResult:
        pass

    def set_subscription_attributes(self) -> ActionResult:
        arn = self._get_param("SubscriptionArn")
        attr_name = self._get_param("AttributeName")
        attr_value = self._get_param("AttributeValue")
        if attr_name == "RawMessageDelivery":
            attr_value = ensure_boolean(attr_value)
        self.backend.set_subscription_attributes(arn, attr_name, attr_value)
        return EmptyResult()

    def set_sms_attributes(self) -> ActionResult:
        # attributes.entry.1.key
        # attributes.entry.1.value
        # to
        # 1: {key:X, value:Y}
        pass

    def get_sms_attributes(self) -> ActionResult:
        pass

    def check_if_phone_number_is_opted_out(
        self,
    ) -> ActionResult:
        pass

    def list_phone_numbers_opted_out(self) -> ActionResult:
        pass

    def opt_in_phone_number(self) -> ActionResult:
        pass

    def add_permission(self) -> ActionResult:
        pass

    def remove_permission(self) -> ActionResult:
        pass

    def confirm_subscription(self) -> ActionResult:
        pass

    def list_tags_for_resource(self) -> ActionResult:
        arn = self._get_param("ResourceArn")
        tags = self.backend.list_tags_for_resource(arn)
        result = {"Tags": tags}
        return ActionResult(result)

    def tag_resource(self) -> ActionResult:
        arn = self._get_param("ResourceArn")
        tags = self._get_tags()
        self.backend.tag_resource(arn, tags)
        return EmptyResult()

    def untag_resource(self) -> ActionResult:
        pass

    @staticmethod
    def serve_pem(request: Any, full_url: str, headers: Any) -> TYPE_RESPONSE:
        pass
