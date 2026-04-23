# TRD AGV3 M01 - Ingestion (v1.0)

Tag: `AGV3-TECH-M01`

## 1) Purpose
`M01_Ingestion` is the pipeline entry gateway. It reads source rows from Google Sheets, validates minimum fields, normalizes core values, and emits canonical case events.

## 2) Scope
Included:
- Pull rows from:
  - `TAB_1_RESEARCH_DU_AN_GOC`
  - `TAB_2_RESEARCH_NHA_QUANG_CAO_MO`
  - `research forex`
  - `Research_Field_Thieu` (re-ingest only)
- Build stable case identity and dedup fingerprint.
- Emit accepted events to `M02_Enrichment`.
- Emit audit logs for every scanned row.

Excluded:
- External crawling
- AI scoring and routing decisions

## 3) Trigger Model (Manual-Run)
Default mode is manual trigger from orchestrator:
- `POST /api/v1/pipeline/run-full` starts a run.
- M01 executes only inside a run context (`run_id`).

Optional operational mode:
- Scheduler can be added later but is disabled by default.

## 4) Input Contract
### 4.1 Required fields by source
- Tab 1:
  - Required: `Case_ID (A)` and (`Brand Name (C)` or `Link project (F)`).
- Tab 2:
  - Required: `Project_New_ID (A)` and (`Du an moi (G)` or `Link project moi (H)`).
- Forex:
  - Required: `Domain du an (C)` and `Tu khoa brand duy nhat (D)`.
- Missing field re-ingest:
  - Required: `Case_ID (A)`, `Source_Tab (B)`, `Thieu field quan trong? (L)`.

### 4.2 Run scope options
- `FULL`: scan full configured source ranges.
- `DELTA`: scan changed rows since `last_successful_run_at`.
- `KEYS`: scan only provided keys/rows.

### 4.3 Normalization rules
- Trim strings.
- Lowercase domain and host.
- Normalize boolean-like values to `TRUE|FALSE|UNKNOWN`.
- Normalize timestamps to ISO-8601.

## 5) Output Contract
### 5.1 Event: `case_ingested`
```json
{
  "event_id": "uuid",
  "event_type": "case_ingested",
  "module": "M01",
  "run_id": "run_2026_04_23_001",
  "source_tab": "TAB_1_RESEARCH_DU_AN_GOC",
  "source_row": 123,
  "source_key": "CASE-0001",
  "case_type": "general|forex|missing_field_reingest",
  "normalized": {
    "case_id": "CASE-0001",
    "brand_name": "UrbanNaari",
    "project_url": "https://urbannaari.co.in",
    "brand_keyword": "urbannaari",
    "network": "BixGrow"
  },
  "fingerprint": "sha256:...",
  "ingested_at": "2026-04-23T19:50:00+07:00",
  "schema_version": "1.0"
}
```

### 5.2 Audit log
```json
{
  "event_id": "uuid",
  "run_id": "run_2026_04_23_001",
  "status": "accepted|duplicate|invalid|skipped",
  "reason": "ok|missing_required_field|same_fingerprint|parse_error",
  "source_tab": "TAB_1_RESEARCH_DU_AN_GOC",
  "source_row": 123,
  "source_key": "CASE-0001",
  "created_at": "timestamp"
}
```

## 6) Processing Steps
1. Receive `run_id` and run scope from orchestrator.
2. Read rows by source and scope.
3. Validate required fields by source profile.
4. Normalize row values.
5. Build fingerprint and check idempotency store.
6. Publish accepted events to `agv3.research.ingested`.
7. Write ingestion audit logs.

## 7) Error Handling
- Sheet read failure: retry 3 times.
- Queue publish failure: retry 5 times, then DLQ.
- Row parse failure: mark invalid and continue.

## 8) Observability
- `m01_rows_scanned_total`
- `m01_rows_accepted_total`
- `m01_rows_duplicate_total`
- `m01_rows_invalid_total`
- `m01_publish_fail_total`
- `m01_latency_ms`

## 9) Acceptance Criteria
1. Full run trigger starts ingestion without scheduler dependency.
2. Valid rows emit `case_ingested` with `run_id`.
3. Reprocessing same data does not create duplicates.
4. Invalid rows are not published and include explicit reason.

