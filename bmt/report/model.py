from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class RunMetadata:
    suite: str
    workgroup: str
    rpu: int
    runs: List[str]
    result_cache: str
    generated_at: str
    source_data_size_tb: Optional[float] = None
    storage_size_tb: Optional[float] = None
    compute_unit_cost: Optional[float] = None
    storage_unit_cost_per_gb_month: Optional[float] = None
    storage_monthly_cost: Optional[float] = None


@dataclass
class ScenarioRunMetrics:
    run_name: str
    execution_seconds: Optional[float]
    row_count: Optional[int] = None
    query_id: Optional[str] = None
    session_id: Optional[str] = None
    status: str = "UNKNOWN"


@dataclass
class ScenarioResult:
    scenario_id: str
    description: str
    ctas: bool
    runs: List[ScenarioRunMetrics] = field(default_factory=list)
    explain_summary: Optional[str] = None
    notes: Optional[str] = None

    @property
    def row_count(self) -> Optional[int]:
        counts = [r.row_count for r in self.runs if r.row_count is not None]
        return counts[0] if counts else None

    @property
    def min_seconds(self) -> Optional[float]:
        values = [r.execution_seconds for r in self.runs if r.execution_seconds is not None]
        return min(values) if values else None

    @property
    def max_seconds(self) -> Optional[float]:
        values = [r.execution_seconds for r in self.runs if r.execution_seconds is not None]
        return max(values) if values else None

    @property
    def avg_seconds(self) -> Optional[float]:
        values = [r.execution_seconds for r in self.runs if r.execution_seconds is not None]
        return sum(values) / len(values) if values else None

    @property
    def is_idempotent(self) -> bool:
        counts = [r.row_count for r in self.runs if r.row_count is not None]
        if counts:
            return len(set(counts)) == 1
        counts = [r.execution_seconds for r in self.runs if r.execution_seconds is not None]
        return len(set(counts)) <= 1 if counts else True

    @property
    def run_names(self) -> List[str]:
        return [r.run_name for r in self.runs]


@dataclass
class TuningResult:
    suggestions: List[str]
    before_metrics: Dict[str, Optional[float]]
    after_metrics: Dict[str, Optional[float]]
    notes: Optional[str] = None


@dataclass
class RunResult:
    run_id: str
    engine: str
    metadata: RunMetadata
    scenarios: List[ScenarioResult]
    query_id: str
    session_id: str
    cost_estimate: str
    idempotent: bool
    ddl_snapshot_path: str
    evidence_files: List[str]
    tuning: TuningResult
    aggregate: Dict[str, Optional[float]]
    explain_summary: str
    status: str = "simulated"
