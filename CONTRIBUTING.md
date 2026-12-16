# Contributing

Use a feature branch, include regression tests, and explain security
and compatibility implications in pull requests. Never submit secrets,
private targets, customer data or unapproved scanning results.

Contributions are accepted under Apache-2.0. By signing off a commit
with git commit -s, contributors certify the Developer Certificate of
Origin 1.1 (https://developercertificate.org/). Only submit material
you have the right to contribute. Preserve third-party notices.

Report suspected vulnerabilities privately rather than in public issues.

## Contribution workflow

Fork the repository, create a feature branch, make a focused change with
signed-off commits, and open a pull request against main. Explain the
motivation, tests, limitations and security impact. Maintainers review
changes before merging; passing CI is necessary but not sufficient.
Do not run untrusted contributions on production or maintainer-owned hosts.
Use disposable test environments and authorized fixtures only.

Use Issues for sanitized bugs and test reports, Discussions when available
for questions and proposals, and SECURITY.md for confidential reports.

## Branching convention

This repository follows a short-lived feature-branch model (GitHub Flow / trunk-based).

- `main` is the integration branch.
- Create a short-lived branch for each change.
- Open a pull request against `main` in **Quantum-Core-Institute-Inc/QuantumAgilityTSL**.
- Merge or close the branch within a day or two.
- Delete the feature branch after merge.

### Branch naming

| Prefix | Use |
|--------|-----|
| `feat/` | New functionality |
| `fix/` | Bug fixes |
| `docs/` | Documentation only |
| `chore/` | Maintenance, packaging, CI |

Examples: `feat/ipsec-lab-fixture`, `docs/branching-convention`, `chore/src-layout-batch3`.

### Pull request checklist

- Base repository is **Quantum-Core-Institute-Inc/QuantumAgilityTSL**
- Base branch is `main`
- Commits are signed off (`git commit -s`)
- No secrets or unauthorized scan results

### Branch protection (recommended)

Protect `main` with:

- Require a pull request before merging
- Require at least one approving review
- Require status checks to pass (CI / quality workflow)
- Do not allow force pushes or deletions

These settings are configured in the repository Settings → Branches, not in this file.
