"""Concrete Google Cloud KMS observation adapter.

Read-only. Returns only public metadata. No key material.
Requires google-cloud-kms.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class GCPKMSAdapter(KMSObserver):
    name = "gcp-kms"

    def observe_keys(self, client: Any, key_ring_path: str) -> List[dict]:
        """client is a google.cloud.kms.KeyManagementServiceClient."""
        try:
            keys = client.list_crypto_keys(request={"parent": key_ring_path})
        except Exception:
            return []
        results = []
        for k in list(keys)[:50]:
            results.append(normalize_key_metadata({
                "algorithm": getattr(k, "purpose", None),
                "state": getattr(k, "primary", {}).get("state") if hasattr(k, "primary") else "unknown",
                "usage": getattr(k, "purpose", None),
                "hybrid_capable": False
            }, self.name))
        return results
