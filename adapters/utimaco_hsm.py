"""Utimaco HSM observation adapter.

Read-only metadata. No key material collected.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class UtimacoAdapter(KMSObserver):
    name = "utimaco"

    def observe_keys(self, client: Any) -> List[dict]:
        """client is expected to provide a list_keys() method returning metadata."""
        if not hasattr(client, "list_keys"):
            return []
        try:
            keys = client.list_keys()
        except Exception:
            return []
        results = []
        for k in keys[:50]:
            results.append(normalize_key_metadata({
                "algorithm": k.get("algorithm"),
                "state": k.get("status", "unknown"),
                "usage": k.get("key_usage"),
                "hybrid_capable": False
            }, self.name))
        return results
