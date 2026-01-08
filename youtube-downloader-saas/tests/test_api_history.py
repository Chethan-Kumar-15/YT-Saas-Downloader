from fastapi.testclient import TestClient
from backend.main import app
from backend.core.history_store import history_store


def test_history_empty():
    # Clear store
    history_store._items = []
    with TestClient(app) as client:
        res = client.get("/api/history")
        assert res.status_code == 200
        data = res.json()
        assert "items" in data
        assert isinstance(data["items"], list)


def test_history_entries():
    history_store._items = []
    history_store.add({"url": "https://youtu.be/dQw4w9WgXcQ", "format": "mp4"})
    with TestClient(app) as client:
        res = client.get("/api/history?limit=10")
        assert res.status_code == 200
        data = res.json()
        assert len(data["items"]) >= 1
        assert data["items"][0]["url"].startswith("https://")
