"""The owner's strict rules stay in andino-workflow and search-first, ahead of the parts that could weaken them."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def flat(relative):
    return re.sub(r"\s+", " ", (ROOT / relative).read_text(encoding="utf-8"))


class StrictRulesTest(unittest.TestCase):
    def setUp(self):
        self.workflow = flat("skills/andino-workflow/SKILL.md")
        self.search = flat("skills/search-first/SKILL.md")

    def test_workflow_states_the_rules_before_routing(self):
        positions = [self.workflow.index(text) for text in (
            "## Strict rules", "**Full effort, whatever the limit.**", "**Research before you build.**",
            "**Report, then wait** (large tasks).", "## Ownership and precedence", "## Select work methods first")]
        self.assertEqual(sorted(positions), positions)

    def test_only_a_large_task_stops_for_review(self):
        # One gate for every task stopped 5 of 6 clear, reversible ones in a trial.
        self.assertLess(self.workflow.index("| Large |"), self.workflow.index("**Full effort"))
        self.assertIn("say the plan in a few lines, then carry on", self.workflow)
        self.assertIn("**Report, then wait** (large tasks).", self.search)
        self.assertIn("A smaller task that needed research carries on without the stop", self.search)
        for text in (self.workflow, self.search):
            for sign in ("a legal or business rule", "public interface or data change", "hard to undo"):
                self.assertIn(sign, text)

    def test_low_usage_never_shrinks_the_work(self):
        self.assertIn("running low never shrinks the work", self.workflow)
        self.assertIn("continue in a next session", self.workflow)
        self.assertIn("a low usage limit is never a reason to drop scope, research or checks",
                      flat("skills/andino-workflow/references/anti-loop.md"))

    def test_research_needs_opened_pages(self):
        # Trial agents stopped at the search results until the rule named a number of pages.
        for text in (self.workflow, self.search):
            self.assertRegex(text, r"(?i)open at least two of the pages found")
            self.assertRegex(text, r"a search snippet does not count")

    def test_a_standard_looking_task_is_no_exemption(self):
        # A trial agent skipped the research because the functions were "standard".
        self.assertIn("also when the task looks standard, the spec is complete or you feel sure", self.workflow)
        self.assertIn("however standard the task looks", self.search)

    def test_just_do_it_skips_the_pause_not_the_research(self):
        for text in (self.workflow, self.search):
            self.assertIn("`just do it` removes only this pause: the research still happens", text)

    def test_small_edits_stay_direct(self):
        for text in (self.workflow, self.search):
            self.assertIn("one obvious result, such as a typo, a rename or a value the user gave", text)
        self.assertIn("Do it directly: no research and no stop.", self.workflow)


if __name__ == "__main__":
    unittest.main()
