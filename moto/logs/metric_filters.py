from typing import Any, Optional


def find_metric_transformation_by_name(
    metric_transformations: list[dict[str, Any]], metric_name: str
) -> Optional[dict[str, Any]]:
    pass


def find_metric_transformation_by_namespace(
    metric_transformations: list[dict[str, Any]], metric_namespace: str
) -> Optional[dict[str, Any]]:
    pass


class MetricFilters:
    def __init__(self) -> None:
        self.metric_filters: list[dict[str, Any]] = []

    def add_filter(
        self,
        filter_name: str,
        filter_pattern: str,
        log_group_name: str,
        metric_transformations: str,
    ) -> None:
        pass

    def get_matching_filters(
        self,
        prefix: Optional[str] = None,
        log_group_name: Optional[str] = None,
        metric_name: Optional[str] = None,
        metric_namespace: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        pass

    def delete_filter(
        self, filter_name: Optional[str] = None, log_group_name: Optional[str] = None
    ) -> list[dict[str, Any]]:
        pass
