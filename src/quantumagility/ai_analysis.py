"""AI-assisted analysis scaffold.

Evidence-grounded prompts and result structures. Does not call external models by itself.

Moved from repository root into the installable package.
"""
from typing import Any, Dict, List, Optional

def build_prompt(inventory: dict, policy_result: Optional[dict] = None) -> str:
    """Build an evidence-grounded prompt for external analysis."""
    assets = inventory.get("cryptographic_assets", [])
    summary = f"The supplied inventory contains {len(assets)} observed cryptographic assets; coverage may be incomplete."
    hybrid = sum(1 for a in assets if a.get("hybrid_kex"))
    summary += f" Hybrid key exchanges observed: {hybrid}."
    if policy_result:
        summary += f" Policy coverage: {policy_result.get('coverage')}."
    return f"Analyze the following observational summary and stay strictly within the evidence. Do not infer absence. {summary}"

def structure_result(raw_analysis: str, sources: List[str]) -> dict:
    """Structure an external analysis result with source attribution."""
    return {
        "schema": "qa-ai-analysis-0.1",
        "analysis": raw_analysis,
        "sources": sources,
        "scope": "External analysis; evidence grounding not verified. Not a certification or recommendation engine"
    }
