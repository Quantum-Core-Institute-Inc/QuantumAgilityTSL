"""KMS / HSM / cloud key management observation points.

Read-only, evidence-first adapters. No key material is ever collected.
"""
from typing import Any, Dict, List, Optional

class KMSObserver:
    """Base observer for key management systems."""
    name = "generic"

    def observe_keys(self, connection: Any) -> List[dict]:
        """Return public metadata about keys (algorithm, state, usage). No private material."""
        raise NotImplementedError

def normalize_key_metadata(raw: dict, source: str) -> dict:
    return {
        "source": source,
        "algorithm": raw.get("algorithm"),
        "key_state": raw.get("state", "unknown"),
        "usage": raw.get("usage"),
        "hybrid_capable": raw.get("hybrid_capable"),
        "observation": "metadata-only"
    }

class PlaceholderKMSAdapter(KMSObserver):
    name = "placeholder"

    def observe_keys(self, connection: Any) -> List[dict]:
        """Example adapter. Replace with real AWS KMS, Azure Key Vault, or HSM clients."""
        if not isinstance(connection, list):
            return []
        return [normalize_key_metadata(k, self.name) for k in connection]
