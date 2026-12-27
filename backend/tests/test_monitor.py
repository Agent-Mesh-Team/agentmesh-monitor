import os

os.environ["DATABASE_URL"] = "sqlite:///./test-monitor.db"

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_and_request_id():
    response = client.get("/health", headers={"X-Request-ID": "test-request"})
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.headers["X-Request-ID"] == "test-request"


def test_event_ingestion_and_trace():
    created = client.post(
        "/api/v1/events",
        json={"correlation_id": "trace-1", "event_type": "agent.started", "payload": {"agent": "research"}},
    )
    assert created.status_code == 201
    trace = client.get("/api/v1/traces/trace-1")
    assert trace.status_code == 200
    assert trace.json()["events"][0]["event_type"] == "agent.started"


def test_cost_summary():
    created = client.post(
        "/api/v1/costs",
        json={"provider": "local", "model": "test", "input_tokens": 10, "output_tokens": 5, "cost": 0.01},
    )
    assert created.status_code == 201
    summary = client.get("/api/v1/costs")
    assert summary.status_code == 200
    assert summary.json()["input_tokens"] >= 10


def test_evaluation():
    response = client.post(
        "/api/v1/evals",
        json={"correlation_id": "trace-1", "evaluator": "latency", "payload": {"latency_ms": 100, "threshold_ms": 500}},
    )
    assert response.status_code == 201
    assert response.json()["passed"] is True
