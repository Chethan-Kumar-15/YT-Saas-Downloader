from fastapi import APIRouter, HTTPException
from ..core.downloader import YouTubeDownloader

router = APIRouter()
downloader = YouTubeDownloader()


@router.post("/validate")
async def validate_url(payload: dict):
    url = payload.get("url") if isinstance(payload, dict) else None
    if not url:
        raise HTTPException(status_code=400, detail="Missing URL")

    if not downloader.validate_url(url):
        raise HTTPException(status_code=400, detail="Invalid YouTube URL")

    info = downloader.get_video_info(url)
    return info