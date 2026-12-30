"""Run with: python3 -m unittest discover tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/codebase-atlas/scripts/check_refs.py"


class CheckRefsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo, self.out = Path(temp.name, "repo"), Path(temp.name, "out")
        self.out.mkdir()
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "src/app.py").write_text("import os\n\ndef start():\n    return os.name\n")
        self.git("init", "-q")
        self.git("remote", "add", "origin", "https://github.com/acme/app.git")
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "init")
        sha = self.git("rev-parse", "HEAD").strip()
        self.base = f"https://github.com/acme/app/blob/{sha}"

    def git(self, *args):
        return subprocess.run(["git", "-C", self.repo, *args], check=True, capture_output=True, text=True).stdout

    def check(self, text, name="roadmap.md"):
        (self.out / name).write_text(text)
        run = subprocess.run(
            [sys.executable, "-I", SCRIPT, "--offline", "--repo", self.repo, self.out],
            capture_output=True, text=True,
        )
        return run.returncode, run.stdout

    def test_accepts_correct_references(self):
        code, output = self.check(
            f"[`start`]({self.base}/src/app.py#L3) [src]({self.base.replace('blob', 'tree')}/src) `src/app.py:3`"
        )
        self.assertEqual(code, 0, output)
        self.assertIn("3 code references", output)
        self.assertIn("0 errors, 0 notes", output)

    def test_reports_each_kind_of_broken_reference(self):
        cases = {
            f"[x]({self.base}/src/gone.py)": "does not exist at",
            f"[x]({self.base}/src/app.py#L99)": "has 4 lines",
            f"[`stop`]({self.base}/src/app.py#L3)": "`stop` is not in",
            "[x](https://github.com/acme/app/blob/deadbeef00/src/app.py)": "is not in the repo",
            "[lesson](lessons/01.md)": "lessons/01.md does not exist",
            "`src/app.py:50`": "has 4 lines",
        }
        for text, expected in cases.items():
            with self.subTest(text):
                code, output = self.check(text)
                self.assertEqual(code, 1, output)
                self.assertIn(expected, output)

    def test_notes_a_symbol_on_another_line(self):
        code, output = self.check(f"[`start`]({self.base}/src/app.py#L4)")
        self.assertEqual(code, 0, output)
        self.assertIn("NOTE", output)

    def test_does_not_read_an_address_as_a_file(self):
        code, output = self.check("The server listens at `127.0.0.1:8080`.")
        self.assertEqual(code, 0, output)
        self.assertIn("0 code references", output)

    def test_ignores_code_blocks_and_learner_notes(self):
        self.check("[x](missing.md)", "notes.md")
        code, output = self.check("```\n[x](missing.md)\n```\n")
        self.assertEqual(code, 0, output)


if __name__ == "__main__":
    unittest.main()
