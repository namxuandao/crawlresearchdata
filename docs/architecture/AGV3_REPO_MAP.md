# AGV3 Repository Map

## 1) Current structure

```text
.
|-- AGENTS.md
|-- workflow_mota.txt
|-- sheet.xlsx
|-- docs/
|   |-- 00_INDEX/
|   |-- 01_BUSINESS/
|   |-- 02_TECHNICAL/
|   |-- ai/
|   |-- architecture/
```

## 2) Documentation map
- `docs/01_BUSINESS/*`
  - business understanding and sheet mapping
- `docs/02_TECHNICAL/*`
  - module contracts and implementation backlog
- `docs/ai/*`
  - AI/Codex execution guidance
- `docs/architecture/*`
  - repo and architecture navigation

## 3) Target implementation map (recommended)

```text
src/
|-- api/
|-- orchestrator/
|-- modules/
|   |-- m01_ingestion/
|   |-- m02_enrichment/
|   |-- m03_scoring_reasoning/
|   |-- m04_routing/
|   |-- m05_human_review/
|   |-- m06_output_activation/
|   |-- m07_governance/
|-- adapters/
|   |-- sheets/
|   |-- transparency/
|   |-- similarweb/
|   |-- keyword_planner/
|   |-- trends/
|-- shared/
|   |-- contracts/
|   |-- logging/
|   |-- idempotency/
|-- tests/
```

## 4) Source-of-truth map
- Sheet schema source of truth:
  - `docs/01_BUSINESS/BRD_AGV3_01_DATA_DICTIONARY_SHEET_v1.0.md`
- Routing and mapping source of truth:
  - `docs/01_BUSINESS/BRD_AGV3_02_MAPPING_ROUTING_MATRIX_v1.0.md`
- Technical execution source of truth:
  - `docs/02_TECHNICAL/TRD_AGV3_00_IMPLEMENTATION_BACKLOG_v1.0.md`

## 5) Navigation rules
- Start at `AGENTS.md`.
- Read implementation guide before editing contracts.
- Read business mapping docs before changing tab routes.
- Keep module docs and code changes in sync.
