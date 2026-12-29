"""Exercise the shipped export example and keep the two entry points in sync."""
import re
import unittest
from pathlib import Path
from unittest.mock import Mock


SKILL = Path(__file__).resolve().parents[1] / "skills/andino-workflow/skills/security-and-hardening"
EXAMPLE = SKILL / "resources/worked-example.md"


class SecurityGuidanceTest(unittest.TestCase):
    def test_same_instructions_for_both_entry_points(self):
        native = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        guide = (SKILL / "GUIDE.md").read_text(encoding="utf-8")
        self.assertEqual(native.split("---\n", 2)[2].strip(), guide.strip())

    def test_example_keeps_credentials_out_of_command_arguments(self):
        text = EXAMPLE.read_text(encoding="utf-8")
        self.assertNotIn('grep -c "$(', text)

    def test_export_policy_at_the_queue(self):
        text = EXAMPLE.read_text(encoding="utf-8")
        block = re.search(r"^```python\n(def queue_export\(.*?\n)```$", text, re.M | re.S)
        self.assertIsNotNone(block, "Missing runnable queue_export example")
        namespace = {}
        exec(compile(block[1], str(EXAMPLE), "exec"), namespace)
        queue_export = namespace["queue_export"]
        owner = {"tenant": "A", "role": "owner"}
        enqueue = Mock()
        for fmt in ("csv", "json"):
            with self.subTest(fmt=fmt):
                enqueue.reset_mock()
                self.assertTrue(queue_export(owner, {"format": fmt}, enqueue))
                enqueue.assert_called_once_with(tenant="A", format=fmt)

        denied = [
            ({"tenant": "A", "role": "member"}, {"format": "csv"}),
            ({"role": "owner"}, {"format": "csv"}),
            (None, {"format": "csv"}),
            (owner, {"format": "csv", "tenant": "B"}),
            (owner, {"format": "json", "role": "owner"}),
            (owner, {"format": "xml"}),
            (owner, {"format": []}),
            (owner, {}),
            (owner, None),
        ]
        for session, data in denied:
            with self.subTest(session=session, data=data):
                enqueue.reset_mock()
                self.assertFalse(queue_export(session, data, enqueue))
                enqueue.assert_not_called()
