from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from backend.main import app
from backend.core.history_store import history_store


class FakeProcess:
    def __init__(self, chunks):
        self._chunks = chunks
        self.stdout = MagicMock()
        self.stdout.read = MagicMock(side_effect=self._chunks + [b""])

    def wait(self):
        return 0


@patch("backend.api.download.downloader.download_stream")
def test_download_endpoint_records_history(mock_download_stream):
    history_store._items = []

    fake = FakeProcess([b"chunk1", b"chunk2"])
    mock_download_stream.return_value = fake

    with TestClient(app) as client:
        res = client.post(
            "/api/download",
            params={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "format_type": "mp4"},
        )

    # FastAPI will return 200 and Content-Disposition header for download
    assert res.status_code == 200
    assert "Content-Disposition" in res.headers

    # The history should have an entry recorded
    assert len(history_store.list(10)) >= 1
    entry = history_store.list(1)[0]
    assert entry["url"].startswith("https://")
    assert entry["format"] == "mp4"
