# AGV3 Code Skeleton (Python P0)

Python-native AGV3 skeleton for manual-run automation (`M01 -> ... -> M07`) with branch-aware execution (General / Forex).

## Quick start (no Docker)

1. Create venv
```bash
python -m venv .venv
```
2. Activate venv (PowerShell)
```powershell
.\.venv\Scripts\Activate.ps1
```
3. Install dependencies
```bash
pip install -e .[dev,ui]
```

## Run modes

### API only
```bash
python -m agv3.main
```

### API + UI (manual trigger console)
```powershell
.\scripts\start_tool.ps1
```

UI default URL: `http://127.0.0.1:8501`

## API example

Trigger full run:
```bash
curl -X POST http://localhost:3000/api/v1/pipeline/run-full ^
  -H "Content-Type: application/json" ^
  -d "{\"request_id\":\"run-demo-001\",\"run_mode\":\"AUTO_FULL\",\"scope\":\"DELTA\",\"source_filters\":[\"TAB_1_RESEARCH_DU_AN_GOC\",\"TAB_2_RESEARCH_NHA_QUANG_CAO_MO\",\"research forex\"],\"keys\":[],\"options\":{\"max_cases\":1000,\"stop_on_error\":false}}"
```

Get run status:
```bash
curl http://localhost:3000/api/v1/pipeline/runs/<run_id>
```

## Build executable

```powershell
.\scripts\build_exe.ps1
```

Output directory: `dist-exe`
- `agv3-api.exe`: API runtime
- `agv3-ui.exe`: UI runtime

## Implemented in P0
- FastAPI endpoints for `run-full` and `run-status`
- In-memory run store and orchestrator skeleton
- M01 ingestion placeholder
- Streamlit manual-run dashboard
- PyInstaller build scripts

## Pending modules
- Real adapters: Google Sheets, external enrichment sources
- M02-M07 production logic
- PostgreSQL persistence and Redis queue
- Playwright crawler workers for dynamic source extraction
