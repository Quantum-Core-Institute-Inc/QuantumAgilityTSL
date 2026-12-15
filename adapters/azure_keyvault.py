"""Concrete Azure Key Vault observation adapter.

Read-only. Returns only public metadata. No key material.
Requires azure-identity and azure-keyvault-keys.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class AzureKeyVaultAdapter(KMSObserver):
    name = "azure-keyvault"

    def observe_keys(self, client: Any) -> List[dict]:
        """client is an azure.keyvault.keys.KeyClient."""
        try:
            from itertools import islice
            keys = list(islice(client.list_properties_of_keys(), 50))
        except Exception:
            return []
        results = []
        for k in keys[:50]:
            results.append(normalize_key_metadata({
                "algorithm": getattr(k, "kty", None),
                "state": "enabled" if getattr(k, "enabled", True) else "disabled",
                "usage": ",".join(getattr(k, "key_ops", []) or []),
                "hybrid_capable": False
            }, self.name))
        return results
