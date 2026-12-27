import pytest
from fastapi.testclient import TestClient
from app.api import app


client = TestClient(app)


def test_health_endpoint():
    """GET /health returns 200 with JSON status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data == {"status": "ok"}


def test_txguard_status_endpoint():
    """GET /txguard/status returns 200 with status info."""
    response = client.get("/txguard/status")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "TxGuard"
    assert data["status"] == "operational"
    assert "description" in data
