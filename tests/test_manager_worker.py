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


class DelegationManagerWorker(PhraseCase):
    D = WF / 'skills/delegation'

    def test_cost_gate_weighs_tier_price(self):
        for rel in ('SKILL.md', 'GUIDE.md'):
            text = flat(read(self.D / rel))
            self.has('manager-worker', text, rel)
            self.has("times the tier's price", text, rel)
            self.has('independent of the author', text, rel)

    def test_lane_continuation(self):
        self.has('the next task of its lane', flat(read(self.D / 'resources/contract.md')), 'contract.md')
        self.has('one worker per lane task', flat(read(self.D / 'SKILL.md')), 'SKILL.md')

    def test_usage_stop(self):
        contract = flat(read(self.D / 'resources/contract.md'))
        self.has('start nothing new', contract, 'contract.md')
        self.has('never relaunch', contract, 'contract.md')

    def test_price_table(self):
        calibration = read(self.D / 'resources/host-cost-calibration.md')
        self.has('## Price per tier', calibration, 'calibration')
        self.has('| 2.00 | 10.00 | 0.10 |', calibration, 'calibration')
        self.has('| 4.00 | 20.00 | 0.20 |', calibration, 'calibration')
        self.has('2026-11-03', calibration, 'calibration')

    def test_lane_worker_role(self):
        self.has('| Lane worker in manager-worker execution',
                 read(self.D / 'resources/host-cost-calibration.md'), 'calibration')

    def test_fallbacks(self):
        self.has('no manager-worker offer', flat(read(self.D / 'SKILL.md')), 'SKILL.md')


if __name__ == '__main__':
    unittest.main()
