import time
from src.core.redis_client import redis_client

class RateLimiter:
    def __init__(self, threshold: int = 5, window_seconds: int = 60):
        self.threshold = threshold
        self.window_seconds = window_seconds

    async def is_allowed(self, client_key: str):
        current = await redis_client.incr(client_key)

        if current == 1:
            await redis_client.expire(client_key, self.window_seconds)

        return current <= self.threshold