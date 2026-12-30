"""One rule decides how many tests run and when; members point to it instead of each asking for the full suite.

Before this rule, a six-task plan that followed every member literally ran the full suite about twenty
times, and a planning phase waited 31 minutes for test runs after its plan was finished.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / "skills/andino-workflow"
MEMBERS = ("planning", "tdd", "plan-execution", "verification", "debugging",
           "security-and-hardening", "code-review", "git-skills", "testing", "deprecation-and-migration",
           "observability-and-instrumentation", "performance-optimization", "doubt-driven-development")


def flat(path):
    return re.sub(r"\s+", " ", path.read_text(encoding="utf-8")) if path.is_file() else ""


class TestRunsRule(unittest.TestCase):
    def setUp(self):
        self.rule = flat(WORKFLOW / "references/test-runs.md")

    def test_rule_names_what_runs_at_each_moment(self):
        for phrase in ("While editing", "Closing a task", "Planning", "Before delivery",
                       "The full suite, once, on the final code", "No full suite"):
            self.assertIn(phrase, self.rule)

    def test_rule_has_a_budget_that_asks_instead_of_running(self):
        for phrase in ("10 minutes of test time per phase", "ask before starting it",
                       "Do not rerun it with a longer timeout"):
            self.assertIn(phrase, self.rule)

    def test_fast_suites_and_project_rules_decide_first(self):
        self.assertIn("finishes in under a minute", self.rule)
        self.assertIn("A project rule wins", self.rule)

    def test_what_did_not_run_is_always_named(self):
        self.assertIn("Not run:", self.rule)
        self.assertIn("never reported as the whole suite", self.rule)

    def test_slow_modes_and_waiting_are_covered(self):
        for phrase in ("-race", "one heavy run at a time", "Hand over finished work"):
            self.assertIn(phrase, self.rule)

    def test_coordinator_and_guards_point_to_the_rule(self):
        self.assertIn("(references/test-runs.md)", flat(WORKFLOW / "SKILL.md"))
        self.assertIn("(test-runs.md)", flat(WORKFLOW / "references/anti-loop.md"))

    def test_members_point_to_the_rule_in_both_files(self):
        for member in MEMBERS:
            for name in ("SKILL.md", "GUIDE.md"):
                with self.subTest(member=member, file=name):
                    self.assertIn("`references/test-runs.md`", flat(WORKFLOW / "skills" / member / name))

    def test_no_member_asks_for_its_own_full_run(self):
        gone = ("Run the full suite once before changing anything", "Run the test suite once before changing anything",
                "Run the project's test command once", "Run the test suite once", "Run every project-wide check the project names (tests",
                "Run the task's tests and the project's suite", "rerun those checks and the full suite",
                "including the full suite when the project permits it", "and the full suite runs at the end",
                "Run the full suite and compare it", "then every project-wide check")
        for path in sorted((WORKFLOW / "skills").rglob("*.md")):
            text = flat(path)
            for phrase in gone:
                self.assertNotIn(phrase, text, path.relative_to(ROOT).as_posix())

    def test_live_cases_are_still_all_rerun(self):
        self.assertIn("rerun the **whole** unchanged list", flat(WORKFLOW / "skills/testing/GUIDE.md"))


if __name__ == "__main__":
    unittest.main()
