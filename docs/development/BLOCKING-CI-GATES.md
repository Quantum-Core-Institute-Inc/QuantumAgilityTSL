# Blocking CI quality gates

## Goal
Prevent regressions as the surface grows.

## Checklist
- [ ] Make mypy a required status check once package layout is stable
- [ ] Enable or add security scanning as a required check
- [ ] Document required checks in CONTRIBUTING.md
- [ ] Protect `main` with the required checks

## Verification
- A PR with a type error cannot merge
- A PR with a failed security check cannot merge
