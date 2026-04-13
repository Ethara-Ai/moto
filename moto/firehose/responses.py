"""Handles Firehose API requests, invokes method and returns response."""

from moto.core.responses import ActionResult, BaseResponse, EmptyResult

from .models import FirehoseBackend, firehose_backends


class FirehoseResponse(BaseResponse):
    """Handler for Firehose requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="firehose")
        self.automated_parameter_parsing = True

    @property
    def firehose_backend(self) -> FirehoseBackend:
        """Return backend instance specific to this region."""
        pass

    def create_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to CreateDeliveryStream request."""
        pass

    def delete_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to DeleteDeliveryStream request."""
        pass

    def describe_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to DescribeDeliveryStream request."""
        pass

    def list_delivery_streams(self) -> ActionResult:
        """Prepare arguments and respond to ListDeliveryStreams request."""
        pass

    def list_tags_for_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to ListTagsForDeliveryStream()."""
        pass

    def put_record(self) -> ActionResult:
        """Prepare arguments and response to PutRecord()."""
        result = self.firehose_backend.put_record(
            self._get_param("DeliveryStreamName"), self._get_param("Record")
        )
        return ActionResult(result)

    def put_record_batch(self) -> ActionResult:
        """Prepare arguments and response to PutRecordBatch()."""
        result = self.firehose_backend.put_record_batch(
            self._get_param("DeliveryStreamName"), self._get_param("Records")
        )
        return ActionResult(result)

    def tag_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to TagDeliveryStream request."""
        pass

    def untag_delivery_stream(self) -> ActionResult:
        """Prepare arguments and respond to UntagDeliveryStream()."""
        pass

    def update_destination(self) -> ActionResult:
        """Prepare arguments and respond to UpdateDestination()."""
        pass

    def start_delivery_stream_encryption(self) -> ActionResult:
        pass

    def stop_delivery_stream_encryption(self) -> ActionResult:
        pass
