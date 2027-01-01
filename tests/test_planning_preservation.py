"""The planning skill keeps what makes its plans buildable, and the rules real plans showed missing."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLANNING = ROOT / "skills/andino-workflow/skills/planning"


def flat(relative):
    return re.sub(r"\s+", " ", (PLANNING / relative).read_text(encoding="utf-8"))


class PlanningPreservationTest(unittest.TestCase):
    def assert_phrases(self, relative, phrases):
        text = flat(relative)
        for phrase in phrases:
            with self.subTest(file=relative, phrase=phrase):
                self.assertIn(phrase, text)

    def test_strengths_stay(self):
        self.assert_phrases("GUIDE.md", [
            "Decisions the spec leaves open", "Review Focus", "Global Constraints",
            "blocked or discovery item", "Never overwrite or rename another task's unfinished plan",
            "leave the routine", "Keep a method the user already chose"])
        self.assert_phrases("resources/contract.md", [
            "Change Specification", "WAITING_ON D1", "| Requirement | Task | Check |",
            "exit check", "| LITE |", "| STANDARD |", "| DEEP |"])

    def test_rules_from_real_plan_failures(self):
        self.assert_phrases("GUIDE.md", [
            "exactly as written, and record the result",
            "Only read a script that changes data, deploys or reaches a service",
            "against the real data or schema",
            "Leave the accepted spec file as it is",
            "every caller moves before, or in the same task as, the removal of what it calls",
            "Point at code by file and symbol",
            "Rehearse the saved plan",
            "take one record through its whole life"])
        self.assert_phrases("resources/contract.md", [
            "one behaviour at a time", "never a bare line number", "No test totals",
            "install nothing", "never live data, credentials or a real service",
            "break the behaviour once and see it fail"])

    def test_reply_tells_what_was_not_rehearsed(self):
        for relative in ("GUIDE.md", "resources/worked-example.md"):
            self.assert_phrases(relative, ["Worth knowing:", "the plan was rehearsed on a copy"])

    def test_links_and_anchors_resolve(self):
        for path in PLANNING.glob("**/*.md"):
            for target in re.findall(r"\]\(([^)#\s]*)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
                if target and "://" not in target:
                    with self.subTest(file=path.name, target=target):
                        self.assertTrue((path.parent / target).exists())
        headings = re.findall(r"^## (.+)$", (PLANNING / "resources/contract.md").read_text(encoding="utf-8"), re.M)
        slugs = {re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-") for h in headings}
        for anchor in re.findall(r"contract\.md#([\w-]+)", (PLANNING / "GUIDE.md").read_text(encoding="utf-8")):
            with self.subTest(anchor=anchor):
                self.assertIn(anchor, slugs)

    def test_no_pointer_to_records_outside_the_repository(self):
        self.assertNotIn("docs/validation/planning", flat("GUIDE.md"))


if __name__ == "__main__":
    unittest.main()
