import time
import asyncio
from typing import Dict

import redis.asyncio as aioredis
from fastapi import HTTPException


class RateLimiter:
    """Redis-backed sliding window rate limiter"""

    def __init__(self, redis_url: str = "redis://localhost:6379", requests: int = 10, window_seconds: int = 60):
        self.redis_url = redis_url
        self.requests = requests
        self.window = window_seconds
        self._redis = None

    async def _get_redis(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(self.redis_url, encoding="utf-8", decode_responses=True)
        return self._redis

    async def is_allowed(self, key: str) -> bool:
        r = await self._get_redis()
        now = int(time.time())
        window_start = now - self.window

        # Use sorted set to track timestamps per key
        member = str(now)
        await r.zadd(key, {member: now})
        await r.zremrangebyscore(key, 0, window_start)
        count = await r.zcard(key)
        await r.expire(key, self.window + 10)
        return count <= self.requests


# Simple synchronous wrapper for cases where async isn't used
class SimpleMemoryLimiter:
    def __init__(self, requests: int = 10, window_seconds: int = 60):
        self.requests = requests
        self.window = window_seconds
        self.storage: Dict[str, list] = {}

    def is_allowed(self, key: str) -> bool:
        now = int(time.time())
        window_start = now - self.window
        timestamps = self.storage.get(key, [])
        # Filter
        timestamps = [t for t in timestamps if t > window_start]
        timestamps.append(now)
        self.storage[key] = timestamps
        return len(timestamps) <= self.requests
