# Phase 2 Progress Notes

Actionable crypto-agility work on the QuantumAgilityTSL fork.

## Completed foundations

- Multi-dimensional agility scoring (`agility.py`).
- Guided playbooks: hybrid default (`playbooks/hybrid-default.md`) and certificate rotation (`playbooks/certificate-rotation.md`).
- KMS/HSM observation points (`kms_observation.py`) + concrete AWS KMS adapter (`adapters/aws_kms.py`).
- Compliance mapping overlays (`compliance.py`) for NIST PQC and CNSA 2.0.
- Measured drill recording and summary (`drills.py`).

## Next Phase 2 items

- Additional playbooks (SSH hybrid, key lifecycle).
- Concrete adapters for Azure Key Vault, Google Cloud KMS, and HSM vendors.
- Integration of drill results into the multi-dimensional score at fleet scale.
- Dashboard views for agility scores and playbook progress.
- Deeper compliance rule sets.

All work remains evidence-first and confined to this fork.
