from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from agv3.shared.types.events import CaseIngestedPayload, EventEnvelope
from agv3.shared.types.pipeline import PipelineRunRecord


class M01IngestionResult:
    def __init__(
        self,
        emitted_events: list[EventEnvelope[CaseIngestedPayload]],
        scanned_rows: int,
        accepted_rows: int,
    ) -> None:
        self.emitted_events = emitted_events
        self.scanned_rows = scanned_rows
        self.accepted_rows = accepted_rows


class M01IngestionService:
    async def execute(self, run: PipelineRunRecord) -> M01IngestionResult:
        now = datetime.now(timezone.utc).isoformat()

        event = EventEnvelope[CaseIngestedPayload](
            event_id=str(uuid4()),
            event_type="case_ingested",
            module="M01",
            run_id=run.run_id,
            source_key=run.keys[0] if run.keys else "placeholder-key",
            timestamp=now,
            payload=CaseIngestedPayload(
                source_tab=run.source_filters[0] if run.source_filters else "TAB_1_RESEARCH_DU_AN_GOC",
                source_row=0,
                case_type="general",
                fingerprint=f"placeholder-{run.run_id}",
            ),
        )

        return M01IngestionResult(
            emitted_events=[event],
            scanned_rows=1,
            accepted_rows=1,
        )
