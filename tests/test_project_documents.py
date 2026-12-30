"""The project document set: every skeleton has one row with its condition, and stays safe to ship.

The skeletons are installed with the skill, so a live file name (AGENTS.md, CLAUDE.md) would be read
as instructions by an agent working inside the skill folder.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/andino-workflow/skills/agent-document-authoring"
DOCS = SKILL / "resources/project-docs"
ALWAYS = {"AGENTS.md", "CLAUDE.md", "README.md"}
ROLES = ("bug", "enhancement", "needs-triage", "needs-info", "ready-for-agent", "ready-for-human", "wontfix")


def read(path):
    return path.read_text(encoding="utf-8")


def flat(text):
    return re.sub(r"\s+", " ", text)


class ProjectDocuments(unittest.TestCase):
    def setUp(self):
        self.guide = read(DOCS / "guide.md")
        self.rows = {}
        for line in self.guide.splitlines():
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            link = re.search(r"\]\(([^)]+\.template\.md)\)", line)
            if line.startswith("|") and link:
                self.rows[link[1]] = (cells[0].strip("`"), cells[2])

    def test_every_skeleton_has_exactly_one_row(self):
        skeletons = {path.name for path in DOCS.iterdir()} - {"guide.md"}
        self.assertEqual(12, len(skeletons))
        self.assertEqual(skeletons, set(self.rows))

    def test_only_three_documents_are_unconditional(self):
        always = {target for target, when in self.rows.values() if when.startswith("Always")}
        self.assertEqual(ALWAYS, always)
        for target, when in self.rows.values():
            self.assertTrue(when, target)

    def test_claude_file_only_imports_the_agent_guide(self):
        self.assertEqual("@AGENTS.md", read(DOCS / "CLAUDE.template.md").strip())

    def test_agent_guide_points_to_every_conditional_document_for_agents(self):
        agents = read(DOCS / "AGENTS.template.md")
        self.assertLess(len(agents.splitlines()), 120)
        for target, _ in self.rows.values():
            if target not in ALWAYS:
                self.assertIn(target.replace("NNNN-<title>.md", ""), agents)

    def test_standards_name_what_checks_the_rules(self):
        text = flat(read(DOCS / "STANDARDS.template.md"))
        self.assertIn("| Check | Command | Rules it covers |", text)
        self.assertIn("caught only in review", text)

    def test_labels_cover_the_roles_issue_triage_uses(self):
        labels = read(DOCS / "triage-labels.template.md")
        triage = read(SKILL.parent / "issue-triage/SKILL.md")
        for role in ROLES:
            self.assertIn(f"| {role} |", labels)
            self.assertIn(f"`{role}`", triage)

    def test_guide_keeps_the_rules_that_answer_known_failures(self):
        text = flat(self.guide)
        for rule in ("Finding something to write is not a condition",
                     "Change no existing file before the owner approves",
                     "One home per fact", "a shortened copy is still a copy", "not recorded",
                     "Split code rules by what a breach costs", "Moving is not deciding", "finds it stated in no other file",
                     "Write inside the repository folder only",
                     "ask whether the team agreed", "ask the owner to cut"):
            self.assertIn(rule, text)

    def test_skill_and_guide_reach_the_set(self):
        for name in ("SKILL.md", "GUIDE.md"):
            self.assertIn("(resources/project-docs/guide.md)", read(SKILL / name))


if __name__ == "__main__":
    unittest.main()
