from fastapi.testclient import TestClient

from agv3.api.app import build_app


def test_pipeline_run_full_returns_run_id() -> None:
    app = build_app()
    client = TestClient(app)

    response = client.post(
        "/api/v1/pipeline/run-full",
        json={
            "request_id": "test-run-001",
            "run_mode": "AUTO_FULL",
            "scope": "DELTA",
            "source_filters": ["TAB_1_RESEARCH_DU_AN_GOC"],
            "keys": [],
            "options": {"max_cases": 10, "stop_on_error": False},
        },
    )

    assert response.status_code == 202
    body = response.json()
    assert "run_id" in body
    assert body["status"] in {"completed", "running", "queued"}
