from typing import Dict, Any, List


class DBAdapter:
    """Base adapter interface for different DB engines."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config

    def connect(self) -> None:
        raise NotImplementedError()

    def prepare_environment(self) -> None:
        raise NotImplementedError()

    def upload_sql(self, sql: str, label: str) -> str:
        raise NotImplementedError()

    def convert_to_base_query(self, original_sql: str) -> str:
        raise NotImplementedError()

    def tune_query(self, base_sql: str) -> str:
        raise NotImplementedError()

    def execute(self, sql: str) -> Dict[str, Any]:
        raise NotImplementedError()

    def explain(self, sql: str) -> str:
        raise NotImplementedError()

    def collect_metrics(self, query_id: str) -> Dict[str, Any]:
        raise NotImplementedError()

    def collect_query_metadata(self, query_id: str) -> Dict[str, Any]:
        raise NotImplementedError()

    def snapshot_ddl_storage(self) -> Dict[str, Any]:
        raise NotImplementedError()

    def verify_equivalence(self, original_sql: str, tuned_sql: str) -> Dict[str, Any]:
        raise NotImplementedError()

    def close(self) -> None:
        raise NotImplementedError()
