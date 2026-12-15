# SSH Hybrid Key Exchange Playbook

Evidence-first guided steps for enabling hybrid KEX on SSH endpoints.

## Preconditions
- OpenSSH 9.x or later with hybrid support.
- Current host key and KEX inventory recorded.
- Staging host available.

## Steps
1. Record current negotiated KEX via scanner.
2. On staging, prefer a hybrid algorithm (e.g. mlkem768x25519-sha256).
3. Re-scan and confirm hybrid negotiation and host key verification.
4. Measure connection success and latency.
5. Promote with monitoring; retain classical algorithms for rollback.
6. Document measured enablement and rollback time.

## Evidence to collect
- Before/after SSH scanner reports
- Configuration diff
- Drill timing
