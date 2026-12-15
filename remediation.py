"""Automated remediation recommendations.

Evidence-first suggestions only. Never performs changes. Requires explicit authorization context.
"""
from typing import Any, Dict, List, Optional

def recommend(inventory: dict, policy_result: Optional[dict] = None, authorized: bool = False) -> List[dict]:
    """Return remediation recommendations based on observations."""
    if not authorized:
        return [{"type": "authorization_required", "message": "Remediation recommendations require explicit authorization context"}]
    recs = []
    assets = inventory.get("cryptographic_assets", [])
    selected_kex = [
        a for a in assets
        if a.get("kind") == "key-exchange"
        and any(observation in a.get("observations", [])
                for observation in ("negotiated", "host-key-verified"))
    ]
    if selected_kex and all(a.get("hybrid_kex") is False for a in selected_kex):
        recs.append({
            "type": "prefer_hybrid_kex",
            "message": "Consider enabling hybrid key exchange where supported",
            "playbook": "playbooks/ssh-hybrid.md" if (inventory.get("endpoint") or {}).get("protocol") == "ssh" else "playbooks/hybrid-default.md"
        })
    classical_sigs = [a for a in assets if "rsa" in a.get("algorithm", "").lower() or "ecdsa" in a.get("algorithm", "").lower()]
    if classical_sigs:
        recs.append({
            "type": "plan_pq_signatures",
            "message": "Inventory classical signatures and plan PQ migration",
            **({"playbook": "playbooks/certificate-rotation.md"}
               if (inventory.get("endpoint") or {}).get("protocol") == "tls" else {})
        })
    policy_findings = [
        result for result in (policy_result or {}).get("results", [])
        if result.get("status") in ("fail", "flagged")
    ]
    if policy_findings:
        recs.append({
            "type": "review_policy_findings",
            "message": "Review failed or flagged policy observations",
            "findings": policy_findings,
        })
    return recs or [{"type": "no_action", "message": "No immediate recommendations from current observations"}]
