"""Preview engineering documentation and install missing files on request."""
# Index: git, check_paths, project_index, partition, create_missing,
# templates, local_exclusions, install, main
import argparse
from pathlib import Path
import subprocess
import sys


def git(root, *args):
    """In worktree and arguments. Out Git output. Raise on unexpected Git errors."""
    return subprocess.check_output(["git", "-C", root, *args], text=True).strip()


def check_paths(root, files, tracked):
    """In target paths and tracked names. Yield conflicts before any writes."""
    tracked_names = {name.casefold() for name in tracked}
    for relative, content in files.items():
        current = root
        for part in relative.parts:
            if current.is_dir():
                variants = [p.name for p in current.iterdir()
                            if p.name != part and p.name.casefold() == part.casefold()]
                if variants:
                    yield f"{relative} conflicts with {variants}"
                    break
            current /= part
            if current.is_symlink():
                yield f"{relative} crosses symlink {current}"
                break
            if current.exists() and current != root / relative and not current.is_dir():
                yield f"{relative} blocked by {current}"
                break
        else:
            if relative.as_posix().casefold() in tracked_names:
                yield f"{relative} is tracked"
            elif current.exists() and (not current.is_file() or current.read_bytes() != content):
                yield f"{relative} has existing project content"


def project_index(root):
    """In project. Out tracked paths or None for a plain directory. Refuse nested targets and linked worktrees."""
    tracked = None
    if (root / ".git").exists():
        if Path(git(root, "rev-parse", "--show-toplevel")).resolve() != root:
            raise ValueError("Use the project root")
        if git(root, "rev-parse", "--git-dir") != git(root, "rev-parse", "--git-common-dir"):
            raise ValueError("Use the main checkout for local documentation")
        tracked = git(root, "ls-files", "-z").split("\0")
    elif any((parent / ".git").exists() for parent in root.parents):
        raise ValueError("Nested project inside a repository. Resolve project scope with owner.")
    return tracked


def partition(root, files, tracked):
    """In proposed files and index. Out independent additions and owner decisions."""
    additions, conflicts = {}, []
    for path, data in files.items():
        issues = list(check_paths(root, {path: data}, tracked))
        if issues:
            conflicts.extend(issues)
        elif not (root / path).exists():
            additions[path] = data
    entry = Path("AGENTS.md")
    if conflicts and entry in additions:
        del additions[entry]
        conflicts.append("AGENTS.md held until the owner reviews the conflicting files")
    return additions, conflicts


def create_missing(root, additions):
    """In approved independent additions. Write exclusively and return write conflicts."""
    problems = []
    for path, data in sorted(additions.items(), key=lambda item: item[0] == Path("AGENTS.md")):
        if problems and path == Path("AGENTS.md"):
            problems.append("AGENTS.md held because installation was incomplete")
            continue
        try:
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                stream.write(data)
            print("Created", path)
        except OSError as error:
            problems.append(f"{path}: {error}")
    return problems


SKILL = Path(__file__).resolve().parents[1]


def templates():
    """In bundled starters. Out destination bytes, reserving SUMMARY for real modules."""
    files = {Path(p.stem): p.read_bytes()
             for p in (SKILL / "assets/engineering").glob("*.md.in")
             if p.stem != "SUMMARY.md"}
    for guide in (SKILL / "references/engineering").glob("*.md"):
        files[Path("agent-docs") / guide.name] = guide.read_bytes()
    if not files.get(Path("AGENTS.md")) or not files.get(Path("agent-docs/code.md")):
        raise ValueError("Incomplete engineering assets")
    return files


def local_exclusions(root, files):
    """In Git root and planned docs. Append missing local rules before writing files."""
    exclude = root / git(root, "rev-parse", "--git-path", "info/exclude")
    if exclude.is_symlink() or exclude.parent.is_symlink():
        raise ValueError("Review linked Git exclusion path with owner")
    exclude.parent.mkdir(exist_ok=True)
    current = exclude.read_bytes().splitlines() if exclude.exists() else []
    rules = {p.name for p in files if len(p.parts) == 1} | {"agent-docs/", "SUMMARY.md"}
    missing = [r.encode() for r in sorted(rules) if r.encode() not in current]
    if missing:
        with exclude.open("ab") as stream:
            stream.write(b"\n# ICM local engineering documents\n" + b"\n".join(missing) + b"\n")


def install(root, apply):
    """In target and write flag. Preview or create independent docs, returning conflicts."""
    if not root.is_dir() or root == SKILL:
        raise ValueError("Choose an existing project directory outside the skill")
    tracked = project_index(root)
    files = templates()
    additions, issues = partition(root, files, tracked or [])
    if not apply:
        for path in sorted(additions):
            print("Would create", path)
        print("Preview only. Use --apply to install.")
        return issues
    if tracked is not None:
        local_exclusions(root, files)
        for path in list(additions):
            if subprocess.run(["git", "-C", root, "check-ignore", "-q", "--", path]).returncode:
                issues.append(f"{path} is not locally excluded")
                del additions[path]
        if issues:
            additions.pop(Path("AGENTS.md"), None)
    else:
        print("No Git repository. Run setup again after git init, before staging.")
    return issues + create_missing(root, additions)


def main():
    """In CLI options. Exit 0 on success, 1 on owner conflicts, 2 on setup errors."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--apply", action="store_true", help="write independent files")
    args = parser.parse_args()
    try:
        issues = install(args.project.resolve(), args.apply)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    if issues:
        print("Owner review required:", *issues, sep="\n- ", file=sys.stderr)
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
