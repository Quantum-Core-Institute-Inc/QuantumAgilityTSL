"""Concrete SPDX CBOM adapter.

Imports cryptographic algorithm annotations from SPDX documents.
Evidence-first.
"""
from typing import Any, List
from external_cbom import ExternalCBOMAdapter, normalize

class SPDXAdapter(ExternalCBOMAdapter):
    name = "spdx"

    def import_assets(self, source: Any) -> List[dict]:
        """source is a parsed SPDX document dict."""
        if not isinstance(source, dict):
            return []
        packages = source.get("packages", [])
        raw = []
        for p in packages:
            annotations = p.get("annotations", [])
            for a in annotations:
                comment = a.get("comment", "")
                if "algorithm:" in comment.lower():
                    alg = comment.split("algorithm:", 1)[-1].strip()
                    raw.append({
                        "kind": "library-algorithm",
                        "algorithm": alg,
                        "observation": f"spdx:{p.get('name', 'unknown')}"
                    })
        return normalize(raw, self.name)
