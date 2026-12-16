# Dockerfile package layout notes

## Goal
Point container builds at the `src/quantumagility/` package layout while temporary root shims remain.

## Current approach
- The main `Dockerfile` already copies selected modules from `src/quantumagility/` into `/runtime/quantumagility/`.
- Root-level modules are still copied for compatibility with existing entry points and shims.
- Once all callers use package imports, the root copies can be removed.

## Recommended next steps
1. Prefer `COPY src/quantumagility/ /runtime/quantumagility/` over individual file lists.
2. Update entry points to `python -m quantumagility` or explicit package paths.
3. Remove root shims after tests confirm the package layout works in both the `test` and `runtime` stages.

## Verification
- `docker build --target test .` succeeds
- `docker build --target runtime .` succeeds
- Importing `quantumagility` inside the image works
