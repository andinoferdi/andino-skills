"""A correction that arrives a second time must leave a guard behind, not only a fixed line."""
import re
import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / "skills/andino-workflow"
GUIDE = "skills/session-diagnostics/resources/prevention-review/guide.md"


def flat(name):
    return re.sub(r"\s+", " ", (WORKFLOW / name).read_text(encoding="utf-8"))


class RepeatedCorrectionsTest(unittest.TestCase):
    def test_coordinator_and_routing_reach_the_guide(self):
        self.assertIn(f"({GUIDE})", flat("SKILL.md"))
        for name in ("references/routing.md", "references/internal-method-index.md"):
            with self.subTest(file=name):
                self.assertIn(f"(../{GUIDE})", flat(name))
                self.assertIn("correction", flat(name))

    def test_levels_run_from_structure_to_text(self):
        guide = flat(GUIDE)
        labels = ("**Structure.**", "**Check.**", "**Text.**")
        for label in labels:
            self.assertIn(label, guide)
        levels = [guide.index(level) for level in labels]
        self.assertEqual(sorted(levels), levels)

    def test_contract_routes_repeat_to_the_same_procedure(self):
        contract = flat(GUIDE.replace("guide.md", "contract.md"))
        self.assertIn("second time", contract)
        self.assertIn("(guide.md#procedure)", contract)
        for name in ("contract.md", "guide.md"):
            self.assertNotIn("andino-environment-retrospective", flat(GUIDE.replace("guide.md", name)))

    def test_guard_stays_in_scope_and_is_proven(self):
        guide = flat(GUIDE)
        self.assertIn("a new dependency, CI change or wide cleanup is proposed", guide)
        self.assertIn("rejects the real mistake that was corrected and accepts a valid case", guide)


if __name__ == "__main__":
    unittest.main()
