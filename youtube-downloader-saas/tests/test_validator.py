import pytest
from backend.core.validator import extract_video_id, validate_youtube_url, sanitize_url


def test_extract_video_id_watch():
    assert extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"


def test_extract_video_id_short():
    assert extract_video_id("https://youtu.be/dQw4w9WgXcQ") == "dQw4w9WgXcQ"


def test_extract_video_id_embed():
    assert extract_video_id("https://www.youtube.com/embed/dQw4w9WgXcQ") == "dQw4w9WgXcQ"


def test_invalid_urls():
    assert extract_video_id("https://example.com/watch?v=abc") is None
    assert validate_youtube_url("javascript:alert('xss')") is False


def test_sanitize_url():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&foo=bar"
    safe = sanitize_url(url)
    assert "javascript:" not in safe
    assert safe.startswith("https://")
