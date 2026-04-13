from urllib.parse import unquote

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import IoTBackend, iot_backends


class IoTResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="iot")

    @property
    def iot_backend(self) -> IoTBackend:
        pass

    def create_certificate_from_csr(self) -> ActionResult:
        pass

    def create_thing(self) -> ActionResult:
        thing_name = self._get_param("thingName")
        thing_type_name = self._get_param("thingTypeName")
        attribute_payload = self._get_param("attributePayload")
        billing_group_name = self._get_param("billingGroupName")
        thing = self.iot_backend.create_thing(
            thing_name=thing_name,
            thing_type_name=thing_type_name,
            attribute_payload=attribute_payload,
            billing_group_name=billing_group_name,
        )
        return ActionResult(
            {
                "thingName": thing.thing_name,
                "thingArn": thing.arn,
                "thingId": thing.thing_id,
            }
        )

    def create_thing_type(self) -> ActionResult:
        thing_type_name = self._get_param("thingTypeName")
        thing_type_properties = self._get_param("thingTypeProperties")
        thing_type_name, thing_type_arn = self.iot_backend.create_thing_type(
            thing_type_name=thing_type_name, thing_type_properties=thing_type_properties
        )
        return ActionResult(
            {"thingTypeName": thing_type_name, "thingTypeArn": thing_type_arn}
        )

    def list_thing_types(self) -> ActionResult:
        previous_next_token = self._get_param("nextToken")
        max_results = self._get_int_param(
            "maxResults", 50
        )  # not the default, but makes testing easier
        thing_type_name = self._get_param("thingTypeName")
        _types = self.iot_backend.list_thing_types(thing_type_name=thing_type_name)
        thing_types = [_.to_dict() for _ in _types]
        if previous_next_token is None:
            result = thing_types[0:max_results]
            next_token = str(max_results) if len(thing_types) > max_results else None
        else:
            token = int(previous_next_token)
            result = thing_types[token : token + max_results]
            next_token = (
                str(token + max_results)
                if len(thing_types) > token + max_results
                else None
            )

        return ActionResult({"thingTypes": result, "nextToken": next_token})

    def list_things(self) -> ActionResult:
        pass

    def describe_thing(self) -> ActionResult:
        thing_name = self._get_param("thingName")
        thing = self.iot_backend.describe_thing(thing_name=thing_name)
        return ActionResult(
            thing.to_dict(include_default_client_id=True, include_thing_id=True)
        )

    def describe_thing_type(self) -> ActionResult:
        thing_type_name = self._get_param("thingTypeName")
        thing_type = self.iot_backend.describe_thing_type(
            thing_type_name=thing_type_name
        )
        return ActionResult(thing_type.to_dict())

    def describe_endpoint(self) -> ActionResult:
        pass

    def delete_thing(self) -> ActionResult:
        thing_name = self._get_param("thingName")
        self.iot_backend.delete_thing(thing_name=thing_name)
        return EmptyResult()

    def delete_thing_type(self) -> ActionResult:
        thing_type_name = self._get_param("thingTypeName")
        self.iot_backend.delete_thing_type(thing_type_name=thing_type_name)
        return EmptyResult()

    def deprecate_thing_type(self) -> ActionResult:
        pass

    def update_thing(self) -> ActionResult:
        thing_name = self._get_param("thingName")
        thing_type_name = self._get_param("thingTypeName")
        attribute_payload = self._get_param("attributePayload")
        remove_thing_type = self._get_param("removeThingType")
        self.iot_backend.update_thing(
            thing_name=thing_name,
            thing_type_name=thing_type_name,
            attribute_payload=attribute_payload,
            remove_thing_type=remove_thing_type,
        )
        return EmptyResult()

    def create_job(self) -> ActionResult:
        pass

    def describe_job(self) -> ActionResult:
        pass

    def delete_job(self) -> ActionResult:
        pass

    def cancel_job(self) -> ActionResult:
        pass

    def get_job_document(self) -> ActionResult:
        pass

    def list_jobs(self) -> ActionResult:
        # not the default, but makes testing easier
        pass

    def describe_job_execution(self) -> ActionResult:
        pass

    def cancel_job_execution(self) -> ActionResult:
        pass

    def delete_job_execution(self) -> ActionResult:
        pass

    def list_job_executions_for_job(self) -> ActionResult:
        pass

    def list_job_executions_for_thing(self) -> ActionResult:
        pass

    def create_keys_and_certificate(self) -> ActionResult:
        pass

    def delete_ca_certificate(self) -> ActionResult:
        pass

    def delete_certificate(self) -> ActionResult:
        pass

    def describe_ca_certificate(self) -> ActionResult:
        pass

    def describe_certificate(self) -> ActionResult:
        pass

    def get_registration_code(self) -> ActionResult:
        pass

    def list_certificates(self) -> ActionResult:
        # page_size = self._get_int_param("pageSize")
        # marker = self._get_param("marker")
        # ascending_order = self._get_param("ascendingOrder")
        pass

    def list_certificates_by_ca(self) -> ActionResult:
        pass

    def register_ca_certificate(self) -> ActionResult:
        pass

    def register_certificate(self) -> ActionResult:
        certificate_pem = self._get_param("certificatePem")
        ca_certificate_pem = self._get_param("caCertificatePem")
        set_as_active = self._get_bool_param("setAsActive")
        status = self._get_param("status")

        cert = self.iot_backend.register_certificate(
            certificate_pem=certificate_pem,
            ca_certificate_pem=ca_certificate_pem,
            set_as_active=set_as_active,
            status=status,
        )
        return ActionResult(
            {"certificateId": cert.certificate_id, "certificateArn": cert.arn}
        )

    def register_certificate_without_ca(self) -> ActionResult:
        pass

    def update_ca_certificate(self) -> ActionResult:
        pass

    def update_certificate(self) -> ActionResult:
        pass

    def create_policy(self) -> ActionResult:
        policy_name = self._get_param("policyName")
        policy_document = self._get_param("policyDocument")
        policy = self.iot_backend.create_policy(
            policy_name=policy_name, policy_document=policy_document
        )
        return ActionResult(policy.to_dict_at_creation())

    def list_policies(self) -> ActionResult:
        pass

    def get_policy(self) -> ActionResult:
        policy_name = self._get_param("policyName")
        policy = self.iot_backend.get_policy(policy_name=policy_name)
        return ActionResult(policy.to_get_dict())

    def delete_policy(self) -> ActionResult:
        policy_name = self._get_param("policyName")
        self.iot_backend.delete_policy(policy_name=policy_name)
        return EmptyResult()

    def create_policy_version(self) -> ActionResult:
        policy_name = self._get_param("policyName")
        policy_document = self._get_param("policyDocument")
        set_as_default = self._get_bool_param("setAsDefault")
        policy_version = self.iot_backend.create_policy_version(
            policy_name, policy_document, set_as_default
        )

        return ActionResult(dict(policy_version.to_dict_at_creation()))

    def set_default_policy_version(self) -> ActionResult:
        policy_name = self._get_param("policyName")
        version_id = self._get_param("policyVersionId")
        self.iot_backend.set_default_policy_version(policy_name, version_id)

        return EmptyResult()

    def get_policy_version(self) -> ActionResult:
        pass

    def list_policy_versions(self) -> ActionResult:
        pass

    def delete_policy_version(self) -> ActionResult:
        pass

    def attach_policy(self) -> ActionResult:
        pass

    def list_attached_policies(self) -> ActionResult:
        pass

    def attach_principal_policy(self) -> ActionResult:
        pass

    def detach_policy(self) -> ActionResult:
        pass

    def detach_principal_policy(self) -> ActionResult:
        pass

    def list_principal_policies(self) -> ActionResult:
        pass

    def list_policy_principals(self) -> ActionResult:
        policy_name = self.headers.get("x-amzn-iot-policy")
        principals = self.iot_backend.list_policy_principals(policy_name=policy_name)
        return ActionResult({"principals": principals})

    def list_targets_for_policy(self) -> ActionResult:
        """https://docs.aws.amazon.com/iot/latest/apireference/API_ListTargetsForPolicy.html"""
        policy_name = self._get_param("policyName")
        principals = self.iot_backend.list_targets_for_policy(policy_name=policy_name)
        return ActionResult({"targets": principals})

    def attach_thing_principal(self) -> ActionResult:
        pass

    def detach_thing_principal(self) -> ActionResult:
        pass

    def list_principal_things(self) -> ActionResult:
        pass

    def list_thing_principals(self) -> ActionResult:
        pass

    def list_thing_principals_v2(self) -> ActionResult:
        pass

    def describe_thing_group(self) -> ActionResult:
        pass

    def create_thing_group(self) -> ActionResult:
        pass

    def delete_thing_group(self) -> ActionResult:
        pass

    def list_thing_groups(self) -> ActionResult:
        # next_token = self._get_param("nextToken")
        # max_results = self._get_int_param("maxResults")
        parent_group = self._get_param("parentGroup")
        name_prefix_filter = self._get_param("namePrefixFilter")
        recursive = self._get_bool_param("recursive")
        thing_groups = self.iot_backend.list_thing_groups(
            parent_group=parent_group,
            name_prefix_filter=name_prefix_filter,
            recursive=recursive,
        )
        next_token = None
        rets = [
            {"groupName": _.thing_group_name, "groupArn": _.arn} for _ in thing_groups
        ]
        # TODO: implement pagination in the future
        return ActionResult({"thingGroups": rets, "nextToken": next_token})

    def update_thing_group(self) -> ActionResult:
        pass

    def add_thing_to_thing_group(self) -> ActionResult:
        pass

    def remove_thing_from_thing_group(self) -> ActionResult:
        pass

    def list_things_in_thing_group(self) -> ActionResult:
        pass

    def list_thing_groups_for_thing(self) -> ActionResult:
        pass

    def update_thing_groups_for_thing(self) -> ActionResult:
        pass

    def list_topic_rules(self) -> ActionResult:
        pass

    def get_topic_rule(self) -> ActionResult:
        pass

    def create_topic_rule(self) -> ActionResult:
        pass

    def replace_topic_rule(self) -> ActionResult:
        pass

    def delete_topic_rule(self) -> ActionResult:
        pass

    def enable_topic_rule(self) -> ActionResult:
        pass

    def disable_topic_rule(self) -> ActionResult:
        pass

    def create_domain_configuration(self) -> ActionResult:
        pass

    def delete_domain_configuration(self) -> ActionResult:
        pass

    def describe_domain_configuration(self) -> ActionResult:
        pass

    def list_domain_configurations(self) -> ActionResult:
        pass

    def update_domain_configuration(self) -> ActionResult:
        pass

    def search_index(self) -> ActionResult:
        pass

    def create_role_alias(self) -> ActionResult:
        role_alias_name = self._get_param("roleAlias")
        role_arn = self._get_param("roleArn")
        credential_duration_seconds = self._get_int_param(
            "credentialDurationSeconds", 3600
        )
        created_role_alias = self.iot_backend.create_role_alias(
            role_alias_name=role_alias_name,
            role_arn=role_arn,
            credential_duration_seconds=credential_duration_seconds,
        )
        return ActionResult(
            {
                "roleAlias": created_role_alias.role_alias,
                "roleAliasArn": created_role_alias.arn,
            }
        )

    def list_role_aliases(self) -> ActionResult:
        # page_size = self._get_int_param("pageSize")
        # marker = self._get_param("marker")
        # ascending_order = self._get_param("ascendingOrder")
        pass

    def describe_role_alias(self) -> ActionResult:
        role_alias_name = self._get_param("roleAlias")
        role_alias = self.iot_backend.describe_role_alias(
            role_alias_name=role_alias_name
        )
        return ActionResult({"roleAliasDescription": role_alias.to_dict()})

    def update_role_alias(self) -> ActionResult:
        pass

    def delete_role_alias(self) -> ActionResult:
        role_alias_name = self._get_param("roleAlias")
        self.iot_backend.delete_role_alias(role_alias_name=role_alias_name)
        return EmptyResult()

    def get_indexing_configuration(self) -> ActionResult:
        pass

    def update_indexing_configuration(self) -> ActionResult:
        pass

    def create_job_template(self) -> ActionResult:
        job_template = self.iot_backend.create_job_template(
            job_template_id=self._get_param("jobTemplateId"),
            description=self._get_param("description"),
            document_source=self._get_param("documentSource"),
            document=self._get_param("document"),
            presigned_url_config=self._get_param("presignedUrlConfig"),
            job_executions_rollout_config=self._get_param("jobExecutionsRolloutConfig"),
            abort_config=self._get_param("abortConfig"),
            job_execution_retry_config=self._get_param("jobExecutionsRetryConfig"),
            timeout_config=self._get_param("timeoutConfig"),
        )

        return ActionResult(
            {
                "jobTemplateArn": job_template.job_template_arn,
                "jobTemplateId": job_template.job_template_id,
            }
        )

    def list_job_templates(self) -> ActionResult:
        pass

    def delete_job_template(self) -> ActionResult:
        job_template_id = self._get_param("jobTemplateId")

        self.iot_backend.delete_job_template(job_template_id=job_template_id)

        return EmptyResult()

    def describe_job_template(self) -> ActionResult:
        pass

    def create_billing_group(self) -> ActionResult:
        billing_group_name = self._get_param("billingGroupName")
        billing_group_properties = self._get_param("billingGroupProperties")
        billing_group = self.iot_backend.create_billing_group(
            billing_group_name=billing_group_name,
            billing_group_properties=billing_group_properties,
        )
        return ActionResult(billing_group.to_dict())

    def describe_billing_group(self) -> ActionResult:
        billing_group_name = self._get_param("billingGroupName")
        billing_group = self.iot_backend.describe_billing_group(
            billing_group_name=billing_group_name
        )
        return ActionResult(billing_group.to_description_dict())

    def delete_billing_group(self) -> ActionResult:
        billing_group_name = self._get_param("billingGroupName")

        self.iot_backend.delete_billing_group(billing_group_name=billing_group_name)
        return EmptyResult()

    def list_billing_groups(self) -> ActionResult:
        pass

    def update_billing_group(self) -> ActionResult:
        billing_group_name = self._get_param("billingGroupName")
        billing_group_properties = self._get_param("billingGroupProperties")
        expected_version = self._get_param("expectedVersion")

        version = self.iot_backend.update_billing_group(
            billing_group_name=billing_group_name,
            billing_group_properties=billing_group_properties,
            expected_version=expected_version,
        )

        return ActionResult({"version": version})

    def add_thing_to_billing_group(self) -> ActionResult:
        self.iot_backend.add_thing_to_billing_group(
            billing_group_name=self._get_param("billingGroupName"),
            billing_group_arn=self._get_param("billingGroupArn"),
            thing_name=self._get_param("thingName"),
            thing_arn=self._get_param("thingArn"),
        )

        return EmptyResult()

    def remove_thing_from_billing_group(self) -> ActionResult:
        pass

    def list_things_in_billing_group(self) -> ActionResult:
        pass
