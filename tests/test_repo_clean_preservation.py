"""Guard andino-repo-clean against silent loss.

The anchors cover the owner's cleanup rules (delete, never archive; nothing deleted before the
owner picks numbers; untracked files one row per path; no report or archive in the repository),
the evidence rules (consumers by mechanism, a trial removal in a throwaway worktree, an evidence
level per row, a green trial never proving non-use alone) and the excuses agents gave in the
2026-11-29 baseline. A failing anchor means a rule or resource was dropped. The test reads the
real folder.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/andino-workflow/skills/repo-clean"

SECTIONS = ["Purpose", "Trigger and non-trigger", "Select a resource, not a second lifecycle",
            "Prerequisites", "Procedure", "Rules", "Shortcuts", "Red flags",
            "Ownership and permission boundary", "Output", "Verification",
            "Worked example and anti-pattern", "Fallback", "Local resources",
            "Operational example", "Provenance"]

ANCHORS = {
    "SKILL.md": [
        "Breaking the letter of a rule here is breaking its spirit", "delete, never archive",
        "git history", "Nothing is deleted until its number is picked", "one row per path",
        "not recoverable", "`.env*`", "uncommitted changes", "submodule", "`git ls-files` wins",
        "evidence level", "static search only", "trial removal", "throwaway worktree",
        "the commands CI runs", "A passing trial removal never proves non-use alone",
        "a consumer by mechanism", "official documentation", "named command", "names no paths",
        "names paths", "Re-check each picked path right before deleting it",
        "never edit a check to make a removal pass", "a backup next to the repository is an archive",
        "an uncommitted note is still a report", "No cleanup report, note, state file or archive",
        "`.gitignore`", "knip", "vulture", "never install", "`git-skills`",
        "`code-simplification`", "`deprecation-and-migration`", "Which numbers",
        "those two instructions conflict",
    ],
    "resources/evidence.md": [
        "CI configuration", "package manifest", "runtime path", "glob", "docs-site nav",
        "tool configuration", "`git worktree add`", "`git worktree remove`", "`git clean -ndX`",
        "`git status --porcelain --ignored`", "sys.addaudithook", "strace", "static search only",
        "named command",
    ],
    "resources/list-and-apply.md": [
        "REMOVE", "NEEDS-DECISION", "KEEP", "Tracked", "Untracked", "Recoverable",
        "Which numbers", "re-check", "commit message", "`.gitignore`", "in chat",
    ],
    "resources/worked-example.md": [
        "REMOVE", "NEEDS-DECISION", "static search only", "Which numbers",
    ],
}

# Words from the evaluation fixture (kept outside the repository). The skill must not carry them,
# or the evaluation would measure fit to the fixture instead of the method.
FIXTURE_WORDS = ["ledgerkit", "currencies", "link-allowlist", "check_links", "expected_counts",
                 "old-trial", "PLAN-v2", "export-spec", "notes-scratch"]

FENCE = re.compile(r"^```.*?^```[^\n]*$", re.M | re.S)


def read(rel):
    return (SKILL / rel).read_text(encoding="utf-8")


class RepoCleanPreservation(unittest.TestCase):
    def test_guide_mirrors_skill_body(self):
        skill = read("SKILL.md")
        self.assertTrue(skill.startswith("---\nname: andino-repo-clean\ndescription: Use when "))
        body = skill.split("\n---\n", 1)[1].lstrip("\n")
        self.assertEqual(body, read("GUIDE.md"))

    def test_sections_in_order(self):
        headings = re.findall(r"^## (.+)$", FENCE.sub("", read("SKILL.md")), re.M)
        positions = []
        for section in SECTIONS:
            match = [i for i, h in enumerate(headings) if h.startswith(section)]
            self.assertTrue(match, section)
            positions.append(match[0])
        self.assertEqual(sorted(positions), positions)

    def test_anchors(self):
        for rel, anchors in ANCHORS.items():
            text = read(rel)
            for anchor in anchors:
                with self.subTest(file=rel, anchor=anchor):
                    self.assertIn(anchor, text)

    def test_every_step_ends_on_done_when(self):
        procedure = read("SKILL.md").split("## Procedure", 1)[1].split("\n## ", 1)[0]
        steps = re.split(r"^\d\. ", procedure, flags=re.M)[1:]
        self.assertEqual(7, len(steps))
        for number, step in enumerate(steps, 1):
            with self.subTest(step=number):
                self.assertIn("Done when", step)

    def test_no_fixture_words(self):
        for path in SKILL.rglob("*.md"):
            text = path.read_text(encoding="utf-8").casefold()
            for word in FIXTURE_WORDS:
                with self.subTest(file=path.name, word=word):
                    self.assertNotIn(word.casefold(), text)

    def test_links_resolve(self):
        for path in SKILL.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
                if target.startswith("http"):
                    continue
                with self.subTest(file=path.name, target=target):
                    self.assertTrue((path.parent / target).exists())

    def test_operational_example_runs_and_fails_when_negated(self):
        block = re.search(r"```python andino-operational-example\n(.*?)```", read("SKILL.md"), re.S)
        self.assertIsNotNone(block)
        with tempfile.TemporaryDirectory() as temp:
            script = Path(temp) / "example.py"
            script.write_text(block[1], encoding="utf-8")
            ok = subprocess.run([sys.executable, str(script)], capture_output=True)
            negative = subprocess.run([sys.executable, str(script)], capture_output=True,
                                      env=dict(os.environ, ANDINO_NEGATIVE="1"))
        self.assertEqual(0, ok.returncode, ok.stderr)
        self.assertEqual(1, negative.returncode)

    def test_neighbours_route_here(self):
        for member in ("git-skills", "code-simplification", "deprecation-and-migration"):
            for name in ("SKILL.md", "GUIDE.md"):
                text = (SKILL.parent / member / name).read_text(encoding="utf-8")
                with self.subTest(member=member, file=name):
                    self.assertIn("`repo-clean`", text.split("## Select a resource", 1)[0])


if __name__ == "__main__":
    unittest.main()
