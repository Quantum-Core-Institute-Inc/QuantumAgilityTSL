"""Concrete AWS KMS observation adapter.

Read-only. Returns only public metadata (algorithm, state, usage). No key material.
Requires boto3 and appropriate IAM permissions for kms:ListKeys / kms:DescribeKey.
"""
from typing import Any, List
from kms_observation import KMSObserver, normalize_key_metadata

class AWSKMSAdapter(KMSObserver):
    name = "aws-kms"

    def observe_keys(self, client: Any) -> List[dict]:
        """client is a boto3 KMS client."""
        try:
            keys = client.list_keys().get("Keys", [])
        except Exception:
            return []
        results = []
        for k in keys[:50]:  # bounded
            key_id = k.get("KeyId")
            try:
                desc = client.describe_key(KeyId=key_id).get("KeyMetadata", {})
            except Exception:
                continue
            results.append(normalize_key_metadata({
                "algorithm": desc.get("KeySpec") or desc.get("CustomerMasterKeySpec"),
                "state": desc.get("KeyState"),
                "usage": desc.get("KeyUsage"),
                "hybrid_capable": False  # classical KMS keys; hybrid noted separately
            }, self.name))
        return results
