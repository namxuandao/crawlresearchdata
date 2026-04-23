from __future__ import annotations

from typing import cast

from fastapi import APIRouter, HTTPException, Request, status

from agv3.orchestrator.pipeline_orchestrator import PipelineOrchestrator
from agv3.shared.types.pipeline import PipelineRunRequest

router = APIRouter(prefix="/api/v1/pipeline", tags=["pipeline"])


def _get_orchestrator(request: Request) -> PipelineOrchestrator:
    return cast(PipelineOrchestrator, request.app.state.orchestrator)


@router.post("/run-full", status_code=status.HTTP_202_ACCEPTED)
async def run_full(request: Request, payload: PipelineRunRequest) -> dict[str, str | None]:
    orchestrator = _get_orchestrator(request)
    run = await orchestrator.start_run(payload)
    return {
        "run_id": run.run_id,
        "status": run.status,
        "started_at": run.started_at,
        "finished_at": run.finished_at,
    }


@router.get("/runs/{run_id}")
async def get_run(run_id: str, request: Request) -> dict[str, object]:
    orchestrator = _get_orchestrator(request)
    run = orchestrator.get_run(run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="run_not_found")
    return run.model_dump()


@router.post("/runs/{run_id}/cancel")
async def cancel_run(run_id: str, request: Request) -> dict[str, str | None]:
    orchestrator = _get_orchestrator(request)
    run = orchestrator.cancel_run(run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="run_not_found")
    return {
        "run_id": run.run_id,
        "status": run.status,
        "finished_at": run.finished_at,
    }
