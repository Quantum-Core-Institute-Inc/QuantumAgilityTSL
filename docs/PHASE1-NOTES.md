# Phase 1 Progress Notes

This document tracks the observation and inventory hardening work on the QuantumAgilityTSL fork.

## Completed foundations

- Expanded TLS hybrid/classical group coverage and structured certificate inventory (scanner 0.2.2+).
- Assessment and CBOM enrichment with certificate inventory fields.
- Deeper SSH observations (host key fingerprint).
- Structured policy engine (`policy.py`, schema 0.2) with hybrid preference and classical signature flagging.
- Drift detection foundation (`drift.py`) for comparing successive inventories.
- Software CBOM merge foundation (`software_cbom.py`).
- External CBOM adapter scaffold (`external_cbom.py`) + concrete QCI-PQC-Scanner adapter (`adapters/qci_pqc_scanner.py`).
- Protocol coverage scaffold (`protocols.py`) + active DTLS probe foundation (`probes/dtls.py`).
- Example policy: `examples/policy-hybrid-preferred.json`.
- Drift + policy integration helper: `drift_integration.py`.
- Example usage notes: `examples/README.md`.
- Dashboard data scaffold: `dashboard_scaffold.py`.
- Concrete dashboard template: `templates/phase1_dashboard.html`.
- Fleet-scale storage and alerting foundation: `fleet_store.py`.

## Remaining Phase 1 items

All previously listed remaining items now have concrete foundations:
- Dashboard/UI templates — `templates/phase1_dashboard.html`
- Concrete external scanner adapters — `adapters/qci_pqc_scanner.py`
- Active probes for additional protocols — `probes/dtls.py`
- Fleet-scale storage and alerting — `fleet_store.py`

Further polish (QUIC/IPsec probes, more adapters, persistent fleet backend, full UI wiring) can continue in later phases.

All work remains evidence-first and confined to this fork.
