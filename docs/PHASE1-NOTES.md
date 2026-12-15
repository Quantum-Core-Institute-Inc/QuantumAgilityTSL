# Phase 1 Progress Notes

This document tracks the observation and inventory hardening work on the QuantumAgilityTSL fork.

## Completed foundations

- Expanded TLS hybrid/classical group coverage and structured certificate inventory (scanner 0.2.2+).
- Assessment and CBOM enrichment with certificate inventory fields.
- Deeper SSH observations (host key fingerprint).
- Structured policy engine (`policy.py`, schema 0.2) with hybrid preference and classical signature flagging.
- Drift detection foundation (`drift.py`) for comparing successive inventories.
- Software CBOM merge foundation (`software_cbom.py`).
- External CBOM adapter scaffold (`external_cbom.py`).
- Protocol coverage scaffold (`protocols.py`).
- Example policy: `examples/policy-hybrid-preferred.json`.
- Drift + policy integration helper: `drift_integration.py`.
- Example usage notes: `examples/README.md`.
- Dashboard data scaffold: `dashboard_scaffold.py`.

## Remaining Phase 1 items

- Concrete dashboard/UI templates that consume the scaffold.
- Concrete adapter implementations for specific external scanners.
- Active probing for additional protocols (DTLS, QUIC, IPsec).
- Fleet-scale storage and alerting on drift.

All work remains evidence-first and confined to this fork.
