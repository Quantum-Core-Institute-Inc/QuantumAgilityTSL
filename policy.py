"""Structured policy engine for cryptographic posture.

Evidence-first: policies define desired observations, not enforcement.
Unknown or missing evidence does not imply failure.
"""
from typing import Any

SCHEMA = "qa-policy-0.2"

def evaluate(report: dict, policy: dict) -> dict:
    """Evaluate a scanner report against a policy definition.

    Supported rule types:
    - hybrid_kex_preferred (TLS)
    - certificate_key_min_bits (TLS)
    - ssh_hybrid_preferred (SSH)
    - classical_signature_flagged (TLS/SSH)
    """
    if policy.get("schema") not in ("qa-policy-0.1", SCHEMA):
        raise ValueError("unsupported policy schema")
    results = []
    r = report.get("result", {})
    mode = report.get("mode")
    for rule in policy.get("rules", []):
        rtype = rule.get("type")
        weight = rule.get("weight", 1)
        status = "unknown"
        evidence = None
        if rtype == "hybrid_kex_preferred" and mode == "tls":
            hybrid = r.get("verified_hybrid_groups", [])
            negotiated = r.get("baseline", {}).get("negotiated_group")
            status = "pass" if negotiated and "MLKEM" in str(negotiated) else ("observed" if hybrid else "unknown")
            evidence = {"negotiated": negotiated, "hybrid_observed": hybrid}
        elif rtype == "certificate_key_min_bits" and mode == "tls":
            inv = r.get("certificate", {}).get("inventory", {})
            bits = inv.get("public_key_bits")
            min_bits = rule.get("min_bits", 256)
            if bits is not None:
                status = "pass" if bits >= min_bits else "fail"
            evidence = {"bits": bits, "min_bits": min_bits}
        elif rtype == "ssh_hybrid_preferred" and mode == "ssh":
            status_val = r.get("status")
            negotiated = r.get("negotiated_kex")
            status = "pass" if status_val == "hybrid_verified" else ("observed" if "hybrid" in str(status_val) else "unknown")
            evidence = {"negotiated": negotiated, "status": status_val}
        elif rtype == "classical_signature_flagged":
            sig = None
            if mode == "tls":
                sig = r.get("certificate", {}).get("inventory", {}).get("signature_algorithm")
            elif mode == "ssh":
                sig = r.get("host_key_algorithm")
            if sig:
                name = sig.lower()
                pq_names = {"ml-dsa-44", "ml-dsa-65", "ml-dsa-87", "mldsa44", "mldsa65", "mldsa87"}
                pq_names.update(
                    f"slh-dsa-{hash_name}-{variant}"
                    for hash_name in ("sha2", "shake")
                    for variant in ("128s", "128f", "192s", "192f", "256s", "256f")
                )
                classical = name.startswith(("dsa", "ssh-dss", "id-dsa-with-")) or any(
                    x in name for x in ("rsa", "ecdsa", "ed25519", "ed448", "sm2", "gost")
                )
                status = "pass" if name in pq_names else ("flagged" if classical else "unknown")
            evidence = {"signature": sig}
        results.append({
            "rule": rtype,
            "status": status,
            "weight": weight,
            "evidence": evidence
        })
    measured = [x for x in results if x["status"] != "unknown"]
    return {
        "policy_schema": SCHEMA,
        "policy_name": policy.get("name"),
        "results": results,
        "coverage": len(measured) / max(len(results), 1),
        "scope": "Endpoint observations only; not enforcement or certification"
    }
