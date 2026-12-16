# QuantumAgilityTSL User Guide

Quantum Core Institute fork of QuantumAgility. Evidence-first cryptographic agility platform.

## Overview

This toolkit helps organizations observe TLS/SSH cryptographic posture, inventory assets, score crypto-agility, and guide migration toward post-quantum readiness. All observations are evidence-based: unknown does not equal failed.

## Quick Start

1. Clone the repository.
2. Review the [Deployment Guide](DEPLOYMENT.md).
3. Run a local scan (authorized targets only):
   ```bash
   python scanner.py tls --target example.com
   python assessment.py report.json
   ```
4. Explore the dashboard scaffolds and policy engine.

## Core Concepts

- **Evidence-first**: Missing observations are recorded as unknown, never as failure.
- **Authorized scanning only**: Network policy is fail-closed in managed mode.
- **No private key collection**: Scanners collect only public metadata.
- **Self-hosted by default**: No mandatory telemetry.

## Key Components

| Component | Purpose |
|-----------|---------|
| `scanner.py` | TLS/SSH observation |
| `assessment.py` / `agility.py` | Readiness and multi-dimensional scoring |
| `policy.py` | Desired posture evaluation |
| `drift.py` / `fleet_store.py` | Change detection |
| `playbooks/` | Guided migration steps |
| Dashboard templates | Observational views |

## Safety

Only scan systems you own or are explicitly authorized to assess. This is not a certification tool.

See also the [Roadmap](../../ROADMAP.md) and [Security Review](../security/SECURITY-REVIEW.md).
