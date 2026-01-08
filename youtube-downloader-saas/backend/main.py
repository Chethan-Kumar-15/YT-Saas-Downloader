import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import download, validate
from .core.security import SecurityHeadersMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="YouTube Downloader SaaS")

# Basic CORS config for frontend localhost during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security headers middleware
app.add_middleware(SecurityHeadersMiddleware)

app.include_router(download.router, prefix="/api")
app.include_router(validate.router, prefix="/api")
# History endpoint
from .api import history
app.include_router(history.router, prefix="/api")


@app.get("/")
async def root():
    return {"status": "ok", "service": "youtube-downloader-saas"}
