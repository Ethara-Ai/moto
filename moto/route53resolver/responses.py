"""Handles incoming route53resolver requests/responses."""

import json
from typing import Any

from moto.core.exceptions import InvalidToken
from moto.core.responses import BaseResponse
from moto.route53resolver.exceptions import InvalidNextTokenException
from moto.route53resolver.models import Route53ResolverBackend, route53resolver_backends
from moto.route53resolver.validations import validate_args


class Route53ResolverResponse(BaseResponse):
    """Handler for Route53Resolver requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="route53-resolver")

    @property
    def route53resolver_backend(self) -> Route53ResolverBackend:
        """Return backend instance specific for this region."""
        pass

    def associate_resolver_rule(self) -> str:
        """Associate a Resolver rule with a VPC."""
        pass

    def create_resolver_endpoint(self) -> str:
        """Create an inbound or outbound Resolver endpoint."""
        pass

    def create_resolver_rule(self) -> str:
        """Specify which Resolver enpoint the queries will pass through."""
        pass

    def delete_resolver_endpoint(self) -> str:
        """Delete a Resolver endpoint."""
        pass

    def delete_resolver_rule(self) -> str:
        """Delete a Resolver rule."""
        pass

    def disassociate_resolver_rule(self) -> str:
        """Remove the association between a Resolver rule and a VPC."""
        pass

    def get_resolver_endpoint(self) -> str:
        """Return info about a specific Resolver endpoint."""
        pass

    def get_resolver_rule(self) -> str:
        """Return info about a specific Resolver rule."""
        pass

    def get_resolver_rule_association(self) -> str:
        """Return info about association between a Resolver rule and a VPC."""
        pass

    def list_resolver_endpoint_ip_addresses(self) -> str:
        """Returns list of IP addresses for specified Resolver endpoint."""
        pass

    def list_resolver_endpoints(self) -> str:
        """Returns list of all Resolver endpoints, filtered if specified."""
        pass

    def list_resolver_rules(self) -> str:
        """Returns list of all Resolver rules, filtered if specified."""
        pass

    def list_resolver_rule_associations(self) -> str:
        """Returns list of all Resolver associations, filtered if specified."""
        pass

    def list_tags_for_resource(self) -> str:
        """Lists all tags for the given resource."""
        resource_arn = self._get_param("ResourceArn")
        next_token = self._get_param("NextToken")
        max_results = self._get_param("MaxResults")
        tags, next_token = self.route53resolver_backend.list_tags_for_resource(
            resource_arn=resource_arn, next_token=next_token, max_results=max_results
        )

        response = {"Tags": tags, "NextToken": next_token}
        return json.dumps(response)

    def tag_resource(self) -> str:
        """Add one or more tags to a specified resource."""
        resource_arn = self._get_param("ResourceArn")
        tags = self._get_param("Tags")
        self.route53resolver_backend.tag_resource(resource_arn=resource_arn, tags=tags)
        return ""

    def untag_resource(self) -> str:
        """Removes one or more tags from the specified resource."""
        pass

    def update_resolver_endpoint(self) -> str:
        """Update name of Resolver endpoint."""
        pass

    def associate_resolver_endpoint_ip_address(self) -> str:
        pass

    def disassociate_resolver_endpoint_ip_address(self) -> str:
        pass

    def associate_resolver_query_log_config(self) -> str:
        """Associate an Amazon VPC with a query logging configuration."""
        pass

    def create_resolver_query_log_config(self) -> str:
        """Create a Resolver query logging configuration."""
        pass

    def get_resolver_query_log_config(self) -> str:
        """Get information about a specified Resolver query logging configuration."""
        pass

    def get_resolver_query_log_config_association(self) -> str:
        pass

    def list_resolver_query_log_configs(self) -> str:
        """List all resolver query logging configurations."""
        pass

    def list_resolver_query_log_config_associations(self) -> str:
        """List all associations between resolver query log configs and VPCs."""
        pass

    def update_resolver_dnssec_config(self) -> str:
        """Update the DNSSEC validation status for the specified resource."""
        pass

    def get_resolver_dnssec_config(self) -> str:
        """Get information about a resolver DNSSEC config."""
        pass

    def list_resolver_dnssec_configs(self) -> str:
        """Returns list of all Resolver dnssec configs, filtered if specified."""
        pass
