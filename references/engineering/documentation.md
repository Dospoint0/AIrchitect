# Project documentation

| Location | Purpose |
| --- | --- |
| `MAP.md` | Root map: top-level module responsibilities, dependencies, entry points, commands and conventions. |
| `<module>/SUMMARY.md` | Module map: responsibilities, boundaries, public interface, files, dependencies and tests. Parent summaries map sub-modules. These contracts own inputs, behavior, outputs and checks for code. |
| `<stage>/CONTEXT.md` | Workflow inputs, procedure, outputs and check. Link to code summaries where needed. |
| File index | Searchable symbol list at the top of source files over ~100 lines, or shorter files when useful. |
| Function doc | In / Out / Why; side effects and errors when present. |
| `DECISIONS.md` | Owner-approved decisions, so questions are not repeated. |
| `LIBRARIES.md` | Directly used libraries, versions, purpose, APIs used and documentation. |
| `TODO.md` | Owner's rough notes. |
| `BACKLOG.md` | Refined tasks and their status, including blocked (parked) work. |
| `DEFERRED.md` | Work the owner explicitly postponed until a later phase or trigger. |
| `agent-docs/` | Detailed engineering procedures and templates. |

A module is a folder owning one coherent responsibility. A phase is a group of backlog entries the owner ships together: one branch and one pull request. Agent docs are local-only (see `agent-docs/git.md`).

### Starting a project from this template

Fill in verified details in `MAP.md`; placeholders are not facts. Do not assume a stack, layout or remote. Create approved modules and their summaries as actual responsibilities appear. Once Git exists, set local excludes before staging.
