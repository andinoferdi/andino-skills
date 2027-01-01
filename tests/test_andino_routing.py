"""The workflow's routing documents lead to the member guides they name."""

import json
import re
import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / 'skills/andino-workflow'


def runtime_text(path):
    return (WORKFLOW / path).read_text(encoding='utf-8')


class RoutingContractTests(unittest.TestCase):
    def test_phase_readiness_uses_current_routes_without_reopening_decisions(self):
        routing = runtime_text('references/routing.md')
        section = routing.split('## Phase readiness\n', 1)[1].split('\n## ', 1)[0]
        rows = [line for line in section.splitlines() if line.startswith('| ')]

        def route(prefix):
            matches = [line for line in rows if line.startswith('| ' + prefix)]
            self.assertEqual(len(matches), 1, prefix)
            return matches[0]

        for prefix in ('The product or goal direction', 'A known direction'):
            self.assertIn('../skills/brainstorming/GUIDE.md', route(prefix))
        self.assertIn('inspect evidence', route('A known direction'))
        self.assertIn('resources/idea-validation/guide.md', route('One rough direction'))
        guidance = route('How to run')
        self.assertIn('../skills/human-procedure/GUIDE.md', guidance)
        self.assertIn('../skills/learning-workspace/GUIDE.md', guidance)
        self.assertIn('never reopen', route('Nothing material'))

    def test_new_design_requires_a_resolved_or_delegated_direction(self):
        rows = runtime_text('references/routing.md').splitlines()
        for prefix in ('New visual direction', 'UI/UX design or evaluation', 'Both a new visual direction'):
            with self.subTest(route=prefix):
                row = next((line for line in rows if line.startswith('| ' + prefix)), '')
                self.assertIn('REQUIRED', row)
                self.assertIn('resolved or delegated', row)

    def test_work_selection_precedes_communication(self):
        skill = runtime_text('SKILL.md')
        self.assertIn('## Select work methods first', skill)
        self.assertIn('## Communication support', skill)
        self.assertLess(skill.index('## Select work methods first'), skill.index('## Communication support'))
        self.assertIn('references/internal-method-index.md', skill)
        self.assertIn('references/method-dispatch.md', skill)
        self.assertNotIn('immediately after Focus', skill)

    def test_dispatch_applies_to_every_indexed_method_and_alias(self):
        contract = runtime_text('references/method-dispatch.md')
        for heading in ('Explicit requests', 'Implicit requests', 'Phase transitions', 'Evidence'):
            self.assertIn('## ' + heading, contract)
        for boundary in ('all internal methods', 'supported source names', 'quoted',
                         'required domain', 'native provider', 'UNAVAILABLE'):
            self.assertIn(boundary, contract)
        self.assertIn('before Focus', contract)
        self.assertIn('not a runtime router', contract)

    def test_accepted_plan_has_a_direct_execution_route(self):
        routing = runtime_text('references/routing.md')
        line = next((line for line in routing.splitlines()
                     if line.startswith('| Accepted plan ready')), '')
        self.assertIn('REQUIRED', line)
        self.assertIn('skills/plan-execution/GUIDE.md', line)

    def test_planning_handoff_does_not_grant_execution_authority(self):
        guide = runtime_text('skills/planning/GUIDE.md')
        self.assertIn('skills/plan-execution/GUIDE.md', guide)
        self.assertIn('sibling `andino-workflow` package', guide)
        self.assertIn('execution is authorized', guide)

    def test_verification_keeps_its_core_rule(self):
        self.assertIn('Withhold completion while any required criterion lacks passing evidence.',
                      ' '.join(runtime_text('skills/verification/GUIDE.md').split()))

    def test_index_links_the_guide_of_every_member(self):
        index = runtime_text('references/internal-method-index.md').split('## Selective resources')[0]
        ids = re.findall(r'\[([^]]+)\]\(\.\./skills/([^/]+)/GUIDE\.md\)', index)
        members = json.loads(runtime_text('references/portfolio.json'))['members']
        self.assertEqual(sorted(members), sorted(identity for identity, _ in ids))
        for identity, directory in ids:
            self.assertEqual(identity, directory)
            self.assertIn(f'name: andino-{identity}\n', runtime_text(f'skills/{identity}/GUIDE.md'), identity)


if __name__ == '__main__':
    unittest.main()
