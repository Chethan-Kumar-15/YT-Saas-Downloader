from fastapi.testclient import TestClient
from backend.main import app


def test_validate_endpoint_missing():
    with TestClient(app) as client:
        res = client.post("/api/validate", json={})
        assert res.status_code == 400


def test_validate_endpoint_success():
    with TestClient(app) as client:
        res = client.post("/api/validate", json={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"})
        assert res.status_code == 200
        data = res.json()
        assert "title" in data or data.get("success") is True
