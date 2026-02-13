import pytest
import asyncio
import time
from src.services.circuit_breaker_service import CircuitBreaker, CircuitState


# Fake success function
async def success_function():
    return "success"


# Fake failing function
async def failing_function():
    raise Exception("Failure")


@pytest.mark.asyncio
async def test_circuit_stays_closed_on_success():
    breaker = CircuitBreaker(failure_threshold=2, reset_timeout=5)

    result = await breaker.call(success_function)

    assert result == "success"
    assert breaker.state == CircuitState.CLOSED


@pytest.mark.asyncio
async def test_circuit_opens_after_threshold():
    breaker = CircuitBreaker(failure_threshold=2, reset_timeout=5)

    # Cause failures
    with pytest.raises(Exception):
        await breaker.call(failing_function)

    with pytest.raises(Exception):
        await breaker.call(failing_function)

    assert breaker.state == CircuitState.OPEN


@pytest.mark.asyncio
async def test_circuit_blocks_when_open():
    breaker = CircuitBreaker(failure_threshold=1, reset_timeout=5)

    # First failure → opens circuit
    with pytest.raises(Exception):
        await breaker.call(failing_function)

    assert breaker.state == CircuitState.OPEN

    # Next call should immediately raise "Circuit is open"
    with pytest.raises(Exception):
        await breaker.call(success_function)


@pytest.mark.asyncio
async def test_circuit_resets_after_timeout():
    breaker = CircuitBreaker(failure_threshold=1, reset_timeout=1)

    # Open the circuit
    with pytest.raises(Exception):
        await breaker.call(failing_function)

    assert breaker.state == CircuitState.OPEN

    # Wait for timeout
    await asyncio.sleep(1.5)

    # Now it should reset and allow success
    result = await breaker.call(success_function)

    assert result == "success"
    assert breaker.state == CircuitState.CLOSED
