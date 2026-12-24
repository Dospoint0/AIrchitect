# Libraries and existing code

Prefer a well-regarded existing library to writing the same thing from scratch. Writing your own costs tokens and adds code to maintain, usually without adding value. Document every library so readers understand how it is used, even when its own source is hard to read.

First check what the standard library and already-approved project dependencies can do; do not add an overlapping dependency by default. Verify APIs and versions against actual installed packages or official documentation.

**Use a library when**

- writing the same thing well would take much more code or many more tokens than adopting the library, or
- the problem has known pitfalls that a mature library already handles: dates and time zones, parsing, cryptography, retries, numerical work.

**Write it yourself when**

- the need is a few lines, and the library would pull in a large dependency tree for it,
- the library would cause a meaningful slowdown on a hot path, or
- no library meets the quality bar below.

**Quality bar.** Choose on quality, not just on whether it does the job:

| Check | What to look for |
| --- | --- |
| Adoption | Widely used in its ecosystem (downloads, dependents, stars) |
| Maintenance | A release or active commits in the last \~12 months; issues get answers |
| Reputation | Recommended in official docs or by well-known projects; not just popular |
| Documentation | Clear API docs and examples |
| Security | No known unpatched vulnerabilities |
| License | Compatible with the project (check MAP.md overrides) |
| Weight | Size and dependencies reasonable for what you use |

**Approval.** If an existing library covers the task or a library is on the "Pre-approved" list in `MAP.md`, use it as appropriate. For any other library, include it in your batched escalation (see `escalation.md`). Compare viable existing-library, new-library and own-code options neutrally, with quality-bar evidence and concrete implementation/maintenance costs. Identify unknowns rather than inventing evidence.

**Documenting libraries.** Keep a `LIBRARIES.md` at the repo root, with one entry per library:

```markdown
## babel (2.16)
What it does for us: currency and number formatting
Used in: billing/, reports/
What we use: format_currency, format_decimal
Why this one: <the owner's decision, or a link to DECISIONS.md>
Gotchas: needs a locale string such as "en_US"; defaults differ by version
Docs: <link to the official docs>
```

Also:

- List the libraries a module uses under "Libraries used" in its `SUMMARY.md`.
- Where a library call is not self-explanatory, add a one-line comment at the call site saying what it does here. Example: `# babel: formats cents as "$1,234.50" in the user's locale`.
- Do not edit a library's own code. If a library needs patching, that is an architectural decision.
