# TRD AGV3 M05 - Human Review (v1.0)

Tag: `AGV3-TECH-M05`

## 1) Purpose
`M05_Human_Review` controls approval behavior before activation. It supports both strict manual review and auto-pass mode for full automation runs.

## 2) Scope
Included:
- Approval gates on win and potential tabs.
- Loop-back decisions to Tab 2.
- Manual override and comment capture.
- Auto-pass review mode for fully automated runs.

Excluded:
- Route computation.
- Asset generation.

## 3) Input Contract
Consumes `case_routed` from `M04` and run context:
- `run_id`
- `run_mode`: `MANUAL_GATE|AUTO_FULL`

## 4) Review Surfaces
- `TAB_3_DU_AN_WIN_SE_LEN`
  - `Duyet_Len_Camp`
  - `Duyet_Loop_Tab2`
- `TAB_4_S_TIEM_NANG`
  - `Duyet_Len_Camp`
  - `Duyet_Loop_Tab2`

## 5) Decision States
- `APPROVE_CAMP`
- `REJECT_CAMP`
- `LOOP_TAB2`
- `HOLD`

## 6) Run Modes
### 6.1 `MANUAL_GATE`
- Human operator must submit review action.
- No activation without explicit approval.

### 6.2 `AUTO_FULL`
- System auto-creates review event based on policy:
  - default `APPROVE_CAMP` for routed win/potential actions allowed by policy
  - optional `HOLD` if policy detects risk lock
- `reviewer_id = system:auto`
- `review_comment` must include applied policy id.

## 7) Output Contract
Event: `case_reviewed`
```json
{
  "event_id": "uuid",
  "event_type": "case_reviewed",
  "module": "M05",
  "run_id": "run_2026_04_23_001",
  "source_key": "CASE-0001",
  "review_state": "APPROVE_CAMP",
  "reviewer_id": "system:auto",
  "review_comment": "policy:auto_approve_v1",
  "reviewed_at": "timestamp",
  "schema_version": "1.0"
}
```

## 8) Rules
1. `MANUAL_GATE`: activation requires human `APPROVE_CAMP`.
2. `AUTO_FULL`: activation can proceed from system-generated approval.
3. `LOOP_TAB2` must generate a Tab 2 candidate event.
4. Every review action must have reviewer id and timestamp.

## 9) Error Handling
- Invalid review state: reject event.
- Missing reviewer metadata: block write.
- Auto policy conflict: emit `review_policy_error` and set `HOLD`.

## 10) Observability
- `m05_review_actions_total{state}`
- `m05_auto_review_total`
- `m05_manual_review_total`
- `m05_review_latency_ms`

## 11) Acceptance Criteria
1. `AUTO_FULL` run can continue to activation without manual stop.
2. `MANUAL_GATE` run always waits for explicit operator decision.
3. Review decisions are immutable audit records.

