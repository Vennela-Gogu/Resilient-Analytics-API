import json
from src.core.redis_client import redis_client

class CacheService:
    def __init__(self, default_ttl_seconds=300):
        self.default_ttl_seconds = default_ttl_seconds

    async def get_or_set(self, key: str, data_fetch_func, ttl_seconds: int = None):
        cached = await redis_client.get(key)

        if cached:
            return json.loads(cached)

        data = await data_fetch_func()

        await redis_client.setex(
            key,
            ttl_seconds or self.default_ttl_seconds,
            json.dumps(data)
        )

        return data