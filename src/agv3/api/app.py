from __future__ import annotations

from fastapi import FastAPI

from agv3.config.env import settings
from agv3.modules.m01_ingestion.ingestion_service import M01IngestionService
from agv3.orchestrator.pipeline_orchestrator import PipelineOrchestrator
from agv3.shared.store.run_store import RunStore

from .routes.pipeline import router as pipeline_router


def build_app() -> FastAPI:
    app = FastAPI(title="AGV3 Automation", version="0.1.0")

    run_store = RunStore()
    m01_service = M01IngestionService()
    orchestrator = PipelineOrchestrator(run_store=run_store, m01_service=m01_service)
    app.state.orchestrator = orchestrator

    @app.get("/health")
    async def health() -> dict[str, bool]:
        return {"ok": True}

    app.include_router(pipeline_router)

    return app
