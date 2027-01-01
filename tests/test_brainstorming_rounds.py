"""The brainstorming example asks only questions whose prerequisites are settled."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BrainstormingRoundTests(unittest.TestCase):
    def test_rounds_require_settled_dependencies(self):
        guide = (ROOT / 'skills/andino-workflow/skills/brainstorming/GUIDE.md').read_text(encoding='utf-8')
        example = re.search(r'^```python andino-operational-example\n(.*?)^```',
                            guide, re.M | re.S)
        self.assertIsNotNone(example)
        checks = """
assert next_step({'share': (('access',), False)}, True) == ('blocked', ())
questions = {'Q2': ((), True), 'Q4': ((), False), 'Q6': ((), False)}
assert next_step(questions, True) == ('ask', ('Q4', 'Q6'))
questions['Q4'] = (('Q6',), False)
assert next_step(questions, False) == ('ask', ('Q6',))
questions['Q6'] = (('Q4',), False)
assert next_step(questions, True) == ('blocked', ())
"""
        with tempfile.TemporaryDirectory() as work:
            result = subprocess.run(
                [sys.executable, '-I', '-c', "__name__ = 'fixture'\n" + example[1] + checks],
                cwd=work, capture_output=True, text=True,
            )
        self.assertEqual(0, result.returncode, result.stderr)


if __name__ == '__main__':
    unittest.main()
