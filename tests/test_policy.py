import unittest

from policy import evaluate
from scanner import parse_certificate_details


class ClassicalSignaturePolicyTests(unittest.TestCase):
    def test_tls_certificate_signature_classification(self):
        signatures = {
            "id-dsa-with-sha3-224": "flagged",
            "id-dsa-with-sha3-256": "flagged",
            "ID-DSA-WITH-SHA3-384": "flagged",
            "id-dsa-with-sha3-512": "flagged",
            "dsa_with_SHA256": "flagged",
            "ML-DSA-65": "pass",
            "SLH-DSA-SHA2-128s": "pass",
            "unrecognized-dsa": "unknown",
        }
        policy = {"schema": "qa-policy-0.2", "rules": [{"type": "classical_signature_flagged"}]}
        for signature, expected in signatures.items():
            with self.subTest(signature=signature):
                inventory = parse_certificate_details(f"Signature Algorithm: {signature}")
                report = {"mode": "tls", "result": {"certificate": {"inventory": inventory}}}
                result = evaluate(report, policy)["results"][0]
                self.assertEqual(result["status"], expected)
                self.assertEqual(result["evidence"]["signature"], signature)
