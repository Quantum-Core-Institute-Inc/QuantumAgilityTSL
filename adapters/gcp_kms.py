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
            primary = getattr(k, "primary", None)
            template = getattr(k, "version_template", None)
            algorithm = getattr(primary, "algorithm", None) or getattr(template, "algorithm", None) or None
            state = getattr(primary, "state", None) or None
            purpose = getattr(k, "purpose", None) or None
            results.append(normalize_key_metadata({
                "algorithm": getattr(algorithm, "name", algorithm),
                "state": getattr(state, "name", state) or "unknown",
                "usage": getattr(purpose, "name", purpose),
                "hybrid_capable": False
            }, self.name))
        return results
