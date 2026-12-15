"""Concrete adapter for QCI-PQC-Scanner style software CBOM output.

Evidence-first: imports only explicitly supplied observations.
"""
from typing import Any, List
from external_cbom import ExternalCBOMAdapter, normalize

class QCIPQCScannerAdapter(ExternalCBOMAdapter):
    name = "qci-pqc-scanner"

    def import_assets(self, source: Any) -> List[dict]:
        """Accept a list of dicts or a JSON-decoded report containing cryptographic findings."""
        if isinstance(source, dict):
            findings = source.get("findings", source.get("cryptographic_assets", []))
        elif isinstance(source, list):
            findings = source
        else:
            raise ValueError("unsupported source format")
        raw = []
        for f in findings:
            raw.append({
                "kind": f.get("kind", "library-algorithm"),
                "algorithm": f.get("algorithm") or f.get("name"),
                "observation": f.get("observation", "detected-by-qci-pqc-scanner")
            })
        return normalize(raw, self.name)
