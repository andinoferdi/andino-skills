"""Manager-worker execution and the concurrent subagent limit (see DECISIONS.md 2026-11-29)."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / 'skills/andino-workflow'


def read(path):
    return path.read_text(encoding='utf-8')


def flat(text):
    return ' '.join(text.split())


class PhraseCase(unittest.TestCase):
    def has(self, phrase, text, where=''):
        self.assertTrue(phrase in text, f'{phrase!r} missing in {where}')

    def lacks(self, phrase, text, where=''):
        self.assertFalse(phrase in text, f'{phrase!r} still in {where}')


class ConcurrencyLimit(PhraseCase):
    def test_delegation_states_default_raise_and_total(self):
        for rel in ('SKILL.md', 'GUIDE.md', 'resources/contract.md'):
            text = flat(read(WF / 'skills/delegation' / rel))
            with self.subTest(rel=rel):
                self.has('3 agents run at once by default', text.replace('subagents', 'agents'), rel)
                self.has('up to 5', text, rel)
                self.has('envelope lists', text, rel)
        contract = flat(read(WF / 'skills/delegation/resources/contract.md'))
        self.has("not the run's total", contract, 'contract.md')
        self.has('at most 5', contract, 'contract.md')
        self.has('holds the 3-agent limit', contract, 'contract.md')


if __name__ == '__main__':
    unittest.main()
