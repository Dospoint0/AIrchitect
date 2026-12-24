# Documentation templates and keeping docs in sync

Use these templates when creating or updating the relevant documentation. Read only the section needed. Keep the format consistent so summaries are easy to scan. Keep each entry to one line unless the template says otherwise. Examples are in Python. Use the comment format named under "Language and comments" in the project's MAP.md, such as JSDoc for TypeScript or doc comments for Rust. The fields stay the same in every language.

**1. `MAP.md` (repo root)**

```markdown
# <Project name>
What it is: <one sentence>
How it runs: <entry point(s), e.g. `app/main.py` starts the server>
Language and comments: Python 3.12; docstrings with In / Out / Why

## Commands
- Install: `pip install -r requirements.txt`
- Run: `python -m app`
- Test all: `pytest` | one module: `pytest tests/billing`
- Lint / format: `ruff check . && ruff format .`
- Default branch: `main`

## Modules (top-level)
| Folder | Responsible for | Depends on |
|---|---|---|
| `billing/` | Invoices, totals, payment status | `customers/`, `db/` |
| `customers/` | Customer records and lookup | `db/` |

## Common tasks -> where to start
- Change how invoices are calculated -> `billing/SUMMARY.md`
- Add a new API endpoint -> `api/SUMMARY.md`

## Glossary
- Invoice: one bill to one customer; has many line items
- Run: one execution of a scheduled job (not a process)

## Conventions (decided by the owner; see DECISIONS.md)
- Errors: raise typed exceptions; catch only at the API layer
- Money: integer cents everywhere
- Config: environment variables, read once in `config/`

## Pre-approved (no need to ask)
- Libraries: requests, pydantic, pytest
- Patterns: dataclasses for plain records

## Do not read
`node_modules/`, `dist/`, `migrations/generated/`

## Project overrides
<any changes to the AGENTS.md defaults, or "none">
```

**2. `SUMMARY.md` (each module folder)**

```markdown
# billing/
Responsible for: creating invoices, computing totals, tracking payment status.
Not responsible for: sending emails (see `notifications/`), storing customers.
How it works: <2-4 lines, e.g. "API calls `create_invoice`, which pulls line
items, applies `pricing_rules`, and saves through `db/`.">

## Public interface (other modules may call only these)
- `create_invoice(customer_id, items) -> Invoice`
- `mark_paid(invoice_id) -> None`

## Files (and sub-modules, if any)
| File or sub-module | Holds |
|---|---|
| `invoices.py` | Create, load and update invoices |
| `pricing_rules.py` | Discounts, tax, rounding |

## Depends on
`customers/` (lookup), `db/` (persistence)

## Libraries used
- `babel`: currency formatting (`format_currency` only). See LIBRARIES.md.

## Performance-critical
- `apply_pricing_rules` runs once per line item on bulk imports (~1M rows).
  Do not restructure without measuring before and after.

## Gotchas
- Totals are stored in cents (integers). Never use floats.

## Tests
`tests/billing/`, run with `pytest tests/billing`
```

**3. File index (top of every file over \~100 lines)**

```python
"""
invoices.py: create, load and update invoices.

INDEX
  create_invoice   build an invoice from line items and save it
  load_invoice     fetch one invoice by id
  apply_discount   reduce the total by a rule from pricing_rules
  _round_cents     internal: round to whole cents

NOTES
  All money values are integer cents.
"""
```

List symbol names, not line numbers. Line numbers go stale with every edit; names can be searched. Index short files only if useful for navigation; otherwise read the short file directly. For an indexed file, keep the symbol list accurate.

**4. Function doc (every function, private ones included)**

```python
def apply_discount(invoice, rule):
    """
    In:   invoice (Invoice), rule (DiscountRule)
    Out:  new Invoice with reduced total; the input is not changed
    Why:  discounts must be applied before tax (see pricing_rules.apply_tax)
    Side effects / errors: raises ValueError if the rule has expired
    """
```

Function-doc rules:

- **In / Out / Why are required.** Add "Side effects / errors" only when there are some.
- **Why explains the reason, not the mechanics.** "Loops over items" is noise. "Must run before tax because…" is useful.
- **Two to five lines** is a guideline. For trivial functions keep the required fields terse; do not repeat implementation details. Complex contractual details can justify more. Use section comments in long cohesive functions when helpful.
- **Inline comments are for the non-obvious only.** Explain a workaround or a surprising choice, never what the code plainly says.

**Keep summaries short.** Summaries only save tokens while they stay small. When a summary grows past these sizes, remove duplication and consider using nested summaries for existing sub-modules. The root map lists top-level responsibilities, not every nested folder. These are soft targets: keep important contracts and gotchas even if longer. Split a module only for a genuinely distinct responsibility, with owner approval.

| Summary | Rough cap |
| --- | --- |
| `MAP.md` | \~100 lines (one screen per section) |
| `SUMMARY.md` | \~40 lines |
| File index entry | 1 line |
| Function doc | 2–5 lines |

## Keeping docs in sync

Update the docs in the same change as the code. A task is not finished while any summary describes code that no longer exists.

| If you… | Update |
| --- | --- |
| Add, rename, remove or change a function's inputs, output or purpose | Its function doc and existing/required file index |
| Add, rename, split or remove a file | The owning module's `SUMMARY.md` file table |
| Change what a module does, its public interface or its dependencies | `SUMMARY.md` and its parent summary/map if that entry changed |
| Add or remove a module | Parent `SUMMARY.md` or root `MAP.md`, as appropriate |
| Discover a gotcha that cost you time | The module's `SUMMARY.md` "Gotchas" |

Also: when you add or remove a library, update `LIBRARIES.md` and the module's "Libraries used". When you change code listed as performance-critical, check that its note is still accurate.

Optional automated check: a small script, run in CI or a pre-commit hook, can compare each file index with the functions actually defined in the file and flag any mismatch. Whether to add one is the owner's call; see `escalation.md`.
