"""Active IPsec / IKEv2 probe foundation.

Evidence-first. Observes IKEv2 proposals when tools are available.
Authorized targets only.
"""
import subprocess
from typing import Optional

def probe_ikev2(target: str, port: int = 500, timeout: int = 8) -> dict:
    """Attempt IKEv2 observation."""
    try:
        # Example using ike-scan or similar; replace with actual tool
        cmd = ["ike-scan", "-M", target]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        observed = "SA=" in out or "proposal" in out.lower()
        return {
            "protocol": "ipsec-ikev2",
            "observed": observed,
            "status": "observed" if observed else "unknown",
            "evidence_excerpt": out[:500]
        }
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError) as e:
        return {"protocol": "ipsec-ikev2", "status": "unknown", "error": str(e), "note": "ike-scan not available"}
