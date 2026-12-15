"""Performance tuning helpers for large fleets.

Simple guidance and measurement helpers. Evidence-first.
"""
import time
from typing import Any, Callable

def measure(func: Callable, *args, **kwargs) -> dict:
    """Measure execution time of a callable."""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    return {"result": result, "elapsed_seconds": round(elapsed, 4)}

PERFORMANCE_NOTES = {
    "scanner": "Bound concurrent probes with concurrency.FleetSemaphore",
    "inventory": "Batch CBOM exports; avoid loading entire history into memory",
    "monitoring": "Keep anomaly windows small (last 5 observations)",
    "storage": "Rotate file-backed stores; consider external DB for very large fleets"
}
