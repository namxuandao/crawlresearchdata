# AGENTS.md

This repository follows a **manual-run first, modular event-driven architecture** for AGV3 automation.

## 0) Purpose

This is the **entrypoint context file** for Codex/AI when working in this repository.

Design goals:
- keep `AGENTS.md` short, global, and decisive
- push details into focused child documents
- keep branch logic explicit (General vs Forex)
- keep enough guardrails for safe implementation and refactoring

## 1) Required reading before planning or editing

Read files in this exact order:

1. `AGENTS.md`
2. `docs/ai/AGV3_IMPLEMENTATION_GUIDE.md`
3. `docs/architecture/AGV3_REPO_MAP.md`
4. `docs/02_TECHNICAL/TRD_AGV3_00_IMPLEMENTATION_BACKLOG_v1.0.md`
5. `docs/01_BUSINESS/BRD_AGV3_02_MAPPING_ROUTING_MATRIX_v1.0.md`
6. `docs/01_BUSINESS/BRD_AGV3_01_DATA_DICTIONARY_SHEET_v1.0.md`

Read this file **only when the feature has sensitive fields or response masking needs**:
- `docs/ai/AGV3_RESPONSE_MASKING_RULES.md`

Read this file when task decomposition or role split is needed:
- `docs/ai/AGV3_AGENT_ROLES.md`

## 2) Rule precedence

General rule precedence:
1. `AGENTS.md`
2. `docs/ai/AGV3_IMPLEMENTATION_GUIDE.md`
3. `docs/architecture/AGV3_REPO_MAP.md`
4. `docs/ai/AGV3_RESPONSE_MASKING_RULES.md`
5. `docs/02_TECHNICAL/TRD_AGV3_M01..M07_*.md`
6. direct feature request / ticket context

### Special rule for schema facts
For any Google Sheet tab/column fact, `docs/01_BUSINESS/BRD_AGV3_01_DATA_DICTIONARY_SHEET_v1.0.md` is the **sheet schema source of truth** for:
- tab names
- column names
- routing-relevant columns
- helper enum domains
- mapping assumptions

If old notes conflict with this dictionary, prefer the dictionary.

## 3) Project context

- Project: `AGV3 Research Automation`
- Business branches:
  - `General Research` (Tab 1 / Tab 2 / Missing Field / Tab 3 / Tab 4)
  - `Forex Research` (`research forex` -> `win forex` or `forex tiem nang`)
- Module chain: `M01 -> M02 -> M03 -> M04 -> M05 -> M06 -> M07`
- Operating mode: **manual run first** (no default scheduler)
- Run modes:
  - `AUTO_FULL`: full pipeline without manual stop
  - `MANUAL_GATE`: stop at review gates

## 4) Critical directives

### 4.1 Architecture
- Keep M01-M07 boundaries intact.
- Keep General and Forex branch logic separated by rule, not mixed ad-hoc.
- Keep event contracts explicit (`event_id`, `run_id`, `source_key`, `schema_version`).
- Keep idempotency at every write boundary.

### 4.2 Dependency direction
- Business docs -> Technical contracts -> Implementation backlog -> Code.
- `M01` can only publish to `M02` inputs.
- Downstream modules must not bypass upstream contracts.

### 4.3 Forbidden dependencies / anti-patterns
- Do not hardcode mixed branch rules in one opaque conditional block.
- Do not write directly to destination tabs from random modules.
- Do not skip `M07` run-end governance checks.
- Do not use unstable keys for dedup or replay.
- Do not log raw sensitive payloads.

### 4.4 Responsibility boundaries
- `M01`: ingestion, normalization, dedup event creation.
- `M02`: source enrichment only.
- `M03`: scoring and reasoning only.
- `M04`: deterministic routing only.
- `M05`: review policy (manual or auto mode).
- `M06`: output activation and asset generation.
- `M07`: governance, validation, replay safety.

### 4.5 Response / exception / mapping / logging
- Every module output must include `run_id` and `schema_version`.
- Every failure path must produce machine-readable `reason`.
- Keep structured logs only; avoid free-text-only operational logs.
- Never print raw emails, payout details, or contact PII in plain logs.

### 4.6 Query / command rules
- Query endpoints must not mutate state.
- Commands must be idempotent when retried.
- Re-run endpoints must preserve audit trail.

### 4.7 Data access rules
- Prefer header-based column mapping, not brittle hardcoded index only.
- Validate required fields by source tab profile.
- Treat helper enums as controlled domains.

## 5) Mandatory workflow before code change

Before editing code, Codex must:
1. summarize loaded guidance
2. state branch scope (`general`, `forex`, or `both`)
3. list tabs/columns/contracts affected
4. identify existing logic to reuse
5. define test and verification path
6. only then apply changes

## 6) Delivery rules

- keep scope small and task-focused
- prefer correctness and traceability over aggressive refactor
- avoid unrelated changes
- if moving files:
  - create target file first
  - update imports/usages
  - remove old file only when safe
- no destructive data updates without explicit approval

## 7) What to read for each task

### Standard pipeline task
- `AGENTS.md`
- `AGV3_IMPLEMENTATION_GUIDE.md`
- `AGV3_REPO_MAP.md`
- implementation backlog
- relevant module TRD(s)

### Sensitive response / masking task
Additionally read:
- `AGV3_RESPONSE_MASKING_RULES.md`

### General branch task
Additionally read:
- business overview + routing matrix
- module TRDs: `M03`, `M04`, `M05`, `M06`

### Forex branch task
Additionally read:
- forex sections in business overview
- module TRDs: `M03`, `M04`, `M06`

## 8) Expected output from Codex

Codex should clearly report:
- guidance read
- branch scope
- contracts/tabs changed
- old logic reused
- file change list
- verification commands and results
- residual risks / follow-ups

## 9) Short reminder

Default AGV3 execution pattern:

```text
manual trigger -> M01 -> M02 -> M03 -> M04 -> (M05) -> M06 -> M07
```

Always keep:
- deterministic routing
- idempotent writes
- run-level traceability
- branch separation clarity
