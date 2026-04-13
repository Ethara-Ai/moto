from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import SimpleDBBackend, sdb_backends


class SimpleDBResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="sdb")
        self.automated_parameter_parsing = True

    @property
    def sdb_backend(self) -> SimpleDBBackend:
        pass

    def create_domain(self) -> ActionResult:
        pass

    def delete_domain(self) -> ActionResult:
        pass

    def list_domains(self) -> ActionResult:
        pass

    def get_attributes(self) -> ActionResult:
        domain_name = self._get_param("DomainName")
        item_name = self._get_param("ItemName")
        attribute_names = self._get_param("AttributeNames")
        attributes = self.sdb_backend.get_attributes(
            domain_name=domain_name,
            item_name=item_name,
            attribute_names=attribute_names,
        )
        result = {"Attributes": attributes}
        return ActionResult(result)

    def put_attributes(self) -> ActionResult:
        pass
