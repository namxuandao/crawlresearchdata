# TRD AGV3 M03 - Scoring and Reasoning (v1.0)

Tag: `AGV3-TECH-M03`

## 1) Purpose
`M03_Scoring_Reasoning` converts enriched signals into machine-readable scores and human-readable reasoning text.

## 2) Scope
Included:
- General workflow qualitative reasoning.
- Forex weighted scoring.
- Missing field detection and completeness classification.
- Decision evidence generation for routing.

Excluded:
- Final route write-back and tab transitions.

## 3) Input Contract
Consumes `case_enriched` from `M02`.

## 4) Output Contract
Event: `case_scored`
```json
{
  "event_id": "uuid",
  "event_type": "case_scored",
  "module": "M03",
  "source_key": "CASE-0001",
  "workflow_type": "general|forex",
  "completeness": {
    "missing_critical": true,
    "missing_fields": ["pay_day_rule", "min_payout"]
  },
  "scores": {
    "general_strength": 72,
    "risk": 35,
    "forex_weighted": 0
  },
  "forex_weights": {
    "keyword_planner": 0.45,
    "similarweb": 0.45,
    "other_sources": 0.10
  },
  "reasoning": {
    "overview": "...",
    "win_reason": "...",
    "potential_reason": "...",
    "risk_notes": ["..."]
  },
  "recommended_route": "TAB_4_S_TIEM_NANG",
  "scored_at": "timestamp",
  "schema_version": "1.0"
}
```

## 5) Scoring Logic
### 5.1 General workflow
- Build `general_strength` from:
  - advertiser continuity
  - traffic quality and trend
  - keyword demand and CPC
  - compliance confidence
- Build `risk` from:
  - abnormal run patterns
  - low confidence or contradictory signals
  - missing critical affiliate payout details

### 5.2 Forex workflow
Weighted score:
- `keyword_planner_score * 0.45`
- `similarweb_score * 0.45`
- `other_sources_score * 0.10`

Route bands:
- `80-100`: win forex
- `50-79`: forex potential
- `<50`: no-go

## 6) Missing Critical Field Rules
Critical fields include:
- Commission
- Cookie days
- Pay day/payout period
- Minimum payout

If missing critical fields:
- set `completeness.missing_critical = true`
- include explicit `missing_fields`
- force recommendation to missing-field flow for general pipeline.

## 7) Error Handling
- Invalid numeric parsing: use null + add risk note.
- Contradictory source signals: lower confidence, increase risk.
- Reasoning generation timeout: fallback template reason.

## 8) Observability
- `m03_cases_scored_total`
- `m03_missing_critical_total`
- `m03_forex_band_count{band}`
- `m03_reasoning_fallback_total`
- `m03_latency_ms`

## 9) Acceptance Criteria
1. Every scored case has explicit completeness status.
2. Forex score always maps to a defined band.
3. Reasoning text is present even when fallback path is used.
4. Output contains enough evidence for deterministic routing in `M04`.
