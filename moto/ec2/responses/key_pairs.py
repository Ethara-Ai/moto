from moto.core.responses import ActionResult

from ._base_response import EC2BaseResponse


class KeyPairs(EC2BaseResponse):
    def create_key_pair(self) -> ActionResult:
        pass

    def delete_key_pair(self) -> ActionResult:
        pass

    def describe_key_pairs(self) -> ActionResult:
        names = self._get_param("KeyNames", [])
        filters = self._filters_from_querystring()
        key_pairs = self.ec2_backend.describe_key_pairs(names, filters)
        include_public_key = self._get_bool_param("IncludePublicKey", False)
        public_key_attribute_path = (
            "DescribeKeyPairsResult.KeyPairs.KeyPairInfo.PublicKey"
        )
        if include_public_key:
            self._include_in_response(public_key_attribute_path)
        else:
            self._exclude_from_response(public_key_attribute_path)
        result = {"KeyPairs": key_pairs}
        return ActionResult(result)

    def import_key_pair(self) -> ActionResult:
        pass
