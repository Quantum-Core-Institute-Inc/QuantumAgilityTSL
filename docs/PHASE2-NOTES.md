# Phase 2 Progress Notes

Actionable crypto-agility work on the QuantumAgilityTSL fork.

## Completed foundations

- Multi-dimensional agility scoring (`agility.py`).
- Guided playbooks: hybrid default, certificate rotation, and SSH hybrid.
- KMS/HSM observation points + concrete adapters for AWS KMS, Azure Key Vault, and Google Cloud KMS.
- Compliance mapping overlays (NIST PQC, CNSA 2.0).
- Measured drill recording and summary (`drills.py`).
- Agility dashboard data scaffold (`agility_dashboard.py`) + concrete template (`templates/agility_dashboard.html`).
- Fleet-scale drill integration (`fleet_drills.py`).
- Playbook automation helper (`playbook_helper.py`).

## Next Phase 2 items

- Specific HSM vendor adapters.
- Full wiring of agility dashboard into Django views.
- Deeper compliance rule sets.
- Automated playbook evidence collection hooks.

All work remains evidence-first and confined to this fork.
