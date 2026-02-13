import random
import asyncio
import os

async def fetch_risky_external_data():
    failure_rate = float(os.getenv("EXTERNAL_SERVICE_FAILURE_RATE", "0.1"))

    if random.random() < failure_rate:
        raise RuntimeError("Simulated external failure")

    await asyncio.sleep(0.5)

    return {"external_source": "ok", "value": random.randint(100, 200)}