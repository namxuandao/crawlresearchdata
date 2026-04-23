from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

RunMode = Literal["AUTO_FULL", "MANUAL_GATE"]
RunScope = Literal["FULL", "DELTA", "KEYS"]
RunStatus = Literal["queued", "running", "paused", "completed", "failed", "canceled"]
StageStatus = Literal["pending", "running", "done", "failed", "skipped"]
ModuleName = Literal["M01", "M02", "M03", "M04", "M05", "M06", "M07"]


class RunOptions(BaseModel):
    max_cases: int = 1000
    stop_on_error: bool = False


class PipelineRunRequest(BaseModel):
    request_id: str
    run_mode: RunMode = "AUTO_FULL"
    scope: RunScope = "DELTA"
    source_filters: list[str] = Field(
        default_factory=lambda: [
            "TAB_1_RESEARCH_DU_AN_GOC",
            "TAB_2_RESEARCH_NHA_QUANG_CAO_MO",
            "research forex",
        ]
    )
    keys: list[str] = Field(default_factory=list)
    options: RunOptions = Field(default_factory=RunOptions)


class PipelineStage(BaseModel):
    module: ModuleName
    status: StageStatus
    note: str | None = None


class PipelineRunRecord(BaseModel):
    run_id: str
    request_id: str
    run_mode: RunMode
    scope: RunScope
    status: RunStatus
    source_filters: list[str]
    keys: list[str]
    options: RunOptions
    started_at: str
    finished_at: str | None
    error_summary: str | None
    stages: list[PipelineStage]
