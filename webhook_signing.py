"""Authenticated webhook signing.

Produces HMAC-SHA256 signatures for webhook payloads.
Evidence-first; verification is left to receivers.
"""
import hmac
import hashlib
import json
from typing import Any

def sign(payload: dict, secret: str) -> str:
    """Return hex HMAC-SHA256 of the canonical JSON payload."""
    body = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()

def verify(payload: dict, secret: str, signature: str) -> bool:
    """Verify a signature."""
    return hmac.compare_digest(sign(payload, secret), signature)
