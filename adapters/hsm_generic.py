"""Generic HSM observation adapter.

Read-only placeholder for PKCS#11 or vendor-specific HSM clients.
Returns only public metadata. No key material or PIN handling.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class GenericHSMAdapter(KMSObserver):
    name = "generic-hsm"

    def observe_keys(self, session: Any) -> List[dict]:
        """session is expected to be a list of metadata dicts from an HSM client."""
        if not isinstance(session, list):
            return []
        results = []
        for k in session[:50]:
            results.append(normalize_key_metadata({
                "algorithm": k.get("algorithm") or k.get("key_type"),
                "state": k.get("state", "unknown"),
                "usage": k.get("usage"),
                "hybrid_capable": k.get("hybrid_capable", False)
            }, self.name))
        return results
