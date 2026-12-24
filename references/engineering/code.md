# Structure and code

- **High cohesion, low coupling.** One meaningful operation per function, related code per file, one responsibility per module. Keep together code that is understood and changed together. The word "and" alone is not a reason to split.
- Split or regroup to improve responsibilities and navigation, not for size alone. Avoid unrelated accretion, needless wrappers/abstractions, speculative generalization and catch-alls (`utils`, `misc`, `common`, `helpers`).
- Use meaningful names, existing conventions, clear contracts and explicit errors rather than silent fallbacks.
- Size prompts, not limits: ~40 lines/function, ~300/file, ~10 files/module. Keep cohesive or performance-critical long code; group large modules into sub-modules as needed. Measure hot paths before/after restructuring.
- Modules interact only through declared public interfaces; no internal imports or dependency cycles. Internal restructuring is your call; moving responsibilities or changing interfaces needs approval.
- No unrelated features, formatting sweeps or refactors. Check references and delete code made dead by your change. Record unrelated findings unless fixing them is necessary or authorized.
- Reproduce bugs, fix root causes in the owning module, retain regression tests where a suite exists. Never hide failures or weaken tests to pass.
- Check existing project dependencies and the standard library before adding a dependency. New non-pre-approved libraries require owner approval.

## Documentation is part of the code

Write for humans new to the project; summarize contracts and purpose, not implementation.

- Map top-level modules; nested summaries provide detail. Rough targets: map ~100 lines, summary ~40. Never omit useful facts or split cohesive modules solely for length.
- Index files over ~100 lines (shorter when useful), using symbols, not line numbers. All new/changed functions, even private, have concise In / Out / Why; include side effects/errors if present. Explain intent, not mechanics.
- Sync affected docs: function -> doc/index; file -> module file list; responsibility/interface/dependency -> summary and parent map when affected; library -> summary and `LIBRARIES.md`; gotcha -> summary. Leave unrelated docs alone.
- Mark planned interfaces PLANNED and provisional work PROVISIONAL; use the prescribed template for new docs; consult its guide if the format is not already known.
