# TRD AGV3 00 - Implementation Backlog (v1.0)

Tag: `AGV3-TECH-IMPLEMENTATION`

## 1) Goal
Translate `M01-M07` into an executable engineering backlog for manual-trigger full pipeline execution.

## 2) Operating Mode
Primary mode:
- Manual run only (no default cron scheduler).
- One action starts full process.

Full-run entrypoint:
- `POST /api/v1/pipeline/run-full`

Run modes:
- `AUTO_FULL`: no manual stop; system auto-review policy is applied.
- `MANUAL_GATE`: stop at review gates.

## 3) Target System Shape
Core runtime components:
1. `api-gateway`
2. `pipeline-orchestrator`
3. `sheet-sync-service`
4. `worker-cluster` (M01-M07)
5. `asset-service`
6. `governance-service`

Event topics:
- `agv3.research.ingested`
- `agv3.research.enriched`
- `agv3.research.scored`
- `agv3.research.routed`
- `agv3.research.reviewed`
- `agv3.research.activated`
- `agv3.research.governance`

## 4) Priority Order
| Priority | Scope | Modules | Outcome |
|---|---|---|---|
| P0 | Manual full-run foundation | orchestrator + M01 + core infra | One-click full run starts and tracks run lifecycle |
| P1 | Automated research core | M02 + M03 + M04 | Enrich, score, and route in same run |
| P2 | Review and activation | M05 + M06 | Full run can complete to final outputs |
| P3 | Governance and hardening | M07 | Run-end quality checks and replay safety |

## 5) API Backlog
Base path: `/api/v1`

| ID | Method | Endpoint | Module | Purpose | Priority |
|---|---|---|---|---|---|
| API-000 | POST | `/pipeline/run-full` | Orchestrator | Start end-to-end run | P0 |
| API-001 | GET | `/pipeline/runs/{run_id}` | Orchestrator | Get run status and stage progress | P0 |
| API-002 | POST | `/pipeline/runs/{run_id}/cancel` | Orchestrator | Cancel running pipeline | P0 |
| API-003 | GET | `/cases/{source_key}` | Cross | Fetch latest case snapshot | P0 |
| API-004 | GET | `/cases/{source_key}/timeline` | M07 | Fetch full event history | P3 |
| API-005 | POST | `/ingestion/reingest` | M01 | Re-ingest specific keys | P0 |
| API-006 | POST | `/enrichment/run` | M02 | Re-run enrichment for specific case | P1 |
| API-007 | POST | `/scoring/run` | M03 | Re-run scoring for specific case | P1 |
| API-008 | POST | `/routing/run` | M04 | Re-run routing for specific case | P1 |
| API-009 | POST | `/review/submit` | M05 | Submit manual review decision (manual mode) | P2 |
| API-010 | POST | `/activation/run` | M06 | Re-run activation for approved case | P2 |
| API-011 | GET | `/governance/run-report/{run_id}` | M07 | Run-end quality report | P3 |
| API-012 | POST | `/governance/replay` | M07 | Safe replay by keys or run range | P3 |

Required fields for `API-000`:
```json
{
  "request_id": "uuid",
  "run_mode": "AUTO_FULL|MANUAL_GATE",
  "scope": "FULL|DELTA|KEYS",
  "source_filters": ["TAB_1_RESEARCH_DU_AN_GOC", "TAB_2_RESEARCH_NHA_QUANG_CAO_MO", "research forex"],
  "keys": ["CASE-0001"],
  "options": {
    "max_cases": 1000,
    "stop_on_error": false
  }
}
```

## 6) Worker Backlog
| ID | Worker Name | Module | Input | Output | Concurrency | Retry | Priority |
|---|---|---|---|---|---|---|---|
| WRK-000 | `pipeline-orchestrator-worker` | Cross | `API-000` request | run lifecycle events | 2 | 1 retry + recovery | P0 |
| WRK-001 | `ingestion-worker` | M01 | orchestrator dispatch | `agv3.research.ingested` | 4 | 3 retries + DLQ | P0 |
| WRK-002 | `enrichment-worker` | M02 | `agv3.research.ingested` | `agv3.research.enriched` | 8 | adapter retry + partial continue | P1 |
| WRK-003 | `scoring-worker` | M03 | `agv3.research.enriched` | `agv3.research.scored` | 6 | 2 retries + fallback | P1 |
| WRK-004 | `routing-worker` | M04 | `agv3.research.scored` | `agv3.research.routed` | 6 | 2 retries + quarantine | P1 |
| WRK-005 | `review-worker` | M05 | `agv3.research.routed` + run mode | `agv3.research.reviewed` | 3 | 2 retries | P2 |
| WRK-006 | `activation-worker` | M06 | `agv3.research.reviewed` | `agv3.research.activated` | 4 | 3 retries + partial recovery | P2 |
| WRK-007 | `governance-worker` | M07 | run completion signal + events | `agv3.research.governance` | 2 | 1 retry + alert | P3 |

