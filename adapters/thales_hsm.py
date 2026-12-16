"""Thales Luna HSM observation adapter.

Read-only metadata via PKCS#11 style interface. No key material or PIN handling in this scaffold.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class ThalesLunaAdapter(KMSObserver):
    name = "thales-luna"

    def observe_keys(self, session: Any) -> List[dict]:
        """session is expected to yield key metadata dicts from a PKCS#11 wrapper."""
        if not hasattr(session, "list_keys"):
            return []
        try:
            keys = session.list_keys()
        except Exception:
            return []
        results = []
        for k in keys[:50]:
            results.append(normalize_key_metadata({
                "algorithm": k.get("key_type") or k.get("algorithm"),
                "state": k.get("state", "unknown"),
                "usage": k.get("usage"),
                "hybrid_capable": k.get("hybrid", False)
            }, self.name))
        return results
