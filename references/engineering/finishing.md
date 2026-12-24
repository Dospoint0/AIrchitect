# Finishing a task: report and checklist

## End-of-task report

End every task with a short report, so the owner can review the change and see whether the summaries are working.

```markdown
Done: <one line>
Read: MAP.md, billing/SUMMARY.md, invoices.py (index + apply_discount); whole source files: none
Changed: billing/pricing_rules.py (new apply_bulk_discount)
Restructured: split invoices.py -> invoices.py + invoice_status.py (no behavior change)
Docs updated: billing/SUMMARY.md, both file indexes
Summary gaps found: billing/SUMMARY.md did not mention rounding; added
Verification: pytest tests/billing (12 passed); full suite not run (reason)
Open decisions: none | see "Decision needed" above
Parked: billing/refunds (waits on refund storage decision); tests + stub done
Provisional: api/refunds.py (PROVISIONAL: depends on refund storage)
Placeholders: ui/invoices/list_placeholder.tsx
```

The "Read" line shows the owner what context the task needed; name the relevant paths/symbols, distinguish whole source files, and identify unnecessary cross-module navigation or summary gaps. Keep it concise. Include failed or unavailable checks, distinguish pre-existing failures, and say whether completion criteria were met. Do not claim a test passed unless it ran and passed. Omit inapplicable report fields.

## Checklist

Use the applicable items before reporting a task as done. This is an internal checklist, not a second report.

- [ ] I navigated selectively, skipped redundant discovery when locations were known, checked relevant contracts and references, and avoided unnecessary reads.
- [ ] New code sits in the module and file whose summary describes that work.
- [ ] Units remain cohesive; any necessary restructuring was separately verified. I did not split for size alone, add speculative indirection or expand scope.
- [ ] No new catch-all files or folders.
- [ ] Every function I added or changed has In / Out / Why.
- [ ] Affected indexes (where required/present), summaries and map entries match the code.
- [ ] No module uses another module's internals.
- [ ] Every open architectural question went to the owner as neutral options, with no recommendation.
- [ ] Decisions the owner made are recorded in `DECISIONS.md`.
- [ ] I wrote the end-of-task report.
- [ ] Bugs were fixed at the root cause, with a reproducing test where the module has tests; verification and limitations are reported.
- [ ] Dead code left by my change is deleted.
- [ ] Performance-critical code was measured before and after any restructure.
- [ ] Any new library meets the quality bar, was pre-approved or escalated, and is in `LIBRARIES.md`.
- [ ] With sub-agents: each stayed within its authorized code/test paths, and only the main agent edited the shared files (`MAP.md`, `DECISIONS.md`, `LIBRARIES.md`, `BACKLOG.md`, `TODO.md`, `DEFERRED.md`).
- [ ] I made no design, UI or UX choices. Logic modules contain no styling, layout or user-facing text, and every placeholder UI is marked and listed.
- [ ] I did all the work that did not need a decision, including interface-level work around blockers, and marked anything provisional.
- [ ] Every TODO note I triaged is quoted in a `BACKLOG.md` entry, and finished tasks are under "Done" with how "Done when" was checked.
- [ ] For Git work, no agent doc or unrelated user work is staged/committed by me; verified finished modules are committed on the phase branch, or I report why that was not possible.
- [ ] No AI-generated assets were added, and every missing asset is a marked placeholder.
