# Phase 2 Progress Notes

Actionable crypto-agility work on the QuantumAgilityTSL fork.

## Completed foundations

- Multi-dimensional agility scoring (`agility.py`).
- Guided playbooks: hybrid default, certificate rotation, and SSH hybrid.
- KMS/HSM observation points + concrete adapters for AWS KMS, Azure Key Vault, Google Cloud KMS, and generic HSM.
- Compliance mapping overlays (NIST PQC, CNSA 2.0) + deeper rule sets (`compliance_rules.py`).
- Measured drill recording and summary (`drills.py`).
- Agility dashboard data scaffold (`agility_dashboard.py`) + concrete template (`templates/agility_dashboard.html`) + Django view wiring (`scans/agility_views.py`).
- Fleet-scale drill integration (`fleet_drills.py`).
- Playbook automation helper (`playbook_helper.py`) + evidence collection hooks (`evidence_hooks.py`).

## Phase 2 status

All previously listed next items now have concrete foundations. Further polish (vendor-specific HSM clients, full production wiring, expanded rule sets) can continue as needed.

All work remains evidence-first and confined to this fork.
