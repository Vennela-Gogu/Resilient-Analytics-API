import fakeredis.aioredis
from src.core import redis_client as redis_module

redis_module.redis_client = fakeredis.aioredis.FakeRedis()

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)
def test_post_metric():
    response = client.post(
        "/api/metrics",
        json={
            "value": 10,
            "timestamp": "2026-02-13T10:00:00",
            "type": "cpu"
        }
    )
    assert response.status_code in [200, 201]

