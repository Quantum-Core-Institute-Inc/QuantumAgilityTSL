"""Concurrency controls for large-fleet scanning and processing.

Simple semaphore and batching helpers. Evidence-first; does not alter scan semantics.
"""
import threading
from typing import Any, Callable, List

class FleetSemaphore:
    """Limit concurrent operations."""
    def __init__(self, max_concurrent: int = 10):
        self.sem = threading.Semaphore(max_concurrent)

    def run(self, func: Callable, *args, **kwargs):
        with self.sem:
            return func(*args, **kwargs)

def batch(items: List[Any], size: int = 50) -> List[List[Any]]:
    """Split a large list into batches."""
    return [items[i:i+size] for i in range(0, len(items), size)]
