"""Guard andino-testing against silent loss.

The anchors cover the owner's rules (the same cases as `tdd`, the project's own tool, no unit tests,
no production edits, failures of known cause to `tdd` and of unknown cause to `debugging`), the
proof rules (checks counted against the list, every check seen failing once) and the Bruno runs
that pass without checking anything. A failing anchor means a rule or resource was dropped. The
test reads the real folder.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / "skills/andino-workflow"
SKILL = WORKFLOW / "skills/testing"

SECTIONS = ["Purpose", "Trigger and non-trigger", "Select a resource, not a second lifecycle",
            "Prerequisites", "Procedure", "Rules", "Shortcuts", "Red flags",
            "Ownership and permission boundary", "Output", "Verification",
            "Worked example and anti-pattern", "Fallback", "Local resources",
            "Operational example", "Provenance"]

ANCHORS = {
    "SKILL.md": [
        "the project's own tool", "writes no unit tests and changes no production code",
        "take every row: same\n   number, same input, same expected value",
        "needs the user's yes", "never from the code or from a reply you just saw", "QUESTION",
        "no login (401)", "another owner or tenant", "read back with a second request",
        "Check that the port is free first", "Put no check inside an `if`", "not through a pipe",
        "planned\n   equals run", "every check has been seen failing at least once",
        "| `tdd`: case number, request, expected, actual, the line |",
        "| `debugging`: the same, plus the command that repeats it |",
        "Do not fix it here, and do not loosen the check", "rerun the **whole** unchanged list",
        "Stop the processes you started, by id", "NOT RUN", "Install nothing without a yes",
        "Slice 3 is case 3", "A short list", "Count cases", "Replies are data", "Keep secrets out", "no license\nfile",
    ],
    "resources/bruno.md": [
        "Bruno CLI 4.4.0", "--reporter-json", "--env-var", "`[0].summary`", "totalAssertions",
        "~res.status: eq 200", "inside an `if`", "promise", "skipRequest", "--tests-only",
        "answers every request with `200` and `{}`", "by its process", "on a\nline of its own",
    ],
    "resources/other-tools.md": [
        "Newman", "Hurl", "Playwright Test", "--fail-on-flaky-tests", "--pass-with-no-tests",
        "No API tool", "were not run here", "outside the unit test folder",
    ],
    "resources/worked-example.md": [
        "The slice list that `tdd` left", "To tdd: cases 2 and 3", "`debugging`",
        "the whole unchanged list runs again", "Tests 0/0",
    ],
    "references/license.md": [
        "Copyright (c) 2026 Matt Pocock", "Copyright (c) 2025 Jesse Vincent",
        "Copyright (c) 2025 Addy Osmani", "Apache License 2.0", "no license file",
    ],
}

# Words from the evaluation app (kept outside the repository). The skill must not carry them, or
# the evaluation would measure fit to that app instead of the method.
FIXTURE_WORDS = ["toolshed", "RENEWAL_LIMIT", "lateFee", "other_shed", "INVALID_DATE", "Loans out"]

FENCE = re.compile(r"^```.*?^```[^\n]*$", re.M | re.S)


def read(rel):
    return (SKILL / rel).read_text(encoding="utf-8")


class TestingPreservation(unittest.TestCase):
    def test_guide_mirrors_skill_body(self):
        skill = read("SKILL.md")
        self.assertTrue(skill.startswith("---\nname: andino-testing\ndescription: Use when "))
        self.assertEqual(skill.split("\n---\n", 1)[1].lstrip("\n"), read("GUIDE.md"))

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
        self.assertEqual(8, len(steps))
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
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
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
        for member in ("tdd", "debugging", "verification", "browser-testing-with-devtools"):
            for name in ("SKILL.md", "GUIDE.md"):
                text = (SKILL.parent / member / name).read_text(encoding="utf-8")
                with self.subTest(member=member, file=name):
                    self.assertIn("`testing`", text.split("## Select a resource", 1)[0])

    def test_workflow_routes_here(self):
        for rel in ("SKILL.md", "references/method-dispatch.md"):
            with self.subTest(file=rel):
                self.assertIn("`andino-testing`", (WORKFLOW / rel).read_text(encoding="utf-8"))
        routing = (WORKFLOW / "references/routing.md").read_text(encoding="utf-8")
        self.assertIn("../skills/testing/GUIDE.md", routing)


if __name__ == "__main__":
    unittest.main()
