def test_rate_limit_exceeded(client):

    for _ in range(20):
        response = client.post(
            "/api/metrics",
            json={
                "value": 10,
                "timestamp": "2026-02-13T10:00:00",
                "type": "cpu"
            }
        )

    assert response.status_code == 429
    assert "Retry-After" in response.headers