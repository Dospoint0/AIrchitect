# Adopting existing code

Many projects will not have these docs yet. Add them as you work, so you never need to read the whole codebase at once.

- **No usable `MAP.md` (including an unfilled template):** create one from the folder tree and entry points. Read only file names and top-level folder contents, and list it in your report for the owner to check. Do not wait for that check.
- **A module you touch has no `SUMMARY.md`:** write it after you have read what your task needed, covering at least what you now know. Mark unknown parts as `TODO: not yet reviewed`.
- **A file you edit has no index or function docs:** add an index when required or useful, and function docs to functions you read or change within the task. Leave the rest of the file as it is.
- **Leave code you did not need for the task alone.** Do not restructure it just because it breaks these rules. List it in your report under "Summary gaps found" so the owner can schedule it.

A full documentation pass over a whole project is a separate task, done only when the owner asks for it.

### Major restructuring of older projects

Some older projects need deep restructuring before these principles, or the backlog's tasks, can be applied cleanly. Treat that as a planned migration: map it cheaply, get the owner's approval of the target, protect current behavior, then move one module at a time while the project keeps working.

**When it applies.** It applies when the owner asks for it, or when triage finds that a backlog task cannot be done cleanly without moving responsibilities between modules. In the second case, mark the task `needs-decision` and attach the restructuring plan below as the decision.

**1. Survey, cheaply.** Build a draft `MAP.md` from the folder tree, entry points and file names. Read file headers and imports, not whole files. With sub-agents, give each one folder; each returns a draft `SUMMARY.md` plus a list of what that folder actually does, which may differ from its name. Record tangles: circular imports, duplicated logic, files holding several concerns, logic mixed with UI.

**2. Propose the target, as a decision.** Moving responsibilities between modules is architectural, so the owner decides. Present:

- the current map and the proposed target map side by side, as module tables;
- the migration approach, as a neutral options table, for example: step by step, module by module (the most common practice for live projects); a full rewrite of a module behind its existing interface; or documentation only, with no restructuring yet;
- the size of each step, affected modules/files and expected future navigation cost.

**3. Protect current behavior first.** Before moving any code, make sure tests cover what each affected area does today. Where tests are missing, write characterization tests: they record current outputs, including odd ones, so any change in behavior shows up. Record real bugs you find as backlog entries. Do not fix them during the migration.

**4. Migrate in small steps.** Each step:

- moves or splits one responsibility, with no change in behavior;
- leaves the project building and its tests passing;
- updates `MAP.md`, the `SUMMARY.md` files and file indexes for what moved;
- deletes the old code once nothing uses it; and
- for performance-critical paths, is measured before and after.

Track the migration in `BACKLOG.md` as one parent entry with numbered steps. Each step is its own entry with a status, so the work can stop and resume at any point, and several sub-agents can work on separate modules at once.

**5. Other work during the migration**

- Tasks in modules that are already migrated proceed normally.
- Tasks in modules not yet migrated: if the task's module is next in the plan, migrate it first and then do the task. Otherwise make the smallest correct change to the old code, and note it on the migration step for that module.
- Do not add new features to code that a later step will replace, unless the owner asks for it.

**6. Finish.** When the last step is done, check that every module has an accurate `SUMMARY.md`, that the summaries are concise without losing contracts, and that there are no leftover old modules or dead code. Then record the final structure in `DECISIONS.md`.
