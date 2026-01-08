from fastapi import APIRouter, HTTPException
from typing import Optional
from ..core.history_store import history_store

router = APIRouter()


@router.get("/history")
async def get_history(limit: Optional[int] = 50):
    try:
        limit = int(limit)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid limit")
    limit = max(1, min(200, limit))
    return {"items": history_store.list(limit=limit)}
