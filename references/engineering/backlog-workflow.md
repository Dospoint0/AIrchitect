# From TODO notes to finished work (main agent only)

`TODO.md` is the owner's inbox of rough notes, such as "this needs fixing" or "that looks bad". Agents turn each note into a refined task in `BACKLOG.md`, then work through the backlog. The owner writes notes; agents do the refining.

**Files**

| File | Written by | Holds |
| --- | --- | --- |
| `TODO.md` | Owner | Rough notes, in any form |
| `BACKLOG.md` | Agents | Refined tasks with status, grouped as: Questions for the owner, Ready, In progress, Parked, Done |
| `DEFERRED.md` | Main agent, on the owner's word | Work the owner likes but has tabled for a later phase |

**1. Triage: turn each note into a task**

When backlog triage is requested, check existing entries to avoid duplicate task IDs or duplicated work. For each new note in `TODO.md`:

1. Quote the note word for word in a new `BACKLOG.md` entry, so the owner's intent is never lost.
2. Classify it: bug, feature, improvement, refactor or design.
3. Locate it using the reading protocol (map, then summaries, then indexes). Read only enough to name the modules and functions involved.
4. Write what the task is in concrete terms, and a "Done when" that can be checked.
5. Set what it needs: nothing, clarification, an architectural decision, or design input.
6. Estimate size: S (a few functions in one module), M (several files or one interface), L (several modules).
7. Only after verifying its verbatim copy in the backlog, remove the triaged note from `TODO.md`. Preserve untriaged notes and concurrent owner changes.

If a note mixes several things, split it into several entries.

**Entry template**

```markdown
### B-012: Bulk-discount invoice totals are wrong
From TODO: "totals look off when lots of items"
Type: bug
Phase: <assigned by the owner, or unassigned>
Status: ready
Size: S
Modules: billing/ (apply_pricing_rules)
What: discounts apply after tax on orders over 100 items, not before.
Done when: a 150-item order with a 10% bulk discount totals correctly;
  reproducing test added in tests/billing.
Needs: nothing
Depends on: none
```

Status values: `needs-clarification`, `needs-decision`, `needs-design`, `ready`, `in-progress`, `parked`, `done`.

Update Phase only when the owner assigns the entry.

**2. Clarify only what is truly unclear**

- **Unclear what the owner wants** ("make it faster": which part, how much?): ask. Before asking, do the lookup that narrows the question. For example: "Search and export are both slow; export takes 8 s on 10k rows. Which one did you mean?"
- **Unclear how to do it:** that is your job. Investigate and decide, unless the answer is architectural (escalate) or design (owner).
- **Design notes** ("that looks bad"): record them as `needs-design`, with only the facts: which screen or component, and what functionality it has. Do not suggest a fix.

**3. Plan the run**

1. At the start of a phase, read `DEFERRED.md`. For each entry whose "Revisit" trigger is met, ask the owner whether to bring it back (see "Deferred work" below).
2. Put every open question from triage (clarifications, decisions, design input) into one message to the owner, at the top of `BACKLOG.md` under "Questions for the owner".
3. Order the ready tasks: bugs that break things first, then work that other tasks depend on, then the rest.
4. Group tasks by module. Delegate independent groups only when useful; give each sub-agent explicit source/test paths.

**4. Do the work by type**

| Type | Follow |
| --- | --- |
| Bug | "Fixing bugs" steps |
| Feature | Before coding, add a short spec to the entry: behavior, inputs and outputs, edge cases, and any interface change (interface changes across modules are architectural). Then follow the writing protocol. |
| Improvement | State what improves, and measure it before and after when it concerns speed or size. |
| Refactor | "How to restructure safely": no behavior change, tests before and after. |
| Design | Only after the owner gives direction. Implement it exactly as specified. |

While one task is blocked, keep working on the others (see `blockers.md`). Mark active work in-progress; for interrupted tasks record changed paths, completed checks and remaining work or blocker in the existing entry. Verify actual state before resuming.

**5. Close the task**

- Move the entry to "Done" with the date, what changed, and how "Done when" was checked.
- Make sure all docs are in sync.
- If you found other problems, fix them only when necessary for the authorized task or explicitly authorized. Otherwise record actionable findings as backlog entries marked `From: found by agent`; do not create duplicate entries.

## Phases

A phase is a group of backlog entries the owner chooses to ship together. The owner names it at the top of `BACKLOG.md` ("Current phase"). One phase is one branch and one pull request (see `git.md`). If no phase is set, ask the owner in your batch of questions; meanwhile use the branch name `git.md` gives for that case.

## Deferred work

`DEFERRED.md` holds changes, fixes and decisions the owner likes but has tabled for a later phase, for example because they are too complicated for the current one. It is different from "Parked" in the backlog:

- **Parked:** blocked on a question; resumes as soon as the owner answers.
- **Deferred:** the owner chose to wait; resumes only when its "Revisit" trigger is met and the owner agrees.

Rules:

- Only the owner defers. You may suggest deferring an entry in your questions, with the reason (size, risk, what it would delay). Never defer on your own.
- When the owner defers an entry, move it from `BACKLOG.md` to `DEFERRED.md` using its template. Keep the owner's words for why.
- Leave no partial code for a deferred entry on the phase branch. If work exists, keep it on its own branch (see `git.md`) and record the branch in the entry.
- When the owner brings an entry back, add a new `BACKLOG.md` entry with `From: D-<id>`, and move the deferred entry under "Brought back" with the date and the new backlog id.
