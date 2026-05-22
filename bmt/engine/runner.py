import os
import json
import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional

from bmt.report.model import (
    RunMetadata,
    RunResult,
    ScenarioResult,
    ScenarioRunMetrics,
    TuningResult,
)


class ScenarioEngine:
    def __init__(self, engine_name: str, config: Dict[str, Any], dry_run: bool = True):
        self.engine_name = engine_name
        self.config = config
        self.dry_run = dry_run

    def _make_artifacts(self, run_id: str, base_dir: str) -> Dict[str, str]:
        date = datetime.utcnow().strftime("%Y-%m-%d")
        base = os.path.join(base_dir, date, run_id)
        os.makedirs(base, exist_ok=True)
        return {"base_dir": base}

    def _create_scenarios(self, suite: str) -> List[ScenarioResult]:
        run_names = ["run2_256RPU", "run3_256RPU", "run4_256RPU", "run5_256RPU", "run6_256RPU"]
        sample = [
            ("S01", "exercise_power_count", False, 50, [4.753, 4.742, 4.681, 4.774, 4.663]),
            ("S02", "rolling_power_analysis", False, 100, [10.437, 6.221, 6.111, 6.084, 6.332]),
            ("S03", "steps_stress_correlation", False, 1000, [27.175, 26.946, 27.190, 27.258, 27.369]),
        ]
        scenarios: List[ScenarioResult] = []
        for idx, description, ctas, rows, timings in sample:
            runs = []
            for run_name, seconds in zip(run_names, timings):
                runs.append(
                    ScenarioRunMetrics(
                        run_name=run_name,
                        execution_seconds=seconds,
                        row_count=rows,
                        query_id=f"q-{uuid.uuid4().hex[:12]}",
                        session_id=f"s-{uuid.uuid4().hex[:12]}",
                        status="FINISHED",
                    )
                )
            scenarios.append(
                ScenarioResult(
                    scenario_id=idx,
                    description=description,
                    ctas=ctas,
                    runs=runs,
                    explain_summary=f"Placeholder explain summary for {description}",
                    notes="No tuning applied yet",
                )
            )
        return scenarios

    def _compute_aggregate(self, scenarios: List[ScenarioResult]) -> Dict[str, Any]:
        all_avg = [s.avg_seconds for s in scenarios if s.avg_seconds is not None]
        total = sum([s.avg_seconds or 0 for s in scenarios])
        runs = len(scenarios[0].runs) if scenarios else 0
        return {
            "runs": runs,
            "total_seconds": total,
            "min_seconds": min(all_avg) if all_avg else None,
            "max_seconds": max(all_avg) if all_avg else None,
            "avg_seconds": sum(all_avg) / len(all_avg) if all_avg else None,
            "cost_total": None,
        }

    def _format_cost(self, rpu: int, avg_seconds: Optional[float]) -> str:
        if avg_seconds is None:
            return "n/a"
        unit_cost = self.config.get("compute_cost_per_rpu_hour", 0.375)
        cost = rpu * avg_seconds / 3600.0 * unit_cost
        return f"${cost:.4f}"

    def run(self, run_id: str, suite: str) -> Dict[str, Any]:
        base_dir = self.config.get("evidence_dir", "evidence")
        artifacts = self._make_artifacts(run_id, base_dir)

        metadata = RunMetadata(
            suite=suite,
            workgroup=self.config.get("workgroup", "default-wg"),
            rpu=int(self.config.get("rpu", 256)),
            runs=["run2_256RPU", "run3_256RPU", "run4_256RPU", "run5_256RPU", "run6_256RPU"],
            result_cache=self.config.get("result_cache", "OFF"),
            generated_at=datetime.utcnow().isoformat() + "Z",
            source_data_size_tb=self.config.get("source_data_size_tb", 100.0),
            storage_size_tb=self.config.get("storage_size_tb", 18.35),
            compute_unit_cost=self.config.get("compute_cost_per_rpu_hour", 0.375),
            storage_unit_cost_per_gb_month=self.config.get("storage_cost_per_gb_month", 0.024),
            storage_monthly_cost=self.config.get("storage_monthly_cost", 451.0),
        )

        scenarios = self._create_scenarios(suite)
        aggregate = self._compute_aggregate(scenarios)
        avg_time = aggregate.get("avg_seconds")
        cost_estimate = self._format_cost(metadata.rpu, avg_time)

        original_sql = "-- original SQL placeholder"
        base_sql = "-- converted base SQL placeholder"
        tuned_sql = "-- tuned SQL placeholder"

        for name, sql in [("original.sql", original_sql), ("base.sql", base_sql), ("tuned.sql", tuned_sql)]:
            with open(os.path.join(artifacts["base_dir"], name), "w", encoding="utf-8") as f:
                f.write(sql)

        plan = "EXPLAIN placeholder"
        metrics = {"execution_time_ms": None, "rows": None}
        with open(os.path.join(artifacts["base_dir"], "explain.txt"), "w", encoding="utf-8") as f:
            f.write(plan)
        with open(os.path.join(artifacts["base_dir"], "metrics.json"), "w", encoding="utf-8") as f:
            json.dump(metrics, f)

        ddl_snapshot_path = os.path.join(artifacts["base_dir"], "ddl_snapshot.sql")
        with open(ddl_snapshot_path, "w", encoding="utf-8") as f:
            f.write("-- DDL snapshot placeholder\n")

        evidence_files = [
            "original.sql",
            "base.sql",
            "tuned.sql",
            "explain.txt",
            "metrics.json",
            "ddl_snapshot.sql",
        ]

        result = RunResult(
            run_id=run_id,
            engine=self.engine_name,
            metadata=metadata,
            scenarios=scenarios,
            query_id=f"q-{uuid.uuid4().hex[:12]}",
            session_id=f"s-{uuid.uuid4().hex[:12]}",
            cost_estimate=cost_estimate,
            idempotent=all([s.is_idempotent for s in scenarios]),
            ddl_snapshot_path=ddl_snapshot_path,
            evidence_files=evidence_files,
            tuning=TuningResult(
                suggestions=["placeholder tuning suggestion"],
                before_metrics={"avg_seconds": avg_time, "total_seconds": aggregate.get("total_seconds")},
                after_metrics={"avg_seconds": None, "total_seconds": None},
                notes="Phase 2 placeholder: tune after real execution",
            ),
            aggregate=aggregate,
            explain_summary="Placeholder explain summary across scenarios.",
        )

        with open(os.path.join(artifacts["base_dir"], "result.json"), "w", encoding="utf-8") as f:
            json.dump({"run": result.run_id, "status": result.status}, f)

        from dataclasses import asdict

        return asdict(result)
