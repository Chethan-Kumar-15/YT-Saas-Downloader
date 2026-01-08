import time
from backend.core.rate_limiter import SimpleMemoryLimiter


def test_simple_memory_limiter_allows_and_blocks():
    lim = SimpleMemoryLimiter(requests=3, window_seconds=2)
    key = "test-ip"

    assert lim.is_allowed(key) is True
    assert lim.is_allowed(key) is True
    assert lim.is_allowed(key) is True
    # 4th should be blocked
    assert lim.is_allowed(key) is False

    # after window passes, should allow again
    time.sleep(2.1)
    assert lim.is_allowed(key) is True
