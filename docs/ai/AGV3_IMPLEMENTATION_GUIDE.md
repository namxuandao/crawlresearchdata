# AGV3 Implementation Guide

## 1) Objective
Provide implementation guardrails for building AGV3 from business docs to production-grade automation.

## 2) Architecture baseline
- Manual-run orchestration with `run_id`.
- Event-driven module chain:
  - `M01 Ingestion`
  - `M02 Enrichment`
  - `M03 ScoringReasoning`
  - `M04 Routing`
  - `M05 HumanReviewPolicy`
  - `M06 OutputActivation`
  - `M07 GovernanceControl`
- Two business branches:
  - General
  - Forex

## 3) Contract-first implementation
For every module:
1. define input payload schema
2. define output payload schema
3. define failure payload schema
4. enforce schema validation before publish

Mandatory event envelope fields:
- `event_id`
- `event_type`
- `module`
- `run_id`
- `source_key`
- `schema_version`
- `timestamp`

## 4) Run model
Primary trigger:
- `POST /api/v1/pipeline/run-full`

Run options:
- `run_mode`: `AUTO_FULL | MANUAL_GATE`
- `scope`: `FULL | DELTA | KEYS`

Run lifecycle states:
- `queued`
- `running`
- `paused`
- `completed`
- `failed`
- `canceled`

## 5) Branch handling rules
### General branch
Source tabs:
- `TAB_1_RESEARCH_DU_AN_GOC`
- `TAB_2_RESEARCH_NHA_QUANG_CAO_MO`

Core route targets:
- `Research_Field_Thieu`
- `TAB_3_DU_AN_WIN_SE_LEN`
- `TAB_4_S_TIEM_NANG`

### Forex branch
Source tab:
- `research forex`

Core route targets:
- `win forex`
- `forex tiem nang`
- reject/reference

## 6) Reliability standards
- Idempotency key at each write boundary.
- Retry with bounded attempts and DLQ for terminal failure.
- Partial source failure in enrichment must not crash entire run.
- Replay must be safe (no duplicate destination writes).

## 7) Data and schema standards
- Use `BRD_AGV3_01_DATA_DICTIONARY_SHEET_v1.0.md` as sheet schema source.
- Use helper enum domains as controlled values.
- Keep tab-header mapping explicit.

## 8) Testing standards
Minimum test layers:
1. contract tests for events
2. routing determinism tests
3. idempotency tests
4. replay safety tests
5. branch-specific regression tests (General and Forex)

## 9) Delivery checklist
Before closing any implementation task:
- contracts updated
- tests updated and passing
- migration impact reviewed
- runbook note updated
- governance impact reviewed
