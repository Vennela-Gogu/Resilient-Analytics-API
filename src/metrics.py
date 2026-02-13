from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime
from typing import List
from src.services.cache_service import CacheService
from src.core.redis_client import redis_client
from fastapi import Request
from src.services.rate_limit_service import RateLimiter

router = APIRouter()

# In-memory database
metrics_db: List[dict] = []

cache_service = CacheService()
rate_limiter = RateLimiter()

# Request Model
class Metric(BaseModel):
    timestamp: datetime
    value: float
    type: str


@router.post("/metrics", status_code=201)
async def create_metric(metric: Metric, request: Request):

    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"

    allowed = await rate_limiter.is_allowed(key)

    if not allowed:
        raise HTTPException(status_code=429, detail="Too Many Requests")

    metrics_db.append(metric.dict())

    # Invalidate cache
    await redis_client.delete(f"summary:{metric.type}")

    return {"message": "Metric received"}

@router.get("/metrics/summary")
async def get_summary(type: str = Query(...)):
    
    async def compute_summary():
        filtered = [m for m in metrics_db if m["type"] == type]
        if not filtered:
            return {"type": type, "count": 0, "average": 0}

        avg = sum(m["value"] for m in filtered) / len(filtered)
        return {"type": type, "count": len(filtered), "average": avg}

    cache_key = f"summary:{type}"

    return await cache_service.get_or_set(cache_key, compute_summary)