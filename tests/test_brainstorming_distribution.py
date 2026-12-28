import contextlib
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from ai_rules import cli


ROOT = Path(__file__).resolve().parents[1]


class BrainstormingDistributionTests(unittest.TestCase):
    def test_rounds_require_settled_dependencies(self):
        folder = ROOT / 'skills/andino-workflow/skills/brainstorming'
        skill = (folder / 'SKILL.md').read_text(encoding='utf-8')
        guide = (folder / 'GUIDE.md').read_text(encoding='utf-8')
        self.assertEqual(skill.split('---\n', 2)[2].lstrip(), guide)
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

    def test_setup_preserves_both_entrypoints_and_local_resources(self):
        commit = 'working-tree'  # skills/ in this checkout
        paths = ('SKILL.md', 'GUIDE.md', 'resources/worked-example.md')
        expected = {
            path: (ROOT / 'skills/andino-workflow' / 'skills/brainstorming' / path).read_bytes()
            for path in paths
        }
        hosts = {
            'codex': '.agents/skills',
            'claude-code': '.claude/skills',
            'opencode': '.agents/skills',
            'antigravity-cli': '.agents/skills',
            'antigravity-ide': '.agents/skills',
        }
        with tempfile.TemporaryDirectory() as temporary:
            for host, relative in hosts.items():
                with self.subTest(host=host):
                    project = Path(temporary) / host
                    project.mkdir()
                    with contextlib.redirect_stdout(io.StringIO()):
                        result = cli.main([
                            'setup', '--host', host, '--scope', 'project',
                            '--project-root', str(project), '--state-dir', str(project / 'state'),
                            '--capability', 'andino-workflow', '--source', 'bundled',
                            '--yes', '--non-interactive',
                        ])
                    self.assertEqual(0, result)
                    skills = project / relative
                    for entrypoint in (skills / 'andino-brainstorming',
                                       skills / 'andino-workflow/skills/brainstorming'):
                        for path, content in expected.items():
                            installed = entrypoint / path
                            self.assertEqual(content, installed.read_bytes(), str(installed))
                        for filename in ('SKILL.md', 'GUIDE.md'):
                            for destination in re.findall(
                                r'\[[^\]]+\]\(([^)]+)\)',
                                (entrypoint / filename).read_text(encoding='utf-8'),
                            ):
                                if '://' not in destination and not destination.startswith('#'):
                                    self.assertTrue(
                                        (entrypoint / destination.split('#')[0]).is_file(),
                                        f'{entrypoint}/{filename}: {destination}',
                                    )


if __name__ == '__main__':
    unittest.main()
