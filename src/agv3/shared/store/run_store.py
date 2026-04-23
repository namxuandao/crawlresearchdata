from __future__ import annotations

from threading import Lock
from typing import Callable

from agv3.shared.types.pipeline import PipelineRunRecord


class RunStore:
    def __init__(self) -> None:
        self._runs: dict[str, PipelineRunRecord] = {}
        self._request_index: dict[str, str] = {}
        self._lock = Lock()

    def create(self, run: PipelineRunRecord) -> PipelineRunRecord:
        with self._lock:
            existing_run_id = self._request_index.get(run.request_id)
            if existing_run_id is not None:
                existing = self._runs.get(existing_run_id)
                if existing is not None:
                    return existing

            self._runs[run.run_id] = run
            self._request_index[run.request_id] = run.run_id
            return run

    def get(self, run_id: str) -> PipelineRunRecord | None:
        with self._lock:
            return self._runs.get(run_id)

    def update(
        self, run_id: str, updater: Callable[[PipelineRunRecord], PipelineRunRecord]
    ) -> PipelineRunRecord | None:
        with self._lock:
            current = self._runs.get(run_id)
            if current is None:
                return None
            updated = updater(current)
            self._runs[run_id] = updated
            return updated
