# TRD AGV3 M07 - Governance and Control (v1.0)

Tag: `AGV3-TECH-M07`

## 1) Purpose
`M07_Governance` enforces data standards, enum controls, auditability, and replay safety across modules M01-M06.

## 2) Scope
Included:
- Controlled enums from helper sheet.
- Cross-module schema versioning.
- Audit trail policy.
- Reprocessing and rollback policy.
- Run-end quality validation.

## 3) Governance Inputs
- `ZZ_HELPER_RESEARCH_SACH` enum domains.
- Module event logs (`M01` to `M06`).
- Review records (human and auto).
- Run metadata (`run_id`, `run_mode`, status).

## 4) Core Policies
### 4.1 Enum policy
Controlled fields must validate against approved values.

### 4.2 Schema policy
- Every payload must include `schema_version`.
- Backward compatibility for one minor version.
- Breaking changes require major version and migration note.

### 4.3 Audit policy
For each transition, store:
- actor (human or system)
- previous value
- new value
- timestamp
- reason code

### 4.4 Idempotency policy
- Replay must not create duplicate destination writes.
- Dedup keys are required per module.

## 5) Operational Controls (Manual-Run First)
Run-level checks executed automatically at pipeline end:
- critical field null rate
- invalid enum rate
- route mismatch rate
- duplicate write detection

Optional ad-hoc checks:
- on-demand quality scan by `run_id`
- on-demand drift report by date range

## 6) Incident Levels
- `SEV-1`: routing corruption or large duplicate writes.
- `SEV-2`: adapter-wide failure or major latency spike.
- `SEV-3`: partial source degradation.

## 7) Output Contract
Event: `governance_check_result`
```json
{
  "event_id": "uuid",
  "event_type": "governance_check_result",
  "module": "M07",
  "run_id": "run_2026_04_23_001",
  "check_scope": "run_end_quality",
  "status": "pass|warn|fail",
  "violations": ["invalid_enum:5", "duplicate_write:2"],
  "checked_at": "timestamp",
  "schema_version": "1.0"
}
```

## 8) Observability
- `m07_enum_violation_total`
- `m07_schema_validation_fail_total`
- `m07_duplicate_write_detected_total`
- `m07_run_quality_status{status}`

## 9) Acceptance Criteria
1. Every run ends with a governance result event.
2. End-to-end trace is available by `source_key` and `run_id`.
3. Replay safety is proven with no duplicate destination writes.
4. Violations are actionable and include explicit counts.

