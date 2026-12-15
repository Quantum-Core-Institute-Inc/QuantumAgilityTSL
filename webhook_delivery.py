"""Concrete webhook delivery helper.

Attempts HTTP POST of events. Failures are recorded, not fatal.
Evidence-first; no mandatory external connectivity.
"""
import json
from typing import Any, Dict, List
from urllib.request import Request, urlopen
from urllib.error import URLError

def deliver(deliveries: List[dict], timeout: int = 5) -> List[dict]:
    """Attempt to deliver webhook payloads. Returns status records."""
    results = []
    for d in deliveries:
        status = "unknown"
        try:
            req = Request(d["url"], data=json.dumps(d["payload"]).encode(),
                          headers={"Content-Type": "application/json"})
            with urlopen(req, timeout=timeout) as resp:
                status = "delivered" if 200 <= resp.status < 300 else "failed"
        except (URLError, TimeoutError, OSError):
            status = "failed"
        results.append({"url": d["url"], "event": d["event"], "status": status})
    return results
