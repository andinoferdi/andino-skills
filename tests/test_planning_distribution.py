import contextlib
import io
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from ai_rules import cli


ROOT = Path(__file__).resolve().parents[1]
PLANNING_PATHS = (
    'SKILL.md', 'GUIDE.md', 'resources/contract.md', 'resources/worked-example.md',
)
WORKFLOW_PATHS = (
    'references/execution-plan.md', 'references/execution-plan-template.md',
)


class PlanningDistributionTests(unittest.TestCase):
    def test_setup_preserves_both_entrypoints_and_resolves_local_links(self):
        workflow = ROOT / "skills/andino-workflow"
        expected = {path: (workflow / "skills/planning" / path).read_bytes() for path in PLANNING_PATHS}
        workflow_expected = {path: (workflow / path).read_bytes() for path in WORKFLOW_PATHS}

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
                    for path, content in workflow_expected.items():
                        installed = skills / 'andino-workflow' / path
                        self.assertEqual(content, installed.read_bytes(), str(installed))
                    for entrypoint in (skills / 'andino-planning',
                                       skills / 'andino-workflow/skills/planning'):
                        for path, content in expected.items():
                            installed = entrypoint / path
                            with self.subTest(installed=str(installed)):
                                self.assertTrue(installed.is_file(), str(installed))
                                self.assertEqual(content, installed.read_bytes(), str(installed))
                                for destination in re.findall(
                                    r'\[[^\]]+\]\(([^)]+)\)',
                                    installed.read_text(encoding='utf-8'),
                                ):
                                    link = urlsplit(destination)
                                    if not link.scheme and not link.netloc and link.path:
                                        self.assertTrue(
                                            (installed.parent / unquote(link.path)).is_file(),
                                            f'{installed}: {destination}',
                                        )


if __name__ == '__main__':
    unittest.main()
