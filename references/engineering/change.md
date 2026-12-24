# Task workflow

1. Identify the outcome and scope; do not triage the backlog unless requested.
2. Find the owning module(s); check constraints, contracts, current behavior and Git status before editing.
3. Batch decisions/blockers; continue independent work.
4. Make the smallest complete change; restructure separately before behavior changes.
5. Verify behavior, dependencies, docs and final diff.
6. Complete applicable Git/backlog steps and report.

## Verification and safety

- Establish baseline behavior. Verify restructures before/after; major migrations require characterization tests first. Measure hot paths.
- Run focused tests, then relevant integration/build/lint/full-suite checks (full suite after sub-agent integration). Verify completion criteria. Report failed/unavailable checks and reasons; distinguish pre-existing failures from regressions.
- Protect existing working-tree changes: never overwrite, revert, stash, stage or commit unrelated work. Ask if overlapping edits cannot coexist.
- Never expose secrets. Deployment, production/global system changes, persistent data deletion or irreversible actions need explicit authorization.
