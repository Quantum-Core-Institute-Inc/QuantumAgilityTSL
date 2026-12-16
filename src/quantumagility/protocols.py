"""Protocol coverage scaffold for future expansion beyond TLS/SSH.

Evidence-first placeholders only. No active probes are performed here.

Moved from repository root into the installable package.
"""

SUPPORTED = {
    "tls": {"status": "implemented", "notes": "TLS 1.3 hybrid groups and certificate inventory"},
    "ssh": {"status": "implemented", "notes": "Hybrid KEX and host key observations"},
    "dtls": {"status": "planned", "notes": "DTLS 1.2/1.3 hybrid observation planned"},
    "quic": {"status": "planned", "notes": "QUIC transport crypto observation planned"},
    "ipsec": {"status": "planned", "notes": "IKEv2 / IPsec hybrid observation planned"},
}

def coverage() -> dict:
    """Return current protocol coverage status."""
    return {
        "schema": "qa-protocol-coverage-0.1",
        "protocols": SUPPORTED,
        "scope": "Scaffold only; active probing limited to TLS and SSH"
    }
