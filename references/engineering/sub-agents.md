# Working with sub-agents (main agent only)

Delegate independent work by module when it saves total effort/context or enables useful parallelism. Do not delegate a trivial task merely because a sub-agent is available. If no sub-agent facility is available, work directly. Clear module boundaries make this possible: a sub-agent that knows exactly what its module is for can work in it efficiently, without reading the rest of the codebase.

**Roles**

| Role | Does | Does not |
| --- | --- | --- |
| Main agent (the one the owner talks to) | Reads `MAP.md`, splits the task by module, briefs sub-agents, merges results, updates `MAP.md`, runs all tests, sends the owner one batched set of questions | Make architectural decisions, or delegate without a useful benefit |
| Sub-agent | Works inside one module (or one sub-module), updates that module's docs, returns an end-of-task report | Edit other modules or the shared files (`MAP.md`, `DECISIONS.md`, `LIBRARIES.md`, `BACKLOG.md`, `TODO.md`, `DEFERRED.md`), or run git commands that commit, push or switch branches, or contact the owner directly |

**What a sub-agent's brief contains.** Pass only relevant instructions and context. Sub-agents follow AGENTS.md, the required specific guide sections in their brief, and relevant module/project contracts. In case of an unexpected blocker, consult the relevant guide or ask the main agent:

```markdown
Module: billing/ (read billing/SUMMARY.md first)
Task: add bulk discounts to invoice totals
You may edit: billing/ and tests/billing/ only
You may call: the public interfaces of customers/ and db/ (listed in their SUMMARY.md)
Conventions: <copy the relevant lines from MAP.md>
Done when: totals apply bulk discounts; tests in tests/billing pass
Rules: AGENTS.md, matching scope rows and exact guide paths with headings
Boundaries: <shared contracts to read, excluded paths and when to return to main agent>
Return evidence: <applicable sections consulted, checks run, uncovered areas>
Docs location: <path to the main checkout, if you work in a worktree (see git.md)>
Return: the end-of-task report, plus any open questions
```

**Scope check.** The delegate checks each affected path and action against the router, relevant map rows and nested instructions before acting. A brief can point to rules but cannot waive them. Read a dependency’s public contract when consuming it. Load its implementation rules only if the task reaches that implementation. On scope expansion, check the additional routes and return out-of-scope work to the main agent. At integration, compare changed paths and effects with reported coverage. Resolve gaps before accepting the change.

**Rules**

- **One sub-agent per module at a time.** Two agents never edit overlapping source, test or documentation paths at the same time.
- **Interface changes go through the main agent.** If a sub-agent needs another module to change, it reports this and continues with work that does not depend on the change. It does not change the other module itself. If the change is architectural, the main agent escalates it to the owner.
- **Questions go up, not sideways.** A sub-agent that hits an open decision returns it to the main agent. The main agent batches it with other questions for the owner. No agent decides for the owner.
- **Shared files have one writer.** Only the main agent edits `MAP.md`, `DECISIONS.md`, `LIBRARIES.md`, `BACKLOG.md`, `TODO.md` and `DEFERRED.md`, after the sub-agents finish. Sub-agents report task status and new findings back to it.
- **Integrate, then verify.** The main agent inspects returned diffs, preserves existing work, resolves integration issues within approved scope, then runs the full test suite. It checks touched summaries against code and commits each verified finished module (see `git.md`). If validation cannot run, report why and do not claim it passed.
