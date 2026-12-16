"""Concrete AI model integration scaffold.

Evidence-grounded. Accepts a model callable and structures results with sources.
Does not embed or call any specific model.
"""
from typing import Any, Callable, Dict, List, Optional
from ai_analysis import build_prompt, structure_result

def analyze_with_model(inventory: dict, model: Callable[[str], str],
                       policy_result: Optional[dict] = None,
                       sources: Optional[List[str]] = None) -> dict:
    """Run an external model on an evidence-grounded prompt and structure the result."""
    if "cryptographic_assets" not in inventory:
        raise ValueError("inventory must contain cryptographic_assets")
    prompt = build_prompt(inventory, policy_result)
    raw = model(prompt)
    return structure_result(raw, sources or ["endpoint-inventory"])

def local_stub_model(prompt: str) -> str:
    """Deterministic stub for testing. Never invents observations."""
    return f"Evidence-grounded summary based on supplied prompt length {len(prompt)}. No inferences beyond the provided observations."
