"""Rules plan-execution must keep: what survives a compaction, and the gaps closed in 2027-01."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/andino-workflow/skills/plan-execution"
# Claude Code can keep only the first 20,000 characters (5,000 tokens) of a skill after a compaction.
LIMIT = 20_000


def read(rel):
    path = SKILL / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def flat(text):
    return re.sub(r"\s+", " ", text)


class PlanExecutionRules(unittest.TestCase):
    def setUp(self):
        self.text = flat(read("GUIDE.md"))

    def part(self, start, end):
        self.assertIn(start, self.text)
        return self.text.split(start, 1)[1].split(end, 1)[0]

    def test_the_whole_skill_survives_a_compaction(self):
        self.assertLess(len(read("GUIDE.md")), LIMIT)

    def test_reload_after_a_compaction(self):
        self.assertIn("After a compaction or context reset, load this skill again", self.text)

    def test_branch_before_the_first_edit(self):
        before = self.part("## Prerequisites", "## Procedure")
        self.assertIn("create a branch for this plan", before)
        self.assertIn("Permission to commit is not permission to commit there", before)

    def test_each_task_starts_from_the_run_card(self):
        self.assertIn("**Run card**", self.part("**Preflight", "**Resume"))
        self.assertIn("Re-read the run card", self.part("*Take the task.*", "*One step per command.*"))

    def test_a_smaller_result_is_a_stop(self):
        stops = self.part("**Stop only for these four.**", "**Review the whole change")
        self.assertIn("A smaller result is a stop", stops)

    def test_closing_checks_outside_the_tasks_run(self):
        self.assertIn("closing checks", self.part("**Preflight", "**Resume"))
        self.assertIn("closing checks", self.part("**Review the whole change", "**Deliver and report.**"))

    def test_evidence_says_who_saw_it(self):
        for text in (self.text, flat(read("resources/contract.md"))):
            for label in ("`ran:`", "`seen:`", "`reported:`", "`needs a person:`"):
                self.assertIn(label, text)

    def test_results_are_written_after_they_are_read(self):
        # Trial 2027-01-01: both runs wrote "OK" in the command that ran the check.
        self.assertIn("never in the command that runs the check", self.part("*Close the task.*", "**Stop only"))

    def test_a_missing_name_is_not_red(self):
        self.assertIn("add a stub first", self.part("*Red, then green.*", "*Check the check.*"))

    def test_plan_checkboxes_are_kept_true(self):
        self.assertIn("Tick a checkbox only", self.part("*Close the task.*", "**Stop only"))

    def test_report_is_built_from_the_table(self):
        review = self.part("**Review the whole change", "**Deliver and report.**")
        self.assertIn("each changed file", review)
        self.assertIn("Build the report from the requirement table", self.text)

    def test_review_fixes_quote_their_red_run(self):
        self.assertIn("quote the failing line", self.part("**Review the whole change", "**Deliver and report.**"))

    def test_real_runs_never_touch_live_data(self):
        review = self.part("**Review the whole change", "**Deliver and report.**")
        self.assertIn("on a disposable copy of the project's data", review)
        self.assertNotIn("on the project's real data", self.text)

    def test_run_card_survives_a_resume(self):
        card = self.part("**Run card**", "**Resume")
        self.assertIn("executor", card)
        self.assertIn("keep its BASE, branch and left-alone list", self.part("## Prerequisites", "## Procedure"))
        self.assertIn("add each new ruling to the run card", self.text)
        self.assertIn("executor.md", flat(read("resources/contract.md")))

    def test_changed_producer_reruns_its_consumers(self):
        reuse = flat(read("resources/evidence-reuse.md"))
        self.assertIn("rerun the check of every task that consumes it", reuse)
        self.assertIn("deliberate", reuse)

    def test_no_spec_and_no_tests_have_a_basis(self):
        fallback = self.part("## Fallback", "## Operational example")
        self.assertIn("the plan and the user's instructions are the requirements", fallback)
        self.assertIn("where none exists", fallback)

    def test_review_reads_every_hunk(self):
        self.assertIn("each hunk", self.part("**Review the whole change", "**Deliver and report.**"))

    def test_moved_text_is_reachable(self):
        for name in ("executor.md", "evidence-reuse.md"):
            self.assertTrue(read(f"resources/{name}"), name)
            self.assertIn(f"resources/{name}", read("GUIDE.md"))


if __name__ == "__main__":
    unittest.main()
