import time
def test_circuit_breaker_fallback(client):

    for _ in range(10):
        response = client.get("/api/external-data")

    assert "fallback" in response.json()


def test_circuit_half_open(client):

    for _ in range(10):
        client.get("/api/external-data")

    time.sleep(5)

    response = client.get("/api/external-data")

    assert response.status_code == 200