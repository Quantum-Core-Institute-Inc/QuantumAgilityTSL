"""Production attestation key management scaffold.

Handles key identifiers and signing interfaces. Actual key material stays external.
Evidence-first; does not store private keys.
"""
from typing import Any, Dict, Optional

class AttestationKeyManager:
    """Manages references to external signing keys."""
    def __init__(self):
        self.keys: Dict[str, dict] = {}  # key_id -> metadata only

    def register_key(self, key_id: str, algorithm: str, public_key_pem: Optional[str] = None):
        """Register a key by identifier. Private material is never stored here."""
        if key_id in self.keys:
            raise ValueError(f"duplicate key: {key_id!r}")
        self.keys[key_id] = {
            "algorithm": algorithm,
            "public_key_pem": public_key_pem,
            "registered": True
        }

    def sign_attestation(self, key_id: str, digest: str, external_signer) -> dict:
        """Delegate signing to an external signer callable."""
        if key_id not in self.keys:
            raise ValueError("unknown key")
        signature = external_signer(digest)
        return {
            "key_id": key_id,
            "algorithm": self.keys[key_id]["algorithm"],
            "signature": signature,
            "digest": digest
        }
