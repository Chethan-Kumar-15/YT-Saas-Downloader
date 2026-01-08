# YouTube Downloader SaaS

This repository contains a prototype YouTube downloader SaaS project with a FastAPI backend and a Next.js frontend (placeholders).

See `docs/` for API documentation, security considerations, deployment guides, and compliance.

Quick start (backend):

1. Create a virtualenv and install backend requirements

```bash
python -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

2. Run the backend

```bash
# Recommended: run the top-level entrypoint so imports work reliably
uvicorn server:app --reload --host 0.0.0.0 --port 8000
# Or set PYTHONPATH and run the package directly
PYTHONPATH=. uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```
Note: This is a skeleton with secure defaults and streaming-based downloads. Follow `docs/DEPLOYMENT.md` for production steps.