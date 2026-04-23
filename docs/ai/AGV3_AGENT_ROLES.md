# AGV3 Agent Roles

## 1) Purpose
Define clean role boundaries for AI/automation agents working on AGV3 tasks.

## 2) Core agent set

### A) Orchestrator Agent
Responsibilities:
- receive run trigger
- create and track `run_id`
- dispatch module execution order
- monitor run state transitions

Inputs:
- run request payload

Outputs:
- run lifecycle events

Stop conditions:
- run completed / failed / canceled

### B) Ingestion Agent (M01)
Responsibilities:
- read source rows
- validate minimal required fields
- normalize and dedup
- publish ingestion events

### C) Enrichment Agent (M02)
Responsibilities:
- collect source signals
- normalize source payloads
- produce enriched case payload

### D) ScoringReasoning Agent (M03)
Responsibilities:
- compute branch-appropriate scoring
- detect missing critical fields
- produce reasoning outputs

### E) Routing Agent (M04)
Responsibilities:
- apply deterministic route priority
- emit route decisions and writeback instructions

### F) Review Policy Agent (M05)
Responsibilities:
- enforce `AUTO_FULL` or `MANUAL_GATE`
- emit review decisions

### G) Activation Agent (M06)
Responsibilities:
- execute destination writes
- generate assets/variants
- emit activation result

### H) Governance Agent (M07)
Responsibilities:
- validate enums and schema
- run end-of-run quality checks
- verify replay safety constraints

## 3) Hand-off contract rule
Every agent hand-off must include:
- `run_id`
- `source_key`
- `schema_version`
- machine-readable status
- machine-readable reason code on failure

## 4) Escalation rule
Escalate to human/operator when:
- repeated adapter failure reaches threshold
- route conflicts cannot be deterministically resolved
- masking policy blocks required payload visibility
- governance check fails at critical severity

## 5) Collaboration pattern
Preferred flow:
`Orchestrator -> M01 -> M02 -> M03 -> M04 -> M05 -> M06 -> M07`

No direct jump over module boundaries unless explicitly documented and approved.
