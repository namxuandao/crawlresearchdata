# TRD AGV3 M04 - Routing (v1.0)

Tag: `AGV3-TECH-M04`

## 1) Purpose
`M04_Routing` converts score and completeness outputs into deterministic next-tab actions and writeback instructions.

## 2) Scope
Included:
- General flow routing decisions.
- Forex flow routing decisions.
- Route priority and conflict resolution.
- Route action payload for sheet writer.

Excluded:
- Human approval actions.
- Campaign asset generation.

## 3) Input Contract
Consumes `case_scored` from `M03`.

## 4) Output Contract
Event: `case_routed`
```json
{
  "event_id": "uuid",
  "event_type": "case_routed",
  "module": "M04",
  "source_key": "CASE-0001",
  "source_tab": "TAB_1_RESEARCH_DU_AN_GOC",
  "route": {
    "next_tab": "Research_Field_Thieu",
    "secondary_tab": "TAB_4_S_TIEM_NANG",
    "route_reason": "missing_critical_fields",
    "priority": 1
  },
  "writeback": {
    "update_source_columns": {
      "Thieu field quan trong?": "TRUE",
      "Next_Tab": "Research_Field_Thieu + Tab 4",
      "Marker noi bo Chuot": "Tiem nang"
    }
  },
  "routed_at": "timestamp",
  "schema_version": "1.0"
}
```

## 5) Routing Rules
### 5.1 Priority order (general)
1. Missing critical field -> `Research_Field_Thieu`.
2. Win condition met -> `TAB_3_DU_AN_WIN_SE_LEN`.
3. Potential condition met -> `TAB_4_S_TIEM_NANG`.
4. Else -> reject/archive.

### 5.2 Dual route rule
If case is potential but missing critical field:
- Primary: `Research_Field_Thieu`
- Secondary marker: `TAB_4_S_TIEM_NANG`
- Source `Next_Tab` text: `Research_Field_Thieu + Tab 4`

### 5.3 Forex routing
- score `>=80` -> `win forex`
- `50-79` -> `forex tiem nang`
- `<50` -> reject/reference

## 6) Conflict Resolution
- If multiple rule matches exist, apply lowest numeric priority.
- Every routed case must include `route_reason` from controlled enum.

## 7) Error Handling
- Missing score payload: emit `routing_error` and stop writeback.
- Unknown workflow type: send to quarantine queue.

## 8) Observability
- `m04_cases_routed_total{next_tab}`
- `m04_dual_route_total`
- `m04_routing_error_total`
- `m04_latency_ms`

## 9) Acceptance Criteria
1. Same input always produces same route.
2. Route reason is explicit and auditable.
3. Dual route is represented consistently in source columns.
4. Forex thresholds are strictly enforced.
