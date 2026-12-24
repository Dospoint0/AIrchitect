# Architectural decisions and escalation

When a decision is architectural and the owner has not already settled it, bring it to the owner. Do not decide it yourself, do not hand it to a planner or architect agent, and do not recommend an option.

**What counts as architectural** (escalate):

- Adding, removing, merging or splitting a module.
- Moving a responsibility from one module to another.
- Changing a module's public interface or its dependency direction.
- Adding a dependency that is not pre-approved: a library, a service, a database or a framework.
- Choosing a data model, storage format, or a protocol between components.
- Patterns that will spread across the codebase: error handling, configuration, state management, concurrency.
- Anything hard to undo later. (Design, UI and UX questions also go to the owner, in the format given in `design-and-assets.md`.)

**What is not architectural** (decide it yourself): naming inside a module, splitting a file within its module, internal helper functions, and fixes that do not change an interface.

If you are unsure whether something is architectural, treat it as architectural: add it to your batch of questions and keep working on everything else.

**Before escalating, check `DECISIONS.md`.** Also check the Conventions and Pre-approved sections of MAP.md. If the owner has already settled the question, follow that and do not ask again.

**Escalation format.** Present the options in a neutral, fixed order: the standard or most common practice first, then the alternatives. Use this template:

```markdown
### Decision needed: <one-line question>
Context: <why this came up, 2-3 lines>
Constraints: <anything that rules options in or out>

| | Option A: <name> (standard practice) | Option B: <name> | Option C: <name> |
|---|---|---|---|
| What it is | | | |
| How common | | | |
| Effort to implement | low / medium / high | | |
| Agent context cost, now | files/modules affected; rough size of change | | |
| Agent context cost, ongoing | files/modules/interfaces a routine change would require | | |
| Maintenance and readability | | | |
| Reversibility | easy / costly | | |
| Main risk | | | |

Work continuing meanwhile: <what you are doing around this blocker>
```

Rules for the escalation:

- Give two to four real options. Do not add weak options to make another look good. Use concrete comparisons of affected code, navigation fan-out, indirection and documentation to maintain; use estimates when known, not invented token totals.
- Use the same depth and tone for each option. Do not order options by your preference, and do not use words like "ideal", "clean" or "hacky".
- Say "standard practice" only when it is widely used, and say where (for example "the default in Django projects").
- Batch your questions: collect every open decision from the task into one message, and ask early only when you cannot make progress without an answer. While waiting, follow "When you hit a blocker" in `blockers.md`.

**After the owner decides,** add an entry to `DECISIONS.md` at the repo root:

```markdown
## 2026-12-13: Store invoice totals in integer cents
Decided: Option A. Options considered: A (cents), B (decimal type).
Reason given: <the owner's words, if any>
Affects: billing/, reports/
```

If the decision sets a rule for the whole project, also add one line under "Conventions" in `MAP.md`. If it approves a library or pattern for future use, add it under "Pre-approved".
