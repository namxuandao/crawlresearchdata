from __future__ import annotations

from typing import Generic, Literal, TypeVar

from pydantic import BaseModel

TPayload = TypeVar("TPayload", bound=BaseModel)


class EventEnvelope(BaseModel, Generic[TPayload]):
    event_id: str
    event_type: str
    module: str
    run_id: str
    source_key: str
    schema_version: Literal["1.0"] = "1.0"
    timestamp: str
    payload: TPayload


class CaseIngestedPayload(BaseModel):
    source_tab: str
    source_row: int
    case_type: Literal["general", "forex", "missing_field_reingest"]
    fingerprint: str
