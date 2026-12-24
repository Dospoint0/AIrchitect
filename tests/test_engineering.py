"""Exercise engineering workspace setup in disposable projects."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
from engineering import check_paths


class Conflicts(unittest.TestCase):
    def setUp(self):
        """In fresh test. Out isolated project to protect real workspace files."""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.files = {Path("docs/rules.md"): b"policy"}

    def test_symlink(self):
        """In linked folder. Expect refusal to avoid writing outside the project."""
        (self.root / "docs").symlink_to(self.root.parent)
        self.assertTrue(list(check_paths(self.root, self.files, [])))

    def test_case_collision(self):
        """In mixed-case sibling. Expect refusal even on case-sensitive filesystems."""
        (self.root / "Docs").mkdir()
        self.assertTrue(list(check_paths(self.root, self.files, [])))

    def test_tracked_but_missing(self):
        """In deleted tracked file. Expect refusal to protect pending deletion."""
        self.assertTrue(list(check_paths(self.root, self.files, ["docs/rules.md"])))

    def test_existing(self):
        """In changed local policy. Expect a conflict without modifying the policy."""
        (self.root / "docs").mkdir()
        target = self.root / "docs/rules.md"
        target.write_bytes(b"custom")
        self.assertTrue(list(check_paths(self.root, self.files, [])))
        self.assertEqual(target.read_bytes(), b"custom")

    def test_pending_deletion(self):
        """In real index with missing file. Expect an owner decision before setup."""
        from engineering import project_index
        subprocess.run(["git", "init", "-q", self.root], check=True)
        (self.root / "docs").mkdir()
        target = self.root / "docs/rules.md"
        target.write_bytes(b"policy")
        subprocess.run(["git", "-C", self.root, "add", "docs/rules.md"], check=True)
        target.unlink()
        self.assertTrue(list(check_paths(self.root, self.files, project_index(self.root))))
        self.assertFalse(target.exists())


class Routing(unittest.TestCase):
    def test_entry_in_project(self):
        """In disposable deployment. Check all entry links using the ICM walker."""
        import shutil
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(SKILL / "references/engineering", root / "agent-docs")
            for file in (SKILL / "assets/engineering").glob("*.md.in"):
                shutil.copyfile(file, root / file.stem)
            subprocess.run([sys.executable, "-I", SKILL / "scripts/links.py", root],
                           check=True)


class Installation(unittest.TestCase):
    def test_independent_files_first(self):
        """In disputed guide. Install independent records and hold dependent entry."""
        from engineering import partition, create_missing
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "rules.md").write_bytes(b"owner")
            files = {Path("rules.md"): b"new", Path("TODO.md"): b"notes",
                     Path("AGENTS.md"): b"router"}
            additions, issues = partition(root, files, [])
            self.assertTrue(issues)
            self.assertEqual(create_missing(root, additions), [])
            self.assertEqual((root / "rules.md").read_bytes(), b"owner")
            self.assertEqual((root / "TODO.md").read_bytes(), b"notes")
            self.assertFalse((root / "AGENTS.md").exists())

    def test_git_preview_apply_repeat(self):
        """In temporary repo. Verify preview, local privacy, repeat runs and conflicts."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", root], check=True)
            command = [sys.executable, "-I", SKILL / "scripts/engineering.py", root]
            exclude = root / ".git/info/exclude"
            original = exclude.read_bytes() if exclude.exists() else None
            subprocess.run(command, check=True, capture_output=True)
            self.assertFalse((root / "AGENTS.md").exists())
            self.assertEqual(original, exclude.read_bytes() if exclude.exists() else None)
            command.append("--apply")
            subprocess.run(command, check=True, capture_output=True)
            self.assertTrue((root / "AGENTS.md").exists())
            self.assertFalse((root / "SUMMARY.md").exists())
            self.assertFalse(subprocess.check_output(["git", "-C", root, "status", "--short"]))
            before = exclude.read_bytes()
            subprocess.run(command, check=True, capture_output=True)
            self.assertEqual(before, exclude.read_bytes())
            (root / "MAP.md").write_text("custom")
            (root / "TODO.md").unlink()
            result = subprocess.run(command, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"MAP.md", result.stderr)
            self.assertTrue((root / "TODO.md").exists())
            self.assertEqual((root / "MAP.md").read_text(), "custom")
