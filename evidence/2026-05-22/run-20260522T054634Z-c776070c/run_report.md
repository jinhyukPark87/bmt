# BMT Run Report

- Run ID: run-20260522T054634Z-c776070c
- Engine: redshift
- Suite: 07
- Generated: 2026-05-22T05:46:34.591684Z

## Run Metadata

| 항목 | 값 |
|---|---|
| Suite | `07` |
| Workgroup | `default-wg` |
| RPU | **256** |
| Runs | run2_256RPU, run3_256RPU, run4_256RPU, run5_256RPU, run6_256RPU |
| Result cache | OFF |
| Generated | 2026-05-22T05:46:34.584519Z |
| Source data size | 100.0 TB |
| Actual storage | **18.35 TB** |
| Compute cost | $0.375/RPU-hour |
| Storage monthly cost | **$451.0** |

## Scenario Results

| # | Scenario ID | 설명 | CTAS | run2_256RPU | run3_256RPU | run4_256RPU | run5_256RPU | run6_256RPU | Min(s) | Max(s) | Avg(s) | 결과건수 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | `exercise_power_count` | exercise_power_count | N | 4.753 | 4.742 | 4.681 | 4.774 | 4.663 | n/a | n/a | n/a | n/a |
| S02 | `rolling_power_analysis` | rolling_power_analysis | N | 10.437 | 6.221 | 6.111 | 6.084 | 6.332 | n/a | n/a | n/a | n/a |
| S03 | `steps_stress_correlation` | steps_stress_correlation | N | 27.175 | 26.946 | 27.190 | 27.258 | 27.369 | n/a | n/a | n/a | n/a |

- run total: **38.947** sec
- Estimated compute cost: **$0.3462**

## Query / Session

- Query ID: q-17f2ee8fc6b5
- Session ID: s-21c7ad8fa06f

## Idempotency / Result Equality

| 시나리오 | run2_256RPU | run3_256RPU | run4_256RPU | run5_256RPU | run6_256RPU | 동등 |
|---|---|---|---|---|---|---|
| `exercise_power_count` | 50 | 50 | 50 | 50 | 50 | ✅ |
| `rolling_power_analysis` | 100 | 100 | 100 | 100 | 100 | ✅ |
| `steps_stress_correlation` | 1000 | 1000 | 1000 | 1000 | 1000 | ✅ |

## DDL / Storage Snapshot

- DDL snapshot path: evidence\2026-05-22\run-20260522T054634Z-c776070c\ddl_snapshot.sql
- Storage monthly cost: 451.0

## Execution Evidence

- original.sql
- base.sql
- tuned.sql
- explain.txt
- metrics.json
- ddl_snapshot.sql

## Tuning: Before / After

- Suggestions: placeholder tuning suggestion
- Before metrics: {'avg_seconds': 12.982399999999998, 'total_seconds': 38.947199999999995}
- After metrics: {'avg_seconds': None, 'total_seconds': None}
- Notes: Phase 2 placeholder: tune after real execution

