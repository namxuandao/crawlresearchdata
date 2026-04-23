# TRD AGV3 02 - P0 Code Skeleton (v1.0)

Tag: `AGV3-TECH-P0-SKELETON`

## 1) Scope delivered
This skeleton includes:
- runnable FastAPI server (`/health`, `/api/v1/pipeline/run-full`, run status, cancel)
- orchestrator service with run lifecycle state
- M01 ingestion service placeholder
- event envelope type contracts
- in-memory run store
- SQL starter migration for `pipeline_runs`

## 2) Entry points
- App entry: `src/agv3/main.py`
- App builder: `src/agv3/api/app.py`
- Pipeline routes: `src/agv3/api/routes/pipeline.py`
- Orchestrator: `src/agv3/orchestrator/pipeline_orchestrator.py`
- M01 service: `src/agv3/modules/m01_ingestion/ingestion_service.py`

## 3) Current limitations
- no persistent DB wiring yet
- no queue workers yet
- no real source adapters yet
- M02-M07 are represented in run stages but not executed

## 4) Verification commands
```bash
python -m venv .venv
# activate venv
pip install -e .[dev]
pytest
python -m agv3.main
```

## 5) Next step from this baseline
- connect Redis queue and worker process (Celery)
- replace in-memory run store with PostgreSQL repositories
- implement first real enrichment adapter with Playwright
