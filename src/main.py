from fastapi import FastAPI
from src.metrics import router as metrics_router
from src.core.redis_client import redis_client
from src.services.external_data_simulator import fetch_risky_external_data
from src.services.circuit_breaker_service import CircuitBreaker

app = FastAPI(title="Analytics API")

@app.get("/health")
async def health_check():
    try:
        await redis_client.ping()
        return {"status": "healthy", "redis": "connected"}
    except Exception:
        return {"status": "unhealthy", "redis": "disconnected"}

# Include Metrics Routes
app.include_router(metrics_router, prefix="/api")


breaker = CircuitBreaker()


@app.get("/api/external-data")
async def get_external():
    try:
        return await breaker.call(fetch_risky_external_data)
    except Exception:
        return {"fallback": "Service unavailable"}
