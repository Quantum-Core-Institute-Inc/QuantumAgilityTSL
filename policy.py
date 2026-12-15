"""Initial structured policy engine scaffold for cryptographic posture.

Evidence-first: policies define desired observations, not enforcement.
Unknown or missing evidence does not imply failure.
"""
from typing import Any

SCHEMA = "qa-policy-0.1"

def evaluate(report: dict, policy: dict) -> dict:
    """Evaluate a scanner report against a simple policy definition.

    Policy example:
    {
      "schema": "qa-policy-0.1",
      "name": "hybrid-preferred",
      "rules": [
        {"type": "hybrid_kex_preferred", "weight": 1},
        {"type": "certificate_key_min_bits", "min_bits": 256, "weight": 1}
      ]
    }
    """
    if policy.get("schema") != SCHEMA:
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
