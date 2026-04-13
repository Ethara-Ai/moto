import json

from moto.core.responses import BaseResponse

from .models import MeteringMarketplaceBackend, meteringmarketplace_backends


class MarketplaceMeteringResponse(BaseResponse):
    @property
    def backend(self) -> MeteringMarketplaceBackend:
        return meteringmarketplace_backends[self.current_account][self.region]

    def batch_meter_usage(self) -> str:
        pass
