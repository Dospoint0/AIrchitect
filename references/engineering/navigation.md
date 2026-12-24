# Navigation and reading

Every project has four layers of summary above its code. Each layer is short and points to the parts of the next one worth opening.

```
MAP.md          repo root: which modules exist, what each owns, dependencies
  -> pick the module(s)
SUMMARY.md      each module folder: responsibility, public interface, files, gotchas
  -> pick the files
File index      top of larger files (~100+ lines): symbols, one line each
  -> pick the functions
Function doc    on each function: In, Out, Why, side effects or errors
  -> open those functions only
The code        opened only where the layers above pointed

Stop at the first layer that answers your question. Fix inaccurate or missing relevant information.
```

A small fix should usually need the map, one folder summary, one file index and a few functions. It should not need whole files.

## Reading protocol

For discovery, go one layer down at a time. Before reading, decide which question the read answers. Skip redundant discovery layers when the path/symbol is already known; still check the relevant module contract and project conventions.

1. **Consult `MAP.md`.** Choose the top-level modules the task touches. Follow their summaries into sub-modules as needed.
2. **Read the `SUMMARY.md` of each chosen module.** Choose the files that matter. Consult a neighbor's summary/interface when evaluating cross-module impact.
3. **Check the file index when present.** Choose the functions or sections you need. A short file can be read directly.
4. **Read the chosen functions.** Use symbol or line-range reads. Search references, imports, callers/callees and tests to find effects beyond the immediate function; inspect only the relevant results.
5. **Read a whole file when justified:** a short cohesive file, editing a broadly coupled unit, restructuring, or an absent/incorrect index. Correct relevant inaccurate indexes.

Rules:

- Search by symbol name (e.g. grep/rg, editor, language-server references) rather than scrolling through files. Indexes list names so this works. Use targeted results and bounded excerpts; avoid dumping logs or trees. Reuse unchanged information already in context.
- Never read the whole codebase or a whole module to "get context". If a summary is incomplete, search the relevant code and repair only the affected facts. Report the gap; do not undertake a project-wide audit unless asked.
- Do not read generated, vendored or build-output folders. `MAP.md` lists them under "Do not read".
- If a summary and the code disagree, trust the code. Then fix the summary.

To install, run, test or lint, use the commands in the "Commands" section of `MAP.md`. If a command is missing, a placeholder or wrong, inspect relevant configs/manifests to verify it and update the map.
