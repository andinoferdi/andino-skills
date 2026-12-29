"""Outside a clone, andino runs the installer of GitHub main and reads skills from the same commit."""

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ai_rules import launcher

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = "import sys; from ai_rules.launcher import main; sys.exit(main())"
CATALOG = "ai_rules/catalog/data/capabilities.json"
# Stands in for setup on main: reports itself and the commit it would read skills from.
ORIGIN_CODE = """import json, pathlib, subprocess, sys
catalog = json.loads((pathlib.Path(__file__).parent / "catalog/data/capabilities.json").read_text())
repository = catalog["capabilities"][0]["source"]["repository"]
heads = subprocess.check_output(["git", "ls-remote", repository, "refs/heads/BRANCH"], text=True)
print("ORIGIN CODE", "VERSION", json.dumps(sys.argv[1:]), "skills from", heads.split()[0])
sys.exit(7)
"""


class OriginTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "home"
        self.work = self.root / "any folder"
        self.home.mkdir()
        self.work.mkdir()
        self.github = self.root / "github"
        self.github.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.first = self.publish("v1")
        self.site = self.root / "site-packages"
        shutil.copytree(ROOT / "src/ai_rules", self.site / "ai_rules",
                        ignore=shutil.ignore_patterns("__pycache__", "bundles"))
        (self.site / CATALOG).write_text(self.catalog(), encoding="utf-8")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.github), *args], text=True,
                                       stderr=subprocess.PIPE).strip()

    def catalog(self):
        return json.dumps({"capabilities": [{"id": "focus", "ownership": "FIRST_PARTY", "source": {
            "repository": self.github.as_posix(), "branch": "main", "subpath": "skills/focus"}}]})

    def publish(self, version, branch="main"):
        package = self.github / "src/ai_rules"
        (package / "catalog/data").mkdir(parents=True, exist_ok=True)
        (package / "catalog/data/capabilities.json").write_text(self.catalog(), encoding="utf-8")
        (package / "__init__.py").write_text("", encoding="utf-8")
        (package / "__main__.py").write_text(
            ORIGIN_CODE.replace("VERSION", version).replace("BRANCH", branch), encoding="utf-8")
        (self.github / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-m", version)
        return self.git("rev-parse", "HEAD")

    def andino(self, *arguments, **settings):
        env = {key: value for key, value in os.environ.items() if not key.startswith("AI_RULES_")}
        env.update(PYTHONPATH=str(self.site), PYTHONUTF8="1", HOME=str(self.home), USERPROFILE=str(self.home),
                   **settings)
        return subprocess.run([sys.executable, "-P", "-c", SCRIPT, *arguments], cwd=self.work, env=env, text=True,
                              encoding="utf-8", capture_output=True, timeout=60)

    def test_the_newest_main_runs_without_a_reinstall(self):
        result = self.andino("setup", "--profile", "two words")
        self.assertIn(f'ORIGIN CODE v1 ["setup", "--profile", "two words"] skills from {self.first}',
                      result.stdout, result.stderr)
        self.assertEqual(7, result.returncode)
        second = self.publish("v2")
        self.assertIn(f'ORIGIN CODE v2 ["setup"] skills from {second}', self.andino("setup").stdout)

    def test_a_pinned_commit_gives_code_and_skills_of_that_commit(self):
        self.publish("v2")
        result = self.andino("setup", AI_RULES_SOURCE_COMMIT=self.first[:10])
        self.assertIn(f'ORIGIN CODE v1 ["setup"] skills from {self.first}', result.stdout, result.stderr)

    def test_a_source_branch_gives_the_code_of_that_branch(self):
        self.git("checkout", "-b", "feature")
        head = self.publish("from-feature", branch="feature")
        result = self.andino("setup", AI_RULES_SOURCE_BRANCH="feature")
        self.assertIn(f'ORIGIN CODE from-feature ["setup"] skills from {head}', result.stdout, result.stderr)

    def test_an_unknown_pinned_commit_stops_instead_of_running_something_else(self):
        result = self.andino("setup", AI_RULES_SOURCE_COMMIT="abcdef1234")
        self.assertEqual(2, result.returncode)
        self.assertEqual("", result.stdout)
        self.assertIn("ai-rules: AI_RULES_SOURCE_COMMIT abcdef1234 is not in", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_offline_runs_the_last_downloaded_copy_and_says_so(self):
        self.andino("setup")
        self.github.rename(self.root / "unreachable")
        result = self.andino("setup")
        # The stub asks Git for main: the answer still comes from the saved copy.
        self.assertIn(f'ORIGIN CODE v1 ["setup"] skills from {self.first}', result.stdout, result.stderr)
        self.assertIn(f"using the copy downloaded earlier ({self.first[:7]}", result.stderr)

    def test_offline_without_a_download_runs_the_installed_copy_and_says_so(self):
        self.github.rename(self.root / "unreachable")
        result = self.andino("not-a-command")
        self.assertIn("using the installed copy", result.stderr)
        self.assertIn("invalid choice: 'not-a-command'", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_help_does_not_download_anything(self):
        for arguments in ([], ["--help"], ["setup", "--help"]):
            with self.subTest(arguments=arguments):
                result = self.andino(*arguments)
                self.assertIn("usage: ai-rules", result.stdout + result.stderr)
        self.assertFalse((self.home / ".ai-rules").exists())

    def test_ctrl_c_during_the_download_stops_without_a_traceback(self):
        errors = io.StringIO()
        with contextlib.chdir(self.work), contextlib.redirect_stderr(errors), \
                patch.object(launcher.origin, "prepare", side_effect=KeyboardInterrupt):
            try:
                code = launcher.main(["setup"])
            except KeyboardInterrupt:
                code = "not handled"
        self.assertEqual(130, code)
        self.assertIn("nothing changed", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
