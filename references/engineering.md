# Engineering workspaces

Use this workflow for software projects. Keep an audit read-only unless the owner requests changes. Scope discovery to the task. Inspect existing instructions, decisions, conventions, Git status and relevant entry points first. Avoid generated, vendored and build trees.

## Set up independent files first

From the skill folder preview with `python3 -I scripts/engineering.py /path/to/project`. For requested setup, add `--apply` after inspecting the plan and existing instructions. Without Python, copy [blank starters](../assets/engineering/) without the .in suffix and the [guides](engineering/) into agent-docs/ after following the [Git exclusions](engineering/git.md). Reserve the [module template](../assets/engineering/SUMMARY.md.in) for real modules. Fill the map from verified facts, replace sample routes, and run `python3 -I scripts/links.py /path/to/project`.

Keep the existing source layout. Use `SUMMARY.md` for each real code module, including public interfaces, inputs, behavior, outputs and tests. Use `CONTEXT.md` for workflow stages with explicit inputs, process, outputs and a check. When a stage calls code, link to the module summary. Avoid duplicate contracts.

Inspect the setup plan for dependencies. Install independent missing files before asking about conflicts. Preserve existing instructions, records and contracts. Hold any new route that would rely on disputed guidance. Then send one batch listing the conflicts, dependent files held, and available choices. Resume only affected work after the owner's answers. Do not assume a differing file can be replaced or untracked.

## Route by responsibility and action

Use the [entry template](../assets/engineering/AGENTS.md.in) as the shared minimum. Index existing project rules by path and activity in the [map](../assets/engineering/MAP.md.in). Identify actual responsibilities from the project. Avoid inventing frontend, backend or other layers. Point to exact sections of authoritative sources. Apply all matching scopes, including cross-cutting constraints, regardless of the agent’s role. A missing optional specialty guide does not imply a missing requirement. If a required source cannot be located, stop the affected work and surface the gap.

For example, a frontend agent wiring an approved control reads the UI conventions, relevant design rules, code and verification sections, and the endpoint’s public contract. It can skip database internals. If it discovers that a response field must change, stop at the boundary and route the decision to the owner. After approval, the agent assigned to that change loads the shared schema rules, affected server guidance and consumer checks.

During the walk test, try a single-module change and a cross-boundary change. Verify that the first avoids unrelated guidance and the second discovers every newly applicable rule before editing. Confirm that a delegate can do both from the [brief](engineering/sub-agents.md).

## Owner decisions

When instructions, contracts, conventions or proposed changes conflict, show the owner the affected paths, both requirements, consequences and viable options without a preferred answer. Never resolve a conflict by silently picking one rule, replacing a file, or delegating the decision. Obtain the owner's choice before the dependent action. Batch related questions and continue independent work. Record the answer once in the authorized decision log and link to it.

The owner decides architecture, public boundaries, dependency direction, new dependencies, data models, design, wording and assets. Preserve existing approvals. Agents handle implementation within those boundaries. Use only owner-supplied assets. Keep logic separate from presentation.

## Work on a change

1. Locate the owning responsibility and follow only relevant edges to callers, tests and dependencies. Check actual code against documentation. Mark unknowns explicitly.
2. Establish a baseline and reproduce bugs. Separate structural work from behavior changes. For a migration, inventory referrers, present the proposed layout and migration plan, obtain approval and add characterization tests first.
3. Keep related code together. Use meaningful names, public interfaces and explicit errors. Measure performance-sensitive paths before and after restructuring.
4. Keep symbol indexes for long files and document changed functions with In, Out, Why, side effects and errors. Update affected contracts and dependency records with the change.
5. Run focused tests and relevant broader checks. Inspect the diff and report evidence, unavailable checks, gaps and open decisions. A failed check blocks dependent steps. Only the owner can defer work.

## Walk test

Choose a real change. From the entry file, find the responsible module and its contract in two more reads. Trace one public symbol to a caller and a test. Verify that the documented command exists. Check that an undecided boundary change stops for the owner and unrelated work can continue. Confirm the status of interrupted work from the project records without inferring approval from silence.
