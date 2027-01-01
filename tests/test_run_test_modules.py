"""scripts/run_test_modules.py runs each test module of a folder in its own process."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_test_modules.py"

PASSING = """
    import unittest

    class Sample(unittest.TestCase):
        def test_one(self):
            pass
"""


class RunTestModulesTests(unittest.TestCase):
    def run_modules(self, modules, jobs=2, env=None):
        with tempfile.TemporaryDirectory() as temp:
            for name, body in modules.items():
                Path(temp, name).write_text(textwrap.dedent(body), encoding="utf-8")
            done = subprocess.run([sys.executable, str(SCRIPT), temp, "--jobs", str(jobs)],
                                  capture_output=True, text=True, timeout=60,
                                  env=dict(os.environ, **env) if env else None)
        return done.returncode, done.stdout + done.stderr

    def test_every_module_runs_and_the_total_is_reported(self):
        two_tests = PASSING + "\n        def test_two(self):\n            pass\n"
        code, output = self.run_modules({"test_a.py": PASSING, "test_b.py": two_tests})
        self.assertEqual(0, code, output)
        self.assertIn("PASS: 3 tests in 2 modules", output)

    def test_a_failing_module_fails_the_run_and_shows_its_output(self):
        failing = PASSING.replace("pass", "self.fail('broken on purpose')")
        code, output = self.run_modules({"test_a.py": failing, "test_b.py": PASSING})
        self.assertEqual(1, code, output)
        self.assertIn("broken on purpose", output)
        self.assertIn("FAIL: test_a.py", output)
        self.assertNotIn("PASS:", output)

    def test_a_folder_without_test_modules_fails(self):
        code, output = self.run_modules({"helper.py": "VALUE = 1\n"})
        self.assertEqual(1, code, output)
        self.assertIn("No test modules", output)

    def test_a_module_that_runs_no_test_fails(self):
        code, output = self.run_modules({"test_a.py": PASSING, "test_b.py": "import unittest\n"})
        self.assertEqual(1, code, output)
        self.assertIn("FAIL: test_b.py", output)

    def test_modules_run_at_the_same_time(self):
        # Each module waits for the other's marker file, so a serial run cannot pass.
        body = """
            import time, unittest
            from pathlib import Path

            HERE = Path(__file__).parent

            class Sample(unittest.TestCase):
                def test_meets_the_other_module(self):
                    (HERE / "{mine}").touch()
                    deadline = time.monotonic() + 5
                    while not (HERE / "{theirs}").exists():
                        self.assertLess(time.monotonic(), deadline, "the other module never started")
                        time.sleep(0.05)
        """
        code, output = self.run_modules({"test_a.py": body.format(mine="a", theirs="b"),
                                         "test_b.py": body.format(mine="b", theirs="a")}, jobs=2)
        self.assertEqual(0, code, output)

    @unittest.skipIf(sys.version_info < (3, 12), "unittest --durations needs Python 3.12")
    def test_the_slowest_tests_are_listed(self):
        slow = PASSING.replace("pass", "__import__('time').sleep(0.3)").replace("test_one", "test_slow_one")
        code, output = self.run_modules({"test_a.py": slow, "test_b.py": PASSING})
        self.assertEqual(0, code, output)
        self.assertRegex(output, r"(?s)Slowest tests:\n\s+0\.\d+s\s+test_slow_one")

    def test_modules_import_this_checkout_even_when_another_copy_is_installed(self):
        body = PASSING.replace("import unittest", "import unittest\n    import ai_rules", 1).replace(
            "pass", "self.assertEqual('checkout', getattr(ai_rules, 'COPY', 'checkout'))")
        with tempfile.TemporaryDirectory() as other:
            package = Path(other, "ai_rules")
            package.mkdir()
            (package / "__init__.py").write_text("COPY = 'another installation'\n", encoding="utf-8")
            code, output = self.run_modules({"test_a.py": body}, env={"PYTHONPATH": other})
        self.assertEqual(0, code, output)

    def test_ci_checks_runs_both_groups_through_this_runner(self):
        spec = importlib.util.spec_from_file_location("ci_checks", SCRIPT.with_name("ci_checks.py"))
        ci_checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ci_checks)
        commands = [command for _, command in ci_checks.steps(Path("unused"), "all")
                    if "scripts/run_test_modules.py" in command]
        self.assertEqual([[sys.executable, "scripts/run_test_modules.py", folder]
                          for folder in ("tests", "tests/installer")], commands)

    def test_a_failure_with_characters_the_console_lacks_is_still_reported(self):
        # A Windows runner prints in cp1252, which has no character for this byte.
        failing = PASSING.replace("pass", "__import__('sys').stderr.buffer.write(b'odd \\x81\\n'); self.fail('boom')")
        code, output = self.run_modules({"test_a.py": failing}, env={"PYTHONIOENCODING": "cp1252"})
        self.assertEqual(1, code, output)
        self.assertIn("FAIL: test_a.py", output)
