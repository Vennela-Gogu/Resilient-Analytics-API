import pytest
from src.services import rate_limit_service


# Fake Redis
class FakeRedis:
    def __init__(self):
        self.storage = {}

    async def incr(self, key):
        self.storage[key] = self.storage.get(key, 0) + 1
        return self.storage[key]

    async def expire(self, key, seconds):
        pass


@pytest.mark.asyncio
async def test_rate_limiter_blocks_after_limit(monkeypatch):
    fake_redis = FakeRedis()

    # Replace real redis_client with fake one
    monkeypatch.setattr(rate_limit_service, "redis_client", fake_redis)

    limiter = rate_limit_service.RateLimiter(threshold=2, window_seconds=60)

    allowed1 = await limiter.is_allowed("client1")
    allowed2 = await limiter.is_allowed("client1")
    allowed3 = await limiter.is_allowed("client1")

    assert allowed1 is True
    assert allowed2 is True
    assert allowed3 is False
