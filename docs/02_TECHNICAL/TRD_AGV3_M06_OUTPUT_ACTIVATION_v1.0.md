# TRD AGV3 M06 - Output Activation (v1.0)

Tag: `AGV3-TECH-M06`

## 1) Purpose
`M06_Output_Activation` executes post-approval actions: writes finalized data to destination tabs, generates campaign assets, and produces ad variants.

## 2) Scope
Included:
- Writeback to destination tabs for general and forex flows.
- Campaign DOCX generation.
- Ad variant generation (5 variants baseline).
- Timestamp and status updates.

Excluded:
- Manual review logic.
- Governance policy definition.

## 3) Input Contract
Consumes:
- `case_reviewed` from `M05` (approved or loop).
- route metadata from `M04`.
- scored reasoning payload from `M03`.

## 4) Activation Paths
### 4.1 General
- Approved win -> finalize in `TAB_3_DU_AN_WIN_SE_LEN` and optional operational handoff.
- Approved potential -> keep in `TAB_4_S_TIEM_NANG` with updated plan.
- Loop to Tab 2 -> create new tracking candidate row.

### 4.2 Forex
- `win forex`: create/update campaign doc, compliance notes, 5 ad variants.
- `forex tiem nang`: create preparatory campaign doc and 5 ad variants for timing readiness.

## 5) Output Contract
Event: `case_activated`
```json
{
  "event_id": "uuid",
  "event_type": "case_activated",
  "module": "M06",
  "source_key": "CASE-0001",
  "activation_result": "success|partial|failed",
  "writes": [
    {
      "tab": "TAB_3_DU_AN_WIN_SE_LEN",
      "row": 45,
      "updated_columns": ["Li Do Win", "Updated_At"]
    }
  ],
  "assets": {
    "campaign_docx_url": "https://...",
    "ad_variants": ["...", "...", "...", "...", "..."]
  },
  "activated_at": "timestamp",
  "schema_version": "1.0"
}
```

## 6) Asset Rules
- Minimum 5 ad variants.
- Variants must differ by angle (trust, official, platform, review, app).
- Respect financial/forex compliance constraints from risk notes.

## 7) Error Handling
- Sheet write partial failure: retry failed cells only.
- Asset generation failure: mark partial, do not lose tab write result.
- DOCX upload failure: retry 3 times, then flag manual action required.

## 8) Observability
- `m06_activation_success_total`
- `m06_activation_partial_total`
- `m06_activation_failed_total`
- `m06_asset_generation_latency_ms`
- `m06_sheet_write_latency_ms`

## 9) Acceptance Criteria
1. Approved cases are written to correct destination tabs.
2. Asset links are persisted and traceable.
3. Partial failures are explicit and recoverable without duplicate writes.
