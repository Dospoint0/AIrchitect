# Navigation and context economy

Minimize total work and context for a correct result, not just lines read. Avoid guessing to save tokens.

- **Discover top-down:** map -> relevant (nested) summaries -> file index -> function docs/code. Stop when sufficient; skip discovery for known paths/symbols but check contracts and conventions.
- Search symbol references, imports, callers/callees and tests to establish impact. Inspect neighboring implementation only as needed.
- Read targeted functions/sections; full files when short or safer (e.g. missing index or restructure). Do not scan whole modules/repositories just for context.
- Trust code over stale summaries; fix affected entries. Reconstruct missing docs only within task scope; mark unknowns.
- Avoid generated, vendored and build outputs. Use map commands; if absent/stale, inspect relevant config and update them. Verify paths, APIs, versions and behavior.
- Avoid repeated reads and large log/tree/diff dumps. Bound output to useful matches, errors or ranges; expand as needed.
- For long work, record progress, paths, checks and blockers in the existing backlog where applicable. Verify current state on resumption; avoid duplicating work.
- Delegate only when module isolation or parallelism outweighs briefing/integration cost. Work directly when unavailable.
