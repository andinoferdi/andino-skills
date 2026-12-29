"""The andino command runs the code of the clone it is used in, not a stale installed copy."""

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from ai_rules import launcher

ROOT = Path(__file__).resolve().parents[2]
# What the console script pip generates does.
SCRIPT = "import sys; from ai_rules.launcher import main; sys.exit(main())"


class LauncherTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.site = self.root / "site-packages"
        shutil.copytree(ROOT / "src/ai_rules", self.site / "ai_rules",
                        ignore=shutil.ignore_patterns("__pycache__", "bundles"))
        # A clone whose code differs from the installed copy: it reports its arguments, exits 7.
        self.clone = self.root / "clone"
        package = self.clone / "src/ai_rules"
        (package / "catalog/data").mkdir(parents=True)
        (package / "catalog/data/capabilities.json").write_text("{}", encoding="utf-8")
        (package / "__init__.py").write_text("", encoding="utf-8")
        (package / "__main__.py").write_text(
            "import json, sys\nprint('CLONE CODE', json.dumps(sys.argv[1:]))\nsys.exit(7)\n", encoding="utf-8")
        (self.clone / "skills/focus").mkdir(parents=True)
        (self.clone / "skills/focus/SKILL.md").write_text("---\nname: focus\n---\n", encoding="utf-8")

    def run_python(self, *command, cwd, path=None):
        env = dict(os.environ, PYTHONPATH=os.pathsep.join(
            str(item) for item in (path or [self.site])), PYTHONUTF8="1")
        return subprocess.run([sys.executable, *command], cwd=cwd, env=env, text=True, encoding="utf-8",
                              capture_output=True, timeout=60)

    def test_stale_installed_copy_runs_the_code_of_the_clone(self):
        result = self.run_python("-c", SCRIPT, "setup", "--profile", "two words", cwd=self.clone / "skills")
        self.assertIn('CLONE CODE ["setup", "--profile", "two words"]', result.stdout, result.stderr)
        self.assertEqual(7, result.returncode)

    def test_a_file_in_the_current_folder_is_not_imported(self):
        folder = self.clone / "skills/focus"
        (folder / "json.py").write_text("print('SHADOWED')\n", encoding="utf-8")
        result = self.run_python("-P", "-c", SCRIPT, "setup", cwd=folder)
        self.assertIn('CLONE CODE ["setup"]', result.stdout, result.stderr)
        self.assertNotIn("SHADOWED", result.stdout)

    def test_ctrl_c_waits_for_the_clone_to_finish_its_cleanup(self):
        # Ctrl+C reaches both processes; the clone prints its message and returns 130.
        process = Mock()
        process.wait.side_effect = [KeyboardInterrupt, 130]
        with contextlib.chdir(self.clone), patch.object(launcher.subprocess, "Popen", return_value=process):
            self.assertEqual(130, self.interrupted_main())
        process.kill.assert_not_called()

    def interrupted_main(self):
        try:
            return launcher.main(["setup"])
        except KeyboardInterrupt:
            return "parent stopped before the clone finished"

    def test_a_missing_dependency_names_the_command_that_installs_it(self):
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        packages = " ".join(f'"{package}"' for package in project["dependencies"])
        # rich loads with the command line, questionary only when setup asks its first question.
        for module, command, arguments in (("rich", ["-m", "ai_rules"], ["--help"]),
                                           ("rich", ["-c", SCRIPT], ["--help"]),
                                           ("questionary", ["-m", "ai_rules"], ["setup"])):
            with self.subTest(module=module, command=command[0]), tempfile.TemporaryDirectory() as broken:
                Path(broken, f"{module}.py").write_text(
                    f"raise ModuleNotFoundError('No module named {module}', name='{module}')\n", encoding="utf-8")
                result = self.run_python(*command, *arguments, cwd=self.root, path=[broken, ROOT / "src"])
                self.assertEqual(2, result.returncode, result.stderr)
                self.assertIn(f'package {module} is not installed', result.stderr)
                self.assertIn(f"python -m pip install {packages}", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_both_commands_start_at_the_launcher(self):
        scripts = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["scripts"]
        self.assertEqual({"andino": "ai_rules.launcher:main", "ai-rules": "ai_rules.launcher:main"}, scripts)

    def test_outside_a_clone_the_installed_copy_runs(self):
        result = self.run_python("-c", SCRIPT, "--help", cwd=self.root)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("usage: ai-rules", result.stdout)

    def test_an_editable_install_runs_without_a_second_process(self):
        output = io.StringIO()
        with contextlib.chdir(ROOT), contextlib.redirect_stdout(output), \
                patch.object(launcher.subprocess, "Popen", side_effect=AssertionError("second process")), \
                self.assertRaises(SystemExit) as stop:
            launcher.main(["--help"])
        self.assertEqual(0, stop.exception.code)
        self.assertIn("usage: ai-rules", output.getvalue())

    def test_a_release_binary_keeps_its_own_code_inside_a_clone(self):
        result = self.run_python(ROOT / "packaging/entrypoint.py", "--help", cwd=self.clone)
        self.assertIn("usage: ai-rules", result.stdout, result.stderr)
        self.assertNotIn("CLONE CODE", result.stdout)


if __name__ == "__main__":
    unittest.main()
