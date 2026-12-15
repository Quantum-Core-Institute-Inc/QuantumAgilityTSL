"""Active DTLS probe foundation.

Evidence-first: returns observed groups or unknown. Does not claim absence.
Requires OpenSSL with DTLS support. Authorized targets only.
"""
import subprocess
from typing import Optional

def probe_dtls(target: str, port: int = 4433, openssl: str = "openssl", timeout: int = 8) -> dict:
    """Attempt a DTLS handshake and report negotiated group when available."""
    cmd = [openssl, "s_client", "-dtls1_2", "-connect", f"{target}:{port}", "-brief"]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        established = p.returncode == 0 and "CONNECTION ESTABLISHED" in out
        group = None
        for line in out.splitlines():
            if "Negotiated" in line and "group" in line.lower():
                group = line.split()[-1]
                break
        return {
            "protocol": "dtls",
            "established": established,
            "negotiated_group": group,
            "status": "observed" if established else "unknown",
            "evidence_excerpt": out[:500]
        }
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError) as e:
        return {"protocol": "dtls", "status": "unknown", "error": str(e)}
