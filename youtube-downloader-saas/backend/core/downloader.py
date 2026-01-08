import re
import subprocess
from typing import Dict, Optional, List
from urllib.parse import urlparse

import yt_dlp


class YouTubeDownloader:
    """Secure YouTube video downloader with validation and streaming"""

    def __init__(self):
        self.allowed_domains = {
            "www.youtube.com",
            "youtube.com",
            "youtu.be",
            "m.youtube.com",
            "music.youtube.com",
        }

    def validate_url(self, url: str) -> bool:
        """Validate YouTube URL with security checks"""
        if not url:
            return False

        try:
            parsed = urlparse(url)
            if parsed.netloc not in self.allowed_domains:
                return False

            # Additional YouTube-specific validation
            if parsed.netloc == "youtu.be":
                video_id = parsed.path.strip("/")
            elif parsed.path == "/watch":
                video_id = parsed.query.split("v=")[1].split("&")[0] if "v=" in parsed.query else None
            elif parsed.path.startswith("/embed/") or parsed.path.startswith("/v/"):
                parts = parsed.path.split("/")
                video_id = parts[2] if len(parts) > 2 else None
            else:
                return False

            # Validate video ID format (11 characters)
            return bool(re.match(r"^[a-zA-Z0-9_-]{11}$", video_id or ""))

        except Exception:
            return False

    def sanitize_url(self, url: str) -> str:
        """Sanitize URL to prevent injection attacks"""
        if not url:
            return ""

        # Trim and enforce scheme
        url = url.strip()
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)
        if parsed.netloc in self.allowed_domains:
            safe_path = parsed.path or ""
            safe_query = f"?{parsed.query}" if parsed.query else ""
            return f"{parsed.scheme}://{parsed.netloc}{safe_path}{safe_query}"

        return ""

    def get_video_info(self, url: str) -> Optional[Dict]:
        """Get video information without downloading"""
        if not self.validate_url(url):
            raise ValueError("Invalid YouTube URL")

        sanitized_url = self.sanitize_url(url)

        ydl_opts = {
            "quiet": True,
            "skip_download": True,
            "extract_flat": False,
            "ignoreerrors": False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(sanitized_url, download=False)

                # Sanitize title
                title = info.get("title", "Unknown")
                title = re.sub(r'[<>:"/\\|?*]', '_', title)
                title = re.sub(r"\s+", " ", title).strip()

                return {
                    "title": title,
                    "duration": info.get("duration", 0),
                    "view_count": info.get("view_count", 0),
                    "thumbnail": info.get("thumbnail", ""),
                    "formats": self._filter_formats(info.get("formats", [])),
                    "upload_date": info.get("upload_date", ""),
                    "success": True,
                }
        except Exception as e:
            raise ValueError(f"Failed to get video info: {str(e)}")

    def _filter_formats(self, formats: List[dict]) -> List[dict]:
        """Filter and organize available formats with security"""
        allowed_exts = {"mp4", "webm", "mp3", "m4a", "flv", "3gp"}
        filtered = []

        for fmt in formats:
            if not fmt:
                continue

            ext = fmt.get("ext", "unknown").lower()
            if ext not in allowed_exts:
                continue

            height = fmt.get("height", 0) or 0
            abr = fmt.get("abr", 0) or 0
            has_video = fmt.get("vcodec", "none") != "none"
            has_audio = fmt.get("acodec", "none") != "none"
            fps = fmt.get("fps", 0) or 0

            # Calculate file size
            size = fmt.get("filesize") or fmt.get("filesize_approx") or 0
            size_str = f"{size // 1024 // 1024}MB" if size > 0 else "?MB"

            if has_video and has_audio and height:
                fps_str = f" {fps}fps" if fps > 0 else ""
                quality_text = f"🎬 {height}p{fps_str} - {size_str} ({ext})"
                filtered.append({"quality": quality_text, "format": fmt, "type": "video"})
            elif has_video and not has_audio and height:
                fps_str = f" {fps}fps" if fps > 0 else ""
                quality_text = f"🎥 {height}p{fps_str} (video only) - {size_str} ({ext})"
                filtered.append({"quality": quality_text, "format": fmt, "type": "video_only"})
            elif has_audio and not has_video:
                if abr:
                    quality_text = f"🎵 Audio {int(abr)}kbps - {size_str} ({ext})"
                else:
                    quality_text = f"🎵 Audio - {size_str} ({ext})"
                filtered.append({"quality": quality_text, "format": fmt, "type": "audio"})

        return sorted(filtered, key=lambda x: x["format"].get("height", 0) or x["format"].get("abr", 0), reverse=True)

    def download_stream(self, url: str, format_choice: str, quality: str = "best"):
        """Create streaming download process and return subprocess.Popen"""
        if not self.validate_url(url):
            raise ValueError("Invalid YouTube URL")

        sanitized_url = self.sanitize_url(url)

        # Build yt-dlp command safely
        cmd = ["yt-dlp", sanitized_url, "-o", "-"]

        if format_choice == "mp3":
            cmd = ["yt-dlp", sanitized_url, "-x", "--audio-format", "mp3", "--audio-quality", "0", "-o", "-"]
        elif quality != "best":
            # e.g. quality = '720p' -> 'best[height<=720]'
            height = quality.replace("p", "")
            cmd = ["yt-dlp", sanitized_url, "-f", f"best[height<={height}]", "-o", "-"]

        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, bufsize=8192)

        return process