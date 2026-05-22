import os
from dataclasses import asdict
from datetime import datetime
from typing import Any, Dict, List, Union


class MarkdownReportGenerator:
    def __init__(self):
        pass

    def _format_table(self, headers: List[str], rows: List[List[Any]]) -> str:
        parts = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---" for _ in headers]) + "|"]
        for row in rows:
            parts.append("| " + " | ".join(str(item) for item in row) + " |")
        return "\n".join(parts) + "\n\n"

    def _normalize(self, value: Any) -> Any:
        if value is None:
            return "n/a"
        if isinstance(value, bool):
            return "✅" if value else "❌"
        return value

    def _render_metadata_table(self, metadata: Dict[str, Any]) -> str:
        rows = [
            ["Suite", f"`{metadata.get('suite')}`"],
            ["Workgroup", f"`{metadata.get('workgroup')}`"],
            ["RPU", f"**{metadata.get('rpu')}**"],
            ["Runs", ", ".join(metadata.get('runs', []))],
            ["Result cache", metadata.get('result_cache', 'n/a')],
            ["Generated", metadata.get('generated_at', 'n/a')],
        ]
        if metadata.get('source_data_size_tb') is not None:
            rows.append(["Source data size", f"{metadata['source_data_size_tb']} TB"])
        if metadata.get('storage_size_tb') is not None:
            rows.append(["Actual storage", f"**{metadata['storage_size_tb']} TB**"])
        if metadata.get('compute_unit_cost') is not None:
            rows.append(["Compute cost", f"${metadata['compute_unit_cost']:.3f}/RPU-hour"])
        if metadata.get('storage_monthly_cost') is not None:
            rows.append(["Storage monthly cost", f"**${metadata['storage_monthly_cost']}**"])
        return self._format_table(["항목", "값"], rows)

    def _render_scenario_table(self, metadata: Dict[str, Any], scenarios: List[Dict[str, Any]]) -> str:
        run_names = metadata.get('runs', [])
        headers = ["#", "Scenario ID", "설명", "CTAS"] + run_names + ["Min(s)", "Max(s)", "Avg(s)", "결과건수"]
        rows = []
        for scenario in scenarios:
            execution_values = [run.get('execution_seconds') for run in scenario.get('runs', []) if run.get('execution_seconds') is not None]
            min_seconds = min(execution_values) if execution_values else None
            max_seconds = max(execution_values) if execution_values else None
            avg_seconds = sum(execution_values) / len(execution_values) if execution_values else None
            row = [scenario.get('scenario_id'), f"`{scenario.get('description')}`", scenario.get('description'), "Y" if scenario.get('ctas') else "N"]
            for run in scenario.get('runs', []):
                value = run.get('execution_seconds')
                row.append(f"{value:.3f}" if value is not None else "n/a")
            row.extend([
                f"{min_seconds:.3f}" if min_seconds is not None else "n/a",
                f"{max_seconds:.3f}" if max_seconds is not None else "n/a",
                f"{avg_seconds:.3f}" if avg_seconds is not None else "n/a",
                scenario.get('runs', [])[0].get('row_count', 'n/a') if scenario.get('runs') else 'n/a',
            ])
            rows.append(row)
        return self._format_table(headers, rows)

    def _render_idempotency_table(self, scenarios: List[Dict[str, Any]], run_names: List[str]) -> str:
        headers = ["시나리오"] + run_names + ["동등"]
        rows = []
        for scenario in scenarios:
            counts = [run.get('row_count', 'n/a') for run in scenario.get('runs', [])]
            distinct = len(set(counts)) == 1
            row = [f"`{scenario.get('description')}`"] + counts + ["✅" if distinct else "❌"]
            rows.append(row)
        return self._format_table(headers, rows)

    def _render_evidence_list(self, evidence_files: List[str]) -> str:
        return "\n".join([f"- {fn}" for fn in evidence_files]) + "\n\n"

    def _write_common_header(self, f, run_id: str, engine: str, suite: str):
        f.write(f"# BMT Run Report\n\n")
        f.write(f"- Run ID: {run_id}\n")
        f.write(f"- Engine: {engine}\n")
        f.write(f"- Suite: {suite}\n")
        f.write(f"- Generated: {datetime.utcnow().isoformat()}Z\n\n")

    def generate(self, run_id: str, engine: str, suite: str, result: Union[Dict[str, Any], Any], output_dir: str = "evidence") -> Dict[str, str]:
        date = datetime.utcnow().strftime("%Y-%m-%d")
        base = os.path.join(output_dir, date, run_id)
        os.makedirs(base, exist_ok=True)

        if not isinstance(result, dict):
            result = asdict(result)

        metadata = result.get('metadata', {})
        scenarios = result.get('scenarios', [])
        tuning = result.get('tuning', {})
        aggregate = result.get('aggregate', {})

        run_path = os.path.join(base, "run_report.md")
        with open(run_path, "w", encoding="utf-8") as f:
            self._write_common_header(f, run_id, engine, suite)
            f.write("## Run Metadata\n\n")
            f.write(self._render_metadata_table(metadata))
            f.write("## Scenario Results\n\n")
            f.write(self._render_scenario_table(metadata, scenarios))

            total_seconds = aggregate.get('total_seconds')
            if total_seconds is not None:
                f.write(f"- run total: **{total_seconds:.3f}** sec\n")
            else:
                f.write("- run total: **n/a** sec\n")
            f.write(f"- Estimated compute cost: **{result.get('cost_estimate')}**\n\n")

            f.write("## Query / Session\n\n")
            f.write(f"- Query ID: {result.get('query_id')}\n")
            f.write(f"- Session ID: {result.get('session_id')}\n\n")

            f.write("## Idempotency / Result Equality\n\n")
            f.write(self._render_idempotency_table(scenarios, metadata.get('runs', [])))

            f.write("## DDL / Storage Snapshot\n\n")
            f.write(f"- DDL snapshot path: {result.get('ddl_snapshot_path')}\n")
            f.write(f"- Storage monthly cost: {metadata.get('storage_monthly_cost')}\n\n")

            f.write("## Execution Evidence\n\n")
            f.write(self._render_evidence_list(result.get('evidence_files', [])))

            f.write("## Tuning: Before / After\n\n")
            f.write(f"- Suggestions: {', '.join(tuning.get('suggestions', []))}\n")
            f.write(f"- Before metrics: {tuning.get('before_metrics')}\n")
            f.write(f"- After metrics: {tuning.get('after_metrics')}\n")
            f.write(f"- Notes: {tuning.get('notes', '')}\n\n")

        summary_path = os.path.join(base, "summary.md")
        with open(summary_path, "w", encoding="utf-8") as f:
            f.write(f"# BMT Run Summary\n\n")
            f.write(f"- Run ID: {run_id}\n")
            f.write(f"- Engine: {engine}\n")
            f.write(f"- Suite: {suite}\n")
            f.write(f"- Generated: {datetime.utcnow().isoformat()}Z\n\n")

            f.write("## Executive Summary\n\n")
            f.write(f"- Total scenarios: {len(scenarios)}\n")
            f.write(f"- Total compute cost estimate: **{result.get('cost_estimate')}**\n")
            f.write(f"- Idempotent: {self._normalize(result.get('idempotent'))}\n\n")

            f.write("## Aggregate Metrics\n\n")
            f.write(self._format_table(
                ["항목", "값"],
                [
                    ["Runs", aggregate.get('runs', 'n/a')],
                    ["Total Avg Time (s)", f"{aggregate.get('total_seconds'):.3f}" if aggregate.get('total_seconds') is not None else 'n/a'],
                    ["Min Avg Time (s)", f"{aggregate.get('min_seconds'):.3f}" if aggregate.get('min_seconds') is not None else 'n/a'],
                    ["Max Avg Time (s)", f"{aggregate.get('max_seconds'):.3f}" if aggregate.get('max_seconds') is not None else 'n/a'],
                    ["Avg Time (s)", f"{aggregate.get('avg_seconds'):.3f}" if aggregate.get('avg_seconds') is not None else 'n/a'],
                    ["Compute cost estimate", result.get('cost_estimate')],
                ],
            ))

            f.write("## Explain Summary\n\n")
            f.write(f"{result.get('explain_summary')}\n\n")

        print(f"[report] wrote {run_path} and {summary_path}")
        return {"run_report": run_path, "summary_report": summary_path}
