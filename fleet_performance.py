"""Further performance helpers for very large fleets.

Chunked processing and simple rate limiting. Evidence-first.
"""
import time
from typing import Any, Callable, Iterable, List

def chunked_map(func: Callable, items: Iterable, chunk_size: int = 100) -> List[Any]:
    """Apply func to items in chunks to bound memory."""
    results = []
    chunk = []
    for item in items:
        chunk.append(item)
        if len(chunk) >= chunk_size:
            results.extend(func(chunk))
            chunk = []
    if chunk:
        results.extend(func(chunk))
    return results

def rate_limit(calls_per_second: float):
    """Simple rate limiter decorator."""
    min_interval = 1.0 / calls_per_second if calls_per_second else 0
    last = [0.0]
    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            elapsed = time.perf_counter() - last[0]
            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)
            result = func(*args, **kwargs)
            last[0] = time.perf_counter()
            return result
        return wrapper
    return decorator
