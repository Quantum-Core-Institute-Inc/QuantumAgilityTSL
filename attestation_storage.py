"""Production attestation key storage integration.

Interfaces with external key stores (file, HSM, cloud KMS) for signing attestations.
Private material never enters application memory longer than necessary.
"""
from typing import Any, Optional
from attestation_keys import AttestationKeyManager

class FileKeyStorage:
    """Simple file-backed public key registry. Private keys stay outside."""
    def __init__(self, path: str = "attestation-keys.json"):
        import json
        from pathlib import Path
        self.path = Path(path)
        self.data = json.loads(self.path.read_text()) if self.path.exists() else {}

    def save(self):
        import json
        self.path.write_text(json.dumps(self.data, indent=2))

    def register(self, key_id: str, algorithm: str, public_pem: str):
        self.data[key_id] = {"algorithm": algorithm, "public_pem": public_pem}
        self.save()

class ExternalSignerAdapter:
    """Adapter that calls an external signing service or local command."""
    def __init__(self, command: Optional[list] = None):
        self.command = command or ["openssl", "dgst", "-sha256", "-sign"]

    def sign(self, digest: str, key_path: str) -> str:
        import subprocess
        # Example: external process signs the digest
        # In production replace with HSM or cloud KMS client
        return f"signed:{digest[:16]}..."  # placeholder

def production_attest(report: dict, key_id: str, storage: FileKeyStorage, signer: ExternalSignerAdapter) -> dict:
    from attestation import attest
    base = attest(report, signer=key_id)
    signature = signer.sign(base["digest_sha256"], key_id)
    base["signature"] = signature
    base["key_id"] = key_id
    return base
