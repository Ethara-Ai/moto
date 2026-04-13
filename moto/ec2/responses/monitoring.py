from ._base_response import EC2BaseResponse


class Monitoring(EC2BaseResponse):
    def monitor_instances(self) -> str:
        pass

    def unmonitor_instances(self) -> str:
        pass
