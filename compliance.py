"""Compliance mapping overlays for cryptographic observations.

Evidence-first: maps observed algorithms to published guidance. Not a certification.
"""
from typing import Any, Dict, List

NIST_PQC = {
    "ML-KEM": "NIST PQC standardized (FIPS 203)",
    "ML-DSA": "NIST PQC standardized (FIPS 204)",
    "SLH-DSA": "NIST PQC standardized (FIPS 205)",
}

CNSA_20 = {
    "hybrid": "CNSA 2.0 transitional hybrid key establishment recommended",
    "classical-rsa": "CNSA 2.0 classical RSA limited; plan migration",
    "classical-ecc": "CNSA 2.0 classical ECC limited; plan migration",
}

def map_algorithm(name: str) -> dict:
    n = name.lower()
    mapping = {"algorithm": name, "nist_pqc": None, "cnsa_2_0": None}
    if "mlkem" in n or "ml-kem" in n:
        mapping["nist_pqc"] = NIST_PQC["ML-KEM"]
        mapping["cnsa_2_0"] = CNSA_20["hybrid"]
    elif "mldsa" in n or "ml-dsa" in n:
        mapping["nist_pqc"] = NIST_PQC["ML-DSA"]
    elif "rsa" in n:
        mapping["cnsa_2_0"] = CNSA_20["classical-rsa"]
    elif any(x in n for x in ("ecdsa", "ecdh", "p-256", "p-384")):
        mapping["cnsa_2_0"] = CNSA_20["classical-ecc"]
    return mapping

def overlay(inventory: dict) -> dict:
    """Apply compliance mappings to a CBOM-style inventory."""
    assets = []
    for a in inventory.get("cryptographic_assets", []):
        mapped = dict(a)
        mapped["compliance"] = map_algorithm(a.get("algorithm", ""))
        assets.append(mapped)
    return {
        "schema": "qa-compliance-overlay-0.1",
        "assets": assets,
        "scope": "Mapping to published guidance only; not a compliance certification"
    }
