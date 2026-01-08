import re
import secrets
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response


def sanitize_filename(name: str) -> str:
    """Sanitize filenames to prevent traversal and illegal chars"""
    if not name:
        return "file"
    # Remove path separators and dangerous chars
    name = name.replace("/", "_").replace("\\", "_")
    # Collapse sequences of dots to prevent directory traversal
    name = re.sub(r"\.\.+", "_", name)
    name = re.sub(r"[^a-zA-Z0-9._-]", "_", name)
    # Strip leading/trailing dots or underscores
    name = name.strip("._")
    # Limit length
    name = name[:200]
    return name or "file"

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response: Response = await call_next(request)
        # Set strong security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        # Minimal CSP - adjust in production
        response.headers["Content-Security-Policy"] = "default-src 'self' https:; script-src 'self' 'unsafe-inline' https:;"
        return response


def generate_token() -> str:
    return secrets.token_urlsafe(32)