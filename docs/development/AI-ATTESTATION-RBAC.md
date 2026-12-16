# AI analysis, attestation key storage, type checking, and RBAC

## AI analysis
- Wire the evidence-grounded prompt builder to a configurable model endpoint.
- Require an explicit operator configuration; no default external calls.
- Record sources and keep the "not a certification" scope.

## Attestation key storage
- Integrate the key lifecycle lab with a production key storage backend (HSM or KMS observation first).
- Keep private keys out of the application by default.

## Type checking
- Make mypy blocking in CI once the package layout is stable.
- Prefer inline annotations; keep the py.typed marker.

## RBAC / multi-tenancy
- Turn the design and PEP checklist into runtime enforcement.
- Enforce at UI, API, and background job layers (fail-closed).
- Add audit logging for permission decisions.

## Verification
- Model endpoint call is optional and evidence-attributed.
- Key storage integration does not collect private keys.
- mypy is required in CI.
- Permission checks are enforced on at least one view and one API endpoint.
