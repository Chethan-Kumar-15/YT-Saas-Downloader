from fastapi import APIRouter, HTTPException, BackgroundTasks, Request
from fastapi.responses import StreamingResponse
import logging

from ..core.downloader import YouTubeDownloader
from ..core.rate_limiter import SimpleMemoryLimiter
from ..core.history_store import history_store

router = APIRouter()
logger = logging.getLogger(__name__)

# For demo purposes use simple in-memory limiter; in production use Redis-based limiter
rate_limiter = SimpleMemoryLimiter(requests=10, window_seconds=60)

downloader = YouTubeDownloader()


@router.post("/download")
async def download_video(request: Request, url: str, format_type: str = "mp4", quality: str = "best", background_tasks: BackgroundTasks = BackgroundTasks()):
    """Download YouTube video with security validation"""

    client_ip = request.client.host if request.client else "unknown"
    if not rate_limiter.is_allowed(client_ip):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    # Validate and sanitize URL
    if not downloader.validate_url(url):
        raise HTTPException(status_code=400, detail="Invalid YouTube URL")

    sanitized_url = downloader.sanitize_url(url)

    allowed_formats = ["mp4", "webm", "mp3"]
    allowed_qualities = ["best", "1080p", "720p", "480p", "360p"]

    if format_type not in allowed_formats:
        raise HTTPException(status_code=400, detail="Invalid format")

    if quality not in allowed_qualities:
        raise HTTPException(status_code=400, detail="Invalid quality")

    try:
        process = downloader.download_stream(sanitized_url, format_type, quality)

        # Mask client IP and record download attempt to history (non-blocking)
        def mask_ip(ip: str) -> str:
            if not ip:
                return "unknown"
            try:
                parts = ip.split('.')
                if len(parts) == 4:
                    parts[-1] = '0'
                    return '.'.join(parts)
            except Exception:
                pass
            return ip

        try:
            history_store.add({
                "url": sanitized_url,
                "format": format_type,
                "quality": quality,
                "client_ip": mask_ip(client_ip),
            })
        except Exception:
            logger.exception("Failed to record history")

        def generate():
            try:
                while True:
                    chunk = process.stdout.read(8192)
                    if not chunk:
                        break
                    yield chunk
            finally:
                process.wait()

        content_type = f"video/{format_type}" if format_type != "mp3" else "audio/mp3"

        background_tasks.add_task(lambda: logger.info(f"Downloaded: {sanitized_url} as {format_type} from {client_ip}"))

        return StreamingResponse(
            generate(),
            media_type=content_type,
            headers={
                "Content-Disposition": f'attachment; filename="video.{format_type}"',
                "Cache-Control": "no-cache",
                "X-Content-Type-Options": "nosniff",
            },
        )

    except Exception as e:
        logger.exception("Download error")
        raise HTTPException(status_code=500, detail="Download failed")