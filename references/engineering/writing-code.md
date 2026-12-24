# Writing, restructuring and fixing code

Before writing code, decide where it belongs. Then decide whether the current structure can take it cleanly.

**Where new code goes**

- If it belongs to an existing module's responsibility, put it in that module, in the file whose index already describes that kind of work.
- If it fits no existing file, add a new file to that module. Give it a name that says what it does, such as `invoice_totals.py` rather than `helpers.py` or `utils2.py`.
- If it fits no existing module, it is a new responsibility. Adding a module counts as an architectural decision (see `escalation.md`), unless the owner has already approved it for this task.
- Never create catch-all files or folders (`utils`, `misc`, `common`, `helpers`). Shared code goes in a module named for what it does, such as `date_formatting/`.

**Remove dead code.** When your change leaves a function, code file or unreachable code branch unused, verify references/dependents and delete it in the same change. Do not comment it out or leave it "just in case"; version control keeps the history.

**Size guidelines, not limits**

| Unit | Rough guideline | What it should prompt |
| --- | --- | --- |
| Function | \~40 lines | Check whether it does more than one thing. |
| File | \~300 lines | Check whether it has picked up a second concern. |
| Module folder | \~10 files | Consider grouping files into sub-modules. |

Size alone is never a reason to split. The test is cohesion, clear ownership, readability and ease of navigation. Keep related behavior together when it is usually read and changed together. Avoid wrappers, forwarding methods and layers of indirection that do not provide a useful boundary. A compound description alone does not justify splitting.

- **Long is fine when the problem is long.** A tuned algorithm, a parser or a state machine can be long. Keep it in one piece if that is the clearest or fastest form. Make it readable with section comments inside it and a full index at the top of the file.
- **Never trade speed for structure.** Do not split code, add indirection, or add calls in a hot path just to meet a guideline when that would cause a meaningful slowdown. If you are unsure whether it would, measure or ask.
- **Big modules are fine.** A module that is effectively a project in its own right can hold many files. Organizing its files into sub-folders is your call, as long as its public interface stays the same; splitting it into separate modules is architectural. Group them into sub-modules, each with its own `SUMMARY.md`. The parent `SUMMARY.md` then acts as that module's `MAP.md`.

**When to restructure instead of patching**

Consider a necessary restructure when any of these is true:

- The unit is hard to understand or navigate, and splitting or regrouping makes responsibilities clearer without meaningful slowdown.
- The change would give a unit a second concern.
- The same logic would now exist in two places.
- The fix introduces a genuinely separate concern or relies on avoidable workarounds. A legitimate cohesive sequence of operations is not a reason to split.

**How to restructure safely**

1. Restructure first, as its own step. Move and split the code with no change in behavior. Run relevant tests before and after; they must pass unchanged. For a small internal restructure without a test suite, perform proportionate behavior checks and report the limitation. Major migrations require characterization tests first (see `adopting-code.md`).
2. Then make the requested change on the new structure.
3. Keep these as separate commits, or as clearly separate sections in your report, so the owner can review each on its own.

**Scope guard:** necessary restructuring inside one module is your call. Do not restructure unrelated code or add speculative abstractions; record unrelated findings instead. Restructuring that moves responsibilities between modules, adds or removes a module, or changes a module's public interface is an architectural decision. Escalate it.

**Fixing bugs**

1. Reproduce the bug first, with a test where the module has tests, or with exact steps where it does not.
2. Find the root cause. Do not hide the symptom with special cases, silent fallbacks or retries. If a mitigation rather than a root-cause fix is necessary, label it and explain the unresolved cause.
3. Fix it in the module that owns the faulty behavior, even if the symptom showed up somewhere else.
4. Keep the reproducing test, so the bug cannot come back unnoticed.
5. If the bug came from something non-obvious, add one line to that module's "Gotchas".

## Module boundaries

Modules talk to each other only through their declared public interface. This is what lets you change one module after reading only its summary and its neighbors' interfaces.

- Each `SUMMARY.md` lists its public interface. Everything else in the module is internal.
- Do not import another module's internal functions, even when doing so would be convenient. If you need one, that is an interface change; escalate it.
- Dependencies point one way. If module A depends on B, B must not depend on A. A new cycle is an architectural decision.
- Each `SUMMARY.md` says what the module is **not** responsible for. Check that line before adding code to a module.
