import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate_skills import package_files
from validate_andino_capabilities import CAPABILITIES, SUPERPOWERS, AGENT_SKILLS, MCPS, FIELDS, validate_registry


class InternalRegistryTests(unittest.TestCase):
    def fixture(self):
        aliases = {'test-driven-development': 'tdd', 'agent-skills-test-driven-development': 'tdd',
                   'systematic-debugging': 'debugging', 'debugging-and-error-recovery': 'debugging',
                   'verification-before-completion': 'verification', 'brainstorming': 'brainstorming',
                   'interview-me': 'brainstorming', 'writing-plans': 'planning',
                   'planning-and-task-breakdown': 'planning', 'requesting-code-review': 'code-review',
                   'receiving-code-review': 'code-review', 'code-review-and-quality': 'code-review',
                   'dispatching-parallel-agents': 'delegation'}
        blocks = []
        for identity in sorted(CAPABILITIES):
            if identity == 'git-skills':
                blocks.append(self.public_member(identity))
                continue
            values = dict.fromkeys(FIELDS, 'bounded current need')
            internal = identity in SUPERPOWERS | AGENT_SKILLS | {'skill-maker'}
            values['Type'] = 'method' if internal else 'MCP' if identity in MCPS else 'native' if identity == 'native-capabilities' else 'skill'
            values['Activation policy'] = 'CONDITIONAL_AUTO'
            if identity == 'skill-maker':
                values['Internal method'] = 'skills/skill-maker/SKILL.md'
            elif internal:
                values['Internal method'] = f"skills/{aliases.get(identity, identity)}/GUIDE.md"
            blocks.append('## ' + identity + '\n\n' + '\n'.join(f'- {k}: {v}' for k, v in values.items()) + '\n')
        return '\n'.join(blocks)

    @staticmethod
    def public_member(identity):
        return (f'## {identity}\n\n- Type: public member skill\n- Purpose: Select one mode.\n'
                f'- Invocation: [Contract](../skills/{identity}/SKILL.md)\n- Boundary: No new authority.\n')

    def test_legacy_names_resolve_to_one_local_canonical_method(self):
        self.assertEqual([], validate_registry(self.fixture()))

    def test_retired_ids_need_no_contract_and_aliases_resolve_to_brainstorming(self):
        for retired in ('idea-refine', 'source-driven-development', 'using-git-worktrees', 'workflow-advisor'):
            self.assertNotIn(retired, CAPABILITIES)
        self.assertIn('skills/brainstorming/GUIDE.md', self.fixture().split('## interview-me')[1].split('## ')[0])
        wrong = self.fixture().replace('## interview-me', '## interview-me-old', 1)
        self.assertIn('interview-me: missing contract', validate_registry(wrong))

    def test_short_public_member_entry_is_strict(self):
        member = self.public_member('git-skills')
        fixture = self.fixture()
        for broken, error in ((member.replace('- Boundary: No new authority.\n', ''), 'git-skills: missing Boundary'),
                              (member.replace('../skills/git-skills/', '../skills/other/'),
                               'git-skills: invocation must link its own member SKILL.md'),
                              (member.replace('public member skill', 'skill'), 'git-skills: expected type public member skill')):
            with self.subTest(error=error):
                self.assertIn(error, validate_registry(fixture.replace(member, broken)))
        stranger = self.public_member('unlisted-member')
        self.assertIn('unlisted-member: unrecognized public member; extend coverage deliberately',
                      validate_registry(fixture + '\n' + stranger))

    def test_wrong_alias_path_or_missing_method_cannot_pass(self):
        text = self.fixture().replace('skills/tdd/GUIDE.md', 'skills/other/GUIDE.md', 1)
        self.assertTrue(validate_registry(text))
        self.assertTrue(validate_registry(self.fixture().replace('- Internal method: skills/tdd/GUIDE.md\n', '', 1)))

    def test_sibling_cannot_be_retyped_as_internal_method(self):
        self.assertTrue(validate_registry(self.fixture().replace('## focus\n\n- Type: skill', '## focus\n\n- Type: method')))

    def test_legacy_registry_stays_revision_scoped_but_new_package_requires_methods(self):
        import re
        legacy = re.sub(r'^- Internal method: .*\n', '', self.fixture(), flags=re.M).replace('- Type: method', '- Type: skill')
        self.assertEqual([], validate_registry(legacy))
        self.assertTrue(validate_registry(legacy, require_internal=True))


class AndinoPackageTests(unittest.TestCase):
    def setUp(self):
        self.files = {
            'SKILL.md': '---\nname: andino-workflow\ndescription: Adaptive methods\n---\n[guide](skills/tdd/GUIDE.md)\n',
            'README.md': '# Installation\n',
            'skills/tdd/GUIDE.md': '# TDD\n[example](references/seams.md)\n',
            'skills/tdd/references/seams.md': '# Public seams\n',
        }

    def test_complete_internal_method_installs_as_one_native_identity(self):
        self.assertEqual([], package_files(self.files, 'andino-workflow'))

    def test_method_resource_policy_does_not_extend_other_skills(self):
        self.files['SKILL.md'] = self.files['SKILL.md'].replace('andino-workflow', 'focus')
        self.assertTrue(package_files(self.files, 'focus'))

    def test_unsafe_or_unneeded_files_are_rejected(self):
        for path in ('skills/tdd/SKILL.md', 'references/hidden/SKILL.md', 'skills/tdd/run.exe', 'skills/tdd/run.py',
                     'skills/../GUIDE.md', 'skills/tdd/references/C:escape.md',
                     'skills/tdd/references/CON.md', 'skills/tdd/references/.hidden.md',
                     'skills/tdd/references/trailing./x.md', '/skills/tdd/GUIDE.md'):
            with self.subTest(path=path):
                files = dict(self.files, **{path: 'untrusted'})
                self.assertTrue(package_files(files, 'andino-workflow'))

    def test_symlink_mode_and_broken_resource_are_rejected(self):
        modes = {'skills/tdd/references/seams.md': '120000'}
        self.assertTrue(package_files(self.files, 'andino-workflow', modes))
        del self.files['skills/tdd/references/seams.md']
        self.assertTrue(any('broken link' in e for e in package_files(self.files, 'andino-workflow')))

    def test_windows_aliases_and_nested_native_names_are_rejected(self):
        for extra in ({'references/skill.md': '# hidden identity'},
                      {'references/Foo.md': '# first', 'references/foo.md': '# collision'}):
            self.assertTrue(package_files(dict(self.files, **extra), 'andino-workflow'))

    def test_missing_image_resource_is_rejected(self):
        self.files['skills/tdd/GUIDE.md'] += '\n![example](resources/missing.png)\n'
        self.assertTrue(any('broken link' in e for e in package_files(self.files, 'andino-workflow')))


if __name__ == '__main__':
    unittest.main()
