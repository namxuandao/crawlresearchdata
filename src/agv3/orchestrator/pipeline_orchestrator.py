from __future__ import annotations

from datetime import datetime, timezone
from random import randint

from agv3.modules.m01_ingestion.ingestion_service import M01IngestionService
from agv3.shared.store.run_store import RunStore
from agv3.shared.types.pipeline import PipelineRunRecord, PipelineRunRequest, PipelineStage


class PipelineOrchestrator:
    def __init__(self, run_store: RunStore, m01_service: M01IngestionService) -> None:
        self._run_store = run_store
        self._m01_service = m01_service

    async def start_run(self, request: PipelineRunRequest) -> PipelineRunRecord:
        run_id = f"run_{int(datetime.now(timezone.utc).timestamp() * 1000)}_{randint(100, 999)}"
        started_at = datetime.now(timezone.utc).isoformat()

        initial = PipelineRunRecord(
            run_id=run_id,
            request_id=request.request_id,
            run_mode=request.run_mode,
            scope=request.scope,
            status="queued",
            source_filters=request.source_filters,
            keys=request.keys,
            options=request.options,
            started_at=started_at,
            finished_at=None,
            error_summary=None,
            stages=[
                PipelineStage(module="M01", status="pending"),
                PipelineStage(module="M02", status="pending"),
                PipelineStage(module="M03", status="pending"),
                PipelineStage(module="M04", status="pending"),
                PipelineStage(module="M05", status="pending"),
                PipelineStage(module="M06", status="pending"),
                PipelineStage(module="M07", status="pending"),
            ],
        )

        run = self._run_store.create(initial)

        self._run_store.update(
            run.run_id,
            lambda current: current.model_copy(
                update={
                    "status": "running",
                    "stages": [
                        stage.model_copy(update={"status": "running"}) if stage.module == "M01" else stage
                        for stage in current.stages
                    ],
                }
            ),
        )

        try:
            result = await self._m01_service.execute(run)

            self._run_store.update(
                run.run_id,
                lambda current: current.model_copy(
                    update={
                        "status": "completed",
                        "finished_at": datetime.now(timezone.utc).isoformat(),
                        "stages": [
                            stage.model_copy(
                                update={
                                    "status": "done",
                                    "note": f"accepted_rows={result.accepted_rows}",
                                }
                            )
                            if stage.module == "M01"
                            else stage.model_copy(
                                update={
                                    "status": "skipped",
                                    "note": "P0 skeleton: not implemented yet",
                                }
                            )
                            for stage in current.stages
                        ],
                    }
                ),
            )
        except Exception as exc:  # noqa: BLE001
            message = str(exc)
            self._run_store.update(
                run.run_id,
                lambda current: current.model_copy(
                    update={
                        "status": "failed",
                        "finished_at": datetime.now(timezone.utc).isoformat(),
                        "error_summary": message,
                        "stages": [
                            stage.model_copy(update={"status": "failed", "note": message})
                            if stage.module == "M01" and stage.status == "running"
                            else stage
                            for stage in current.stages
                        ],
                    }
                ),
            )

        final = self._run_store.get(run.run_id)
        if final is None:
            raise RuntimeError("run_not_found_after_create")
        return final

    def get_run(self, run_id: str) -> PipelineRunRecord | None:
        return self._run_store.get(run_id)

    def cancel_run(self, run_id: str) -> PipelineRunRecord | None:
        return self._run_store.update(
            run_id,
            lambda current: current
            if current.status in {"completed", "failed", "canceled"}
            else current.model_copy(
                update={
                    "status": "canceled",
                    "finished_at": datetime.now(timezone.utc).isoformat(),
                }
            ),
        )
