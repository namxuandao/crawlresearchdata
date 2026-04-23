# TRD AGV3 01 - Technical Stack Decision (v1.0)

Tag: `AGV3-TECH-STACK`

## 1) Decision summary
Chosen implementation stack for AGV3:

- Language/runtime: `Python 3.11+`
- API framework: `FastAPI`
- Validation/models: `Pydantic v2`
- App server: `Uvicorn`
- Job orchestration model: `manual-run orchestrator + async workers`
- Queue (phase P1): `Redis + Celery` (recommended)
- Database: `PostgreSQL`
- Migration tool (phase P1): `Alembic`
- Browser automation: `Playwright for Python`
- Testing: `pytest`
- Lint/type checks: `ruff` + `mypy`

## 2) Why this stack fits AGV3
- FastAPI + Pydantic gives strong contract safety for module event envelopes.
- Python fits crawl/research adapters and Playwright workflows naturally.
- Manual-run orchestration aligns with your operation model (trigger then run full flow).
- Redis + Celery supports worker fan-out for M02-M07 without blocking API.
- PostgreSQL fits run lifecycle, case events, governance reports, and replay metadata.

## 3) Playwright usage policy
Use Playwright for:
- Google Transparency dynamic UI extraction
- Similarweb dynamic pages without stable APIs
- rendering-heavy pages where HTTP scraping is insufficient

Prefer direct API access when possible:
- Google Sheets API
- Keyword Planner API where credentials/quota are available

Playwright constraints:
- headless by default
- strict timeout + retry policy
- collect only required extraction fields
- avoid unnecessary sensitive data capture

## 4) Runtime policy
- Build/run with Python tooling only.
- No Docker required for development build/run.
- Docker may be optional later for deployment standardization, not required now.

## 5) Phase roadmap
- P0: API + orchestrator + in-memory run store + contracts
- P1: Redis queue + worker processes + PostgreSQL persistence
- P2: activation assets + review policies
- P3: governance automation + replay hardening

## 6) Non-goals in P0
- Full adapter implementation
- Full queue integration
- Production deployment manifests

## 7) Immediate next implementation tasks
1. Add Celery + Redis integration and worker bootstrap.
2. Add PostgreSQL repository layer (`pipeline_runs`, `case_events`).
3. Implement first real adapter with Playwright (Transparency adapter).
4. Add contract and routing determinism tests.
