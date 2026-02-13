📘 Analytics API — Rate Limiting, Caching & Circuit Breaker
📌 Project Overview
This project is a FastAPI-based Analytics Backend implementing production-level backend patterns:
✅ Rate Limiting using Redis
✅ Circuit Breaker for external service protection
✅ Redis Caching with TTL
✅ Unit & Integration Testing using Pytest
✅ Dockerized deployment
The system is designed to handle API traffic safely, prevent overload, and improve performance using caching.
🧰 Tech Stack
Python 3.14
FastAPI
Redis
Pytest
Docker & Docker Compose
AsyncIO
⚙️ Setup Instructions
🐳 Run with Docker
Bash

git clone https://github.com/Vennela-Gogu/Resilient-Analytics-API.git
cd analytics-api
docker-compose up --build
API will run at:


http://localhost:8000
💻 Run Locally (Without Docker)
Bash

pip install -r requirements.txt
uvicorn src.main:app --reload
🔌 API Documentation
✅ Health Check


GET /health
Response:
Json

{
  "status": "healthy"
}
Curl:
Bash

curl http://localhost:8000/health
📊 Create Metric


POST /api/metrics
Body:
Json

{
  "value": 10,
  "timestamp": "2026-02-13T10:00:00",
  "type": "cpu"
}
Curl:
Bash

curl -X POST http://localhost:8000/api/metrics \
-H "Content-Type: application/json" \
-d '{"value":10,"timestamp":"2026-02-13T10:00:00","type":"cpu"}'
📈 Metrics Summary


GET /api/metrics/summary
Purpose:
Returns aggregated metrics
Uses Redis caching
Faster repeated responses within TTL
Curl:
Bash

curl http://localhost:8000/api/metrics/summary
🌐 External Data (Circuit Breaker Protected)


GET /api/external-data
Purpose:
Calls external risky service
Circuit Breaker prevents repeated failures
Curl:
Bash

curl http://localhost:8000/api/external-data
🧠 Architecture Decisions
🚦 Rate Limiting
Implemented using Redis INCR + EXPIRE
Limits API calls per client within time window
Returns 429 Too Many Requests when exceeded
🔁 Circuit Breaker
States:
Closed → Normal operation
Open → Block external calls
Half-Open → Test recovery
Purpose:
Prevent cascading failures
Improve API stability
⚡ Caching
Redis caching for metrics summary
TTL-based expiration
Reduces computation & API load
🧪 Testing
Run Tests
Bash

python -m pytest -v
Testing Strategy
Unit tests for RateLimiter logic
Unit tests for Circuit Breaker state transitions
Integration tests using FastAPI TestClient
Redis mocking during tests
Rate limit exceed tests
Circuit breaker open/half-open/close tests