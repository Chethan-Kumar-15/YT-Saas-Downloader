import re
from urllib.parse import urlparse

ALLOWED_DOMAINS = {
    "www.youtube.com",
    "youtube.com",
    "youtu.be",
    "m.youtube.com",
    "music.youtube.com",
}

VIDEO_ID_RE = re.compile(r"^[a-zA-Z0-9_-]{11}$")


def extract_video_id(url: str) -> str | None:
    """Extract the video ID from common YouTube URL formats."""
    if not url:
        return None

    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    netloc = parsed.netloc.lower()
    path = parsed.path

    if netloc not in ALLOWED_DOMAINS:
        return None

    # youtu.be short link
    if netloc == "youtu.be":
        vid = path.strip("/")
        return vid if VIDEO_ID_RE.match(vid or "") else None

    # standard watch URL
    if path == "/watch":
        q = parsed.query
        if "v=" in q:
            for part in q.split("&"):
                if part.startswith("v="):
                    vid = part.split("=", 1)[1]
                    return vid if VIDEO_ID_RE.match(vid or "") else None
        return None

    # /embed/<id> or /v/<id>
    if path.startswith("/embed/") or path.startswith("/v/"):
        parts = path.split("/")
        if len(parts) >= 3:
            vid = parts[2]
            return vid if VIDEO_ID_RE.match(vid or "") else None

    return None


def validate_youtube_url(url: str) -> bool:
    """Return True if url is a valid youtube URL with a likely video id."""
    vid = extract_video_id(url)
    return vid is not None


def sanitize_url(url: str) -> str:
    """Return a sanitized, scheme-enforced url if valid, else empty string."""
    if not url:
        return ""
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    if parsed.netloc.lower() not in ALLOWED_DOMAINS:
        return ""
    safe_path = parsed.path or ""
    safe_query = f"?{parsed.query}" if parsed.query else ""
    return f"{parsed.scheme}://{parsed.netloc}{safe_path}{safe_query}"
