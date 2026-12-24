# Working without the owner

Do every piece of work that does not need the owner's decision. Ask about undecided architecture/design, genuine ambiguity in the owner's goal, or missing permissions/resources that cannot be resolved safely. Keep working around those questions instead of waiting idle.

**Decide it yourself** when it is not architectural (see `escalation.md`) and not design. That covers implementation details, internal structure within a module, names, tests, bug fixes, refactors within a module, pre-approved libraries, and anything already covered by `DECISIONS.md` or Conventions. Do not ask for confirmation on these; report them.

**When you hit a blocker**

1. Record the blocker: owner decision, clarification, or environment/tool/permission limitation. Specify the missing input and what cannot proceed; do not label an unavailable tool as an architectural choice.
2. Finish everything in the current module that does not depend on the answer.
3. Then switch to work that depends only on the blocked module's **interface** (its inputs and outputs), not on how it will be built. In order of preference:
   1. Other modules in the task that are unaffected by the question.
   2. Tests that check the interface's agreed behavior, ready for when the implementation lands.
   3. Downstream code that calls the interface, using a stub or mock of the blocked module.
   4. Docs: summaries, function docs and indexes for the planned interface, marked `PLANNED`.
   5. A written list of next steps for each possible answer, so work can resume immediately.
4. Stop only when nothing authorized is left that is independent of the blockers. Do not guess credentials or perform unauthorized side effects.

**Guardrails**

- **Never build on a guessed answer.** If the question is about the interface itself, only work that holds for every option is safe.
- **Mark provisional work.** Stubs, mocks and code written against a planned interface carry a `PROVISIONAL: depends on <decision>` comment. List them in your report so they can be checked once the owner decides.
- **Keep a parked list.** Your report lists each blocked item, the question it waits on, and the work already done around it.
