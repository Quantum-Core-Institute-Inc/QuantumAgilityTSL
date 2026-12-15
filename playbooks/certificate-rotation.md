# Certificate Rotation Playbook

Evidence-first guided steps for rotating certificates while preparing for PQ signatures.

## Preconditions
- Current certificate inventory recorded.
- Staging CA or self-signed test certificates available.
- Rollback certificate retained.

## Steps
1. Record current certificate fingerprint, key size, and signature algorithm.
2. Generate or obtain replacement certificate (prefer larger key or PQ-ready chain when available).
3. Deploy to staging and re-scan.
4. Verify trust and inventory fields.
5. Promote with monitoring; retain previous certificate for rollback.
6. Document measured time to rotate and rollback.

## Evidence to collect
- Before/after certificate inventory
- Scanner reports
- Timing of rotation and rollback
