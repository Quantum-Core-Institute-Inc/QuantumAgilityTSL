"""Concrete CycloneDX CBOM adapter.

Imports cryptographic components from CycloneDX 1.5+ BOMs.
Evidence-first; only processes explicitly present crypto properties.
"""
from typing import Any, List
from external_cbom import ExternalCBOMAdapter, normalize

class CycloneDXAdapter(ExternalCBOMAdapter):
    name = "cyclonedx"

    def import_assets(self, source: Any) -> List[dict]:
        """source is a parsed CycloneDX BOM dict."""
        if not isinstance(source, dict):
            return []
        components = source.get("components", [])
        raw = []
        for c in components:
            crypto = c.get("cryptoProperties") or c.get("properties", [])
            alg = None
            if isinstance(crypto, dict):
                alg = crypto.get("algorithm")
            elif isinstance(crypto, list):
                for p in crypto:
                    if p.get("name") in ("algorithm", "crypto:algorithm"):
                        alg = p.get("value")
                        break
            if alg:
                raw.append({
                    "kind": "library-algorithm",
                    "algorithm": alg,
                    "observation": f"cyclonedx:{c.get('name', 'unknown')}"
                })
        return normalize(raw, self.name)
