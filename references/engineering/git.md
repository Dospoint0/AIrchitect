# Git

Commit once per finished module. Open one pull request per phase. The owner reviews and merges. Only the main agent runs Git commands that commit, push or switch branches. Sub-agents edit authorized paths and report. In a new project, do not assume a repository, existing default branch, remote or credentials. The owner sets up the repository and initial default branch (or explicitly authorizes an exception for bootstrap). Do not create a remote or deploy merely because implementation was authorized.

## Never commit the agent docs

These files stay on the local machine. Never commit, push or attach them to a pull request:

`AGENTS.md`, `agent-docs/`, `MAP.md`, every `SUMMARY.md`, `BACKLOG.md`, `DECISIONS.md`, `LIBRARIES.md`, `TODO.md`, `DEFERRED.md`

File indexes and function docs live inside code files, so they are committed with the code.

- They are listed in `.git/info/exclude`, which leaves no trace in the repo. If they are missing from it, add them:

  ```
  AGENTS.md
  agent-docs/
  MAP.md
  SUMMARY.md
  BACKLOG.md
  DECISIONS.md
  LIBRARIES.md
  TODO.md
  DEFERRED.md
  ```

- Inspect `git status --short` and staged/unstaged diffs before editing and staging. Stage only task-owned paths or hunks, never `git add -A` or `git add .`. If a file contains unrelated edits, do not stage it wholesale. Preserve pre-existing staged work; if isolation is unsafe, stop and ask.
- Before every commit, run `git diff --cached --name-only`. If an agent doc you staged is listed, unstage it with `git restore --staged <file>` (on an unborn branch use an appropriate index-only removal). If the doc or other unrelated work was already staged by the owner, do not alter their index; ask before committing.
- If a target is already tracked, stop that part of setup and report the conflict. Preserve existing shared documentation. Exclusions cannot make tracked content private. Any change of tracking or governing instructions requires explicit owner approval.
- Keep optional generated engineering impact cards under agent-docs/. Protect additional local tool pointers explicitly before writing them.
- Never run `git clean -x` or `git clean -X`. They delete ignored files, which means every agent doc.
- **Gotcha:** excluded files are not in fresh clones or new worktrees. An agent working in a worktree reads and updates the docs in the main checkout, at the path given in its brief. Never recreate them from memory.

## Branches

- Never commit or push to the default branch (named in `MAP.md`, usually `main`).
- One branch per phase: `phase/<number>-<short-name>`, for example `phase/3-bulk-discounts`. If no phase is set, use `phase/<YYYY-MM-DD>`.
- Start from an up-to-date default branch, substituting the branch from `MAP.md` and the chosen phase name: e.g. `git switch main && git pull --ff-only && git switch -c phase/3-bulk-discounts`. Verify the existing branch/remote and do not switch with overlapping dirty changes; reuse an existing phase branch rather than recreating it. If no remote exists, skip pull/push and report that limitation.
- If the default branch moves on, merge it into the phase branch. Do not rebase. Resolve conflicts yourself only when they sit inside one module and the right result is clear. Otherwise stop and ask the owner.
- Work on a deferred entry, if any exists, goes on `deferred/D-<id>-<short-name>`, never on the phase branch.

## Commits

- **Commit when a module is done:** its part of the task is finished, its tests pass and its docs are in sync. One commit per module per task.
- A restructure is its own commit, before the change that uses it (see `writing-code.md`).
- Never commit with failing tests or when required verification could not run. If no test suite exists, verify the task proportionately and report the limitation. Do not weaken checks. Before committing, inspect the actual staged diff and ensure only that module's authorized work is included.
- Message format:

  ```
  billing: apply bulk discounts before tax (B-012)

  Discounts were applied after tax on orders over 100 items.
  ```

  First line: `<module>: <what changed> (<backlog id>)`, under ~70 characters. Body: why, in one to three lines. A restructure says `(no behavior change)` on its first line.
- Never commit secrets, `.env` files, credentials, build output or anything listed under "Do not read" in `MAP.md`.

## Pull requests

- Push the phase branch after each module commit when an authorized remote is configured, so work is backed up and visible. If unavailable, report the local commit without inventing a successful push.
- At the first push, open the phase's pull request as a draft (for example `gh pr create --draft`). If no CLI is available, report the branch name so the owner can open it.
- When every entry in the phase is done or parked, mark the pull request ready for review.
- The description lists: the phase name, each backlog entry with how "Done when" was checked, and the Parked, Provisional, Placeholder and Open decisions lines from the end-of-task reports. Write them out; do not attach the agent docs.
- Never merge, approve or close a pull request. The owner does that.

## Never, unless the owner asks in the current task

- Force-push, or rewrite commits that are already pushed (amend, rebase, reset).
- Delete a branch, local or remote.
- Run `git reset --hard`, `git checkout -- .`, `git restore .`, or `git stash drop`, which throw away work.