## 7) Database Schema Backlog
Database: PostgreSQL.

### 7.1 New run lifecycle table
`pipeline_runs`
- `run_id` (text, pk)
- `request_id` (text, unique)
- `run_mode` (text)
- `scope` (text)
- `status` (text: queued|running|paused|completed|failed|canceled)
- `started_at` (timestamptz)
- `finished_at` (timestamptz, nullable)
- `error_summary` (text, nullable)

### 7.2 Core tables
- `cases`
- `case_events`
- `ingestion_fingerprints`
- `adapter_runs`
- `reviews`
- `activations`
- `governance_checks`

Add `run_id` to:
- `case_events`
- `adapter_runs`
- `reviews`
- `activations`
- `governance_checks`

## 8) Module-to-Implementation Mapping
| Module | APIs | Workers | Tables |
|---|---|---|---|
| M01 | API-000, API-005 | WRK-000, WRK-001 | `pipeline_runs`, `cases`, `case_events`, `ingestion_fingerprints` |
| M02 | API-006 | WRK-002 | `adapter_runs`, `case_events` |
| M03 | API-007 | WRK-003 | `case_events` |
| M04 | API-008 | WRK-004 | `cases`, `case_events` |
| M05 | API-009 | WRK-005 | `reviews`, `case_events` |
| M06 | API-010 | WRK-006 | `activations`, `case_events` |
| M07 | API-004, API-011, API-012 | WRK-007 | `governance_checks`, `case_events`, `pipeline_runs` |

## 9) Milestones
| Milestone | Included | Exit Criteria |
|---|---|---|
| MS-1 | P0 | `POST /pipeline/run-full` can execute M01 and track run status |
| MS-2 | P1 | same run continues through M02-M04 with deterministic routing |
| MS-3 | P2 | `AUTO_FULL` run completes through M06 without manual pause |
| MS-4 | P3 | run-end governance report and replay safety available |

## 10) Engineering Tickets
### 10.1 P0
- `AGV3-000`: implement pipeline orchestrator and run state machine.
- `AGV3-001`: project skeleton and shared config.
- `AGV3-002`: event topics and DLQ.
- `AGV3-003`: ingestion worker with dedup.
- `AGV3-004`: `POST /pipeline/run-full`.
- `AGV3-005`: `GET /pipeline/runs/{run_id}`.
- `AGV3-006`: DB migrations for `pipeline_runs`, `cases`, `case_events`, `ingestion_fingerprints`.

### 10.2 P1
- `AGV3-101`: adapter interface and registry.
- `AGV3-102`: transparency adapter.
- `AGV3-103`: similarweb adapter.
- `AGV3-104`: keyword planner adapter.
- `AGV3-105`: enrichment worker contract.
- `AGV3-106`: scoring worker with fallback reasoning.
- `AGV3-107`: routing worker with deterministic priority.

### 10.3 P2
- `AGV3-201`: review worker with `AUTO_FULL` and `MANUAL_GATE` modes.
- `AGV3-202`: manual review API and persistence.
- `AGV3-203`: activation worker with partial recovery.
- `AGV3-204`: DOCX generation pipeline.
- `AGV3-205`: ad variant generator.

### 10.4 P3
- `AGV3-301`: enum validation service.
- `AGV3-302`: run-end governance checks.
- `AGV3-303`: run report endpoint.
- `AGV3-304`: replay engine.
- `AGV3-305`: case timeline endpoint.

## 11) Definition of Done
A ticket is done only if:
1. Code merged with tests.
2. Contract tests pass.
3. Metrics and logs are emitted with `run_id`.
4. Runbook updated.
5. Tested against real sheet snapshot.

## 12) Risks and Mitigations
| Risk | Impact | Mitigation |
|---|---|---|
| Adapter instability | Missing enrichment signals | partial mode + retries + source status |
| Duplicate writes during replay | Data corruption | idempotency keys + write guards |
| Manual gate delays | run paused | support `AUTO_FULL` mode |
| Enum drift | invalid states | run-end governance validation |

## 13) Immediate Build Start
1. Build `API-000`, `WRK-000`, and `pipeline_runs` table first.
2. Connect M01 as first executable stage.
3. Add M02-M04 chain.
4. Add M05 `AUTO_FULL` path to avoid blocking full runs.
5. Add M06 and M07 run-end checks.

