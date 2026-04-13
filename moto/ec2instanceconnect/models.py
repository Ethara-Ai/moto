import json

from moto.core.base_backend import BackendDict, BaseBackend


class Ec2InstanceConnectBackend(BaseBackend):
    def send_ssh_public_key(self) -> str:
        pass


ec2instanceconnect_backends = BackendDict(Ec2InstanceConnectBackend, "ec2")
