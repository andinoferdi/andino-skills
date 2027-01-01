"""Every first-party skill uses the same shell, described in docs/specs/changing-skills.md.

The test reads the real skills/ folder: the top-level entries, where license and
provenance files live, README headings and the two families' entry points.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

ALLOWED_TOP_LEVEL = {"SKILL.md", "README.md", "references", "scripts", "assets", "skills"}
README_SECTIONS = ["Try it", "What's inside", "When to use it", "Install",
                   "Works with", "Files and license"]
LEGAL_NAME = re.compile(r"(licen[sc]e|provenance|third.party|^gpl)", re.I)


def skill_dirs():
    return sorted(path.parent for path in SKILLS.glob("*/SKILL.md"))


def without_code(text):
    """Drop fenced code so headings and rules inside examples are ignored."""
    return re.sub(r"^```.*?^```[^\n]*$", "", text, flags=re.M | re.S)


def headings(text, level):
    marks = "#" * level
    return re.findall(rf"^{marks} (.+?)\s*$", without_code(text), re.M)


def section(text, name, keep_code=False):
    body = text if keep_code else without_code(text)
    match = re.search(rf"^## {re.escape(name)}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    return match.group(1) if match else ""


class SkillLayoutTests(unittest.TestCase):
    def test_workflow_guides_match_the_native_instructions(self):
        members = SKILLS / "andino-workflow/skills"
        for member in sorted(members.iterdir()):
            with self.subTest(member=member.name):
                native = (member / "SKILL.md").read_text(encoding="utf-8")
                guide = (member / "GUIDE.md").read_text(encoding="utf-8")
                body = native.split("\n---\n", 1)[1].lstrip("\n")
                self.assertTrue(guide.lstrip("\n") == body,
                                f"Sync {member.name}/GUIDE.md with the body of SKILL.md")
                self.assertTrue((member / "references/license.md").is_file())
                sections = headings(body, 2)
                for section_name in ("Purpose", "Trigger and non-trigger", "Output", "Verification"):
                    self.assertIn(section_name, sections)

    def test_threejs_guides_and_readmes_are_usable_from_a_clone(self):
        members = SKILLS / "threejs-skills/skills"
        for member in sorted(members.iterdir()):
            with self.subTest(member=member.name):
                guide = (member / "GUIDE.md").read_text(encoding="utf-8")
                readme = (member / "README.md").read_text(encoding="utf-8")
                self.assertEqual([member.name], headings(readme, 1))
                self.assertTrue(headings(guide, 2), "Add a level-2 section to the guide")
                self.assertIn(f"${member.name}", readme)
                self.assertIn(f"/{member.name}", readme)
                self.assertIn("](GUIDE.md)", readme)
                self.assertIn("threejs-skills/references/license.md", readme)
                install = next(line for line in readme.splitlines() if line.startswith("ai-rules setup "))
                self.assertIn("--capability threejs-skills", install)
                self.assertNotIn("--source latest", install, "Let setup read local edits in a clone")

    def test_every_skill_found(self):
        self.assertGreaterEqual(len(skill_dirs()), 1)

    def test_top_level_entries_are_from_the_shared_vocabulary(self):
        for skill in skill_dirs():
            with self.subTest(skill=skill.name):
                extra = {entry.name for entry in skill.iterdir()} - ALLOWED_TOP_LEVEL
                self.assertEqual(set(), extra, "see docs/specs/changing-skills.md, Skill layout")
                for folder in ("scripts", "assets", "skills"):
                    path = skill / folder
                    if path.exists():
                        self.assertTrue(any(path.iterdir()), f"empty {folder}/")

    def test_notices_live_in_references_license(self):
        for skill in skill_dirs():
            with self.subTest(skill=skill.name):
                self.assertTrue((skill / "references/license.md").is_file())
                # Family members may keep their own references/license.md; nothing else.
                stray = [str(path.relative_to(skill)) for path in skill.rglob("*")
                         if path.is_file() and LEGAL_NAME.search(path.name)
                         and (path.name, path.parent.name) != ("license.md", "references")]
                self.assertEqual([], stray)

    def test_readme_sections_follow_the_template(self):
        for skill in skill_dirs():
            with self.subTest(skill=skill.name):
                text = (skill / "README.md").read_text(encoding="utf-8")
                self.assertEqual(1, len(headings(text, 1)), "exactly one level-1 title")
                self.assertTrue(text.startswith("# "), "README starts with its title")
                self.assertRegex(text, r"\A# [^\n]+\n\n\*\*[^\n]+\*\*", "bold promise under the title")
                self.assertEqual(README_SECTIONS, headings(text, 2))
                try_it = section(text, "Try it", keep_code=True)
                self.assertIn(f"/{skill.name}", try_it, "Claude Code invocation")
                self.assertIn(f"${skill.name}", try_it, "Codex invocation")
                self.assertIn("| Use it for | Skip it for |", section(text, "When to use it"))
                self.assertIn("references/license.md", section(text, "Files and license"))
                self.assertNotRegex(without_code(text), r"(?m)^---\s*$")

    def test_readme_install_commands_use_main(self):
        for skill in skill_dirs():
            with self.subTest(skill=skill.name):
                text = (skill / "README.md").read_text(encoding="utf-8")
                install = section(text, "Install", keep_code=True)
                self.assertIn(f"ai-rules setup --capability {skill.name}", install)
                self.assertIn(f"sparse-checkout set skills/{skill.name}", install)
                self.assertIn("<details>", install, "manual install stays collapsed")
                self.assertNotIn("AI-RULES.git", text, "the repository is andino-skills")
                branches = set(re.findall(r"--branch (\S+)", text))
                self.assertLessEqual(branches, {"main"}, "skills live on main (ADR 0002)")


if __name__ == "__main__":
    unittest.main()
