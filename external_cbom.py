"""Scaffold for concrete connectors to external CBOM / software scanners.

Evidence-first adapter pattern. Implementations should be added per tool.
"""
from typing import Any, Dict, List, Optional

class ExternalCBOMAdapter:
    """Base adapter for importing cryptographic assets from external tools."""
    name: str = "external"

    def import_assets(self, source: Any) -> List[dict]:
        """Return a list of software-level cryptographic assets.

        Override in concrete adapters (e.g. QCI-PQC-Scanner, CycloneDX parsers).
        """
        raise NotImplementedError

def normalize(assets: List[dict], source_name: str) -> List[dict]:
    """Normalize external assets into the software_cbom merge format."""
    normalized = []
    for a in assets:
        normalized.append({
            "kind": a.get("kind", "library-algorithm"),
            "algorithm": a.get("algorithm"),
            "source": source_name,
            "observation": a.get("observation", "external-observed")
        })
    return normalized
