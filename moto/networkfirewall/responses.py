"""Handles incoming networkfirewall requests, invokes methods, returns responses."""

import json

from moto.core.responses import BaseResponse

from .models import NetworkFirewallBackend, networkfirewall_backends


class NetworkFirewallResponse(BaseResponse):
    """Handler for NetworkFirewall requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="networkfirewall")

    @property
    def networkfirewall_backend(self) -> NetworkFirewallBackend:
        """Return backend instance specific for this region."""
        pass

    def create_firewall(self) -> str:
        pass

    def describe_logging_configuration(self) -> str:
        pass

    def update_logging_configuration(self) -> str:
        pass

    def list_firewalls(self) -> str:
        pass

    def describe_firewall(self) -> str:
        pass
