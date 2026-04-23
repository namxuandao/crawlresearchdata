# TRD AGV3 M02 - Enrichment (v1.0)

Tag: `AGV3-TECH-M02`

## 1) Purpose
`M02_Enrichment` enriches ingested cases with research signals from external and internal sources and writes structured evidence to the canonical enrichment payload.

## 2) Scope
Included:
- Google Transparency extraction.
- Similarweb extraction (core fields + full context summary input).
- Keyword Planner extraction.
- Field Focus extraction for affiliate details.
- Forex extra sources: Google Trends and external validation links.

Excluded:
- Scoring decisions.
- Final routing.

## 3) Input Contract
Consumes `case_ingested` from `M01`.

Required fields:
- `source_tab`
- `source_key`
- `normalized.project_url` or `normalized.brand_keyword`

## 4) Output Contract
Event: `case_enriched`
```json
{
  "event_id": "uuid",
  "event_type": "case_enriched",
  "module": "M02",
  "source_key": "CASE-0001",
  "source_tab": "TAB_1_RESEARCH_DU_AN_GOC",
  "signals": {
    "transparency": {
      "advertiser": "...",
      "link_advertiser": "...",
      "link_ads": ["..."],
      "start_run": "...",
      "last_seen": "...",
      "run_days": 21,
      "pay_status": "UNKNOWN",
      "abnormal_signal": "...",
      "running_geo": ["US"]
    },
    "similarweb": {
      "traffic": 12345,
      "monthly_trend": "...",
      "traffic_28d": "...",
      "traffic_3m": "...",
      "top_geo": ["US", "IN"],
      "bounce_rate": 45.1,
      "avg_visit_duration": "00:02:10",
      "pages_per_visit": 2.3,
      "search_share": 41.3,
      "organic_paid_ratio": "40.5/0.8",
      "top_keyword": "brand",
      "competitors_top10": ["..."],
      "raw_context_blob_ref": "object://..."
    },
    "keyword_planner": {
      "monthly_search_volume": "10-100",
      "three_month_change": "+80%",
      "year_change": "+120%",
      "cpc_low": 0.5,
      "cpc_high": 1.9
    },
    "field_focus": {
      "network": "BixGrow",
      "signup_link": "...",
      "commission": "14%",
      "cookie_days": "30",
      "pay_day_rule": "31-day period",
      "min_payout": "31 USD"
    },
    "forex_extra": {
      "google_trends": "...",
      "external_validation": ["..."]
    }
  },
  "enriched_at": "timestamp",
  "schema_version": "1.0"
}
```

## 5) Processing Steps
1. Build source-specific query plan from input case type.
2. Execute collectors with timeout and retry policy.
3. Normalize numeric/text units.
4. Record per-source confidence and freshness timestamp.
5. Persist raw evidence references for traceability.
6. Publish `case_enriched`.

## 6) Source Adapters
- `transparency_adapter`
- `similarweb_adapter`
- `keyword_planner_adapter`
- `field_focus_adapter`
- `trends_adapter` (forex)
- `external_validation_adapter` (forex)

Each adapter must return:
- `status`: `ok|partial|failed`
- `data`
- `error_code` (if any)
- `collected_at`

## 7) Error Handling
- Adapter timeout: mark source `partial`, continue.
- Adapter hard failure: mark source `failed`, continue.
- If all critical sources fail: emit `case_enrichment_failed`.

## 8) Observability
- `m02_cases_processed_total`
- `m02_source_ok_total{source}`
- `m02_source_failed_total{source}`
- `m02_partial_cases_total`
- `m02_enrichment_latency_ms`

## 9) Acceptance Criteria
1. Case has normalized signals for all reachable sources.
2. Partial source failure does not crash whole case processing.
3. Raw evidence references are stored for audit.
4. Output payload is schema-valid and consumable by `M03`.
