"""Stronger evidence and attestation foundation.

Produces signed or hashed attestations over observational reports.
Evidence-first; does not claim non-repudiation without proper key management.

Moved from repository root into the installable package.
"""
import hashlib
import json
from typing import Any, Dict, Optional
from datetime import datetime, timezone

def attest(report: dict, signer: Optional[str] = None) -> dict:
    """Create an attestation record over a canonical report."""
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    digest = hashlib.sha256(canonical).hexdigest()
    return {
        "schema": "qa-attestation-0.1",
        "digest_sha256": digest,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "signer": signer or "unsigned",
        "scope": "Attestation over supplied report; key management is external"
    }

def verify_attestation(report: dict, attestation: dict) -> bool:
    """Verify that an attestation matches the report digest."""
    expected = attest(report)["digest_sha256"]
    return expected == attestation.get("digest_sha256")
