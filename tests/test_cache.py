def test_summary_cache(client):

    response1 = client.get("/api/metrics/summary")
    response2 = client.get("/api/metrics/summary")

    assert response1.json() == response2.json()