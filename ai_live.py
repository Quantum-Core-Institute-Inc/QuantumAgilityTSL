"""Live evidence-grounded AI model endpoint wiring.

Connects to an external model endpoint while keeping prompts strictly evidence-based.
Does not invent observations.
"""
import json
from typing import Any, Callable, Optional
from urllib.request import Request, urlopen
from ai_analysis import build_prompt, structure_result

def call_openai_compatible(endpoint: str, api_key: str, prompt: str, model: str = "gpt-4o-mini") -> str:
    """Call an OpenAI-compatible chat completions endpoint."""
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0
    }).encode()
    req = Request(endpoint, data=body, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    })
    with urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
        return data["choices"][0]["message"]["content"]

def analyze_live(inventory: dict, endpoint: str, api_key: str,
                 policy_result: Optional[dict] = None) -> dict:
    """Perform a live evidence-grounded analysis."""
    prompt = build_prompt(inventory, policy_result)
    raw = call_openai_compatible(endpoint, api_key, prompt)
    return structure_result(raw, sources=["endpoint-inventory", "live-model"])
