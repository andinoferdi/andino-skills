import json
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from urllib.parse import unquote

from ai_rules import cli
from ai_rules.domain.statuses import Scope
from ai_rules.catalog import load_catalog
from ai_rules.hosts.adapters import build_host_adapters
from ai_rules.hosts.invocation import invocation_paths, invocation_ready

SKILLS = Path(__file__).resolve().parents[1] / "skills"
FAMILY = SKILLS / "andino-workflow"


def files(root):
    return {path.relative_to(root).as_posix(): path.read_bytes() for path in root.rglob("*")
            if path.is_file() and "__pycache__" not in path.parts}


def broken_links(root):
    """Relative Markdown links of a skill folder that lead to no file."""
    return [f"{path.relative_to(root).as_posix()}: {target}"
            for path in root.rglob("*.md")
            for target in re.findall(r"\]\(([^)#\s]+)", path.read_text(encoding="utf-8"))
            if "://" not in target and not target.startswith("mailto:")
            and not (path.parent / unquote(target)).is_file()]


class AndinoFamilyInstallationTests(unittest.TestCase):
    def setup_bundled(self, host, project):
        output = StringIO()
        with redirect_stdout(output):
            result = cli.main(["setup", "--host", host, "--scope", "project",
                               "--project-root", str(project), "--state-dir", str(project / "state"),
                               "--capability", "andino-workflow", "--source", "bundled",
                               "--yes", "--non-interactive"])
        self.assertEqual(0, result, output.getvalue())
        return output.getvalue()

    def test_every_host_gets_every_file_of_the_family_and_its_members(self):
        expected = {name: files(SKILLS / name) for name in ("andino-workflow", "focus", "search-first")}
        for folder in sorted((FAMILY / "skills").iterdir()):
            content = files(folder)
            content["SKILL.md"] = content.pop("GUIDE.md")
            expected[f"andino-{folder.name}"] = content
        with tempfile.TemporaryDirectory() as temporary:
            for host, adapter in build_host_adapters(load_catalog().hosts).items():
                with self.subTest(host=host):
                    project = Path(temporary) / host
                    project.mkdir()
                    self.setup_bundled(host, project)
                    skills = adapter.skill_target(Scope.PROJECT, project)
                    self.assertEqual(set(expected), {path.name for path in skills.iterdir()})
                    for name, content in expected.items():
                        self.assertEqual(content, files(skills / name), name)
                        self.assertEqual([], broken_links(skills / name), name)
                        for command in invocation_paths(adapter, Scope.PROJECT, name, project):
                            self.assertTrue(invocation_ready(command), command)
                            self.assertIn((skills / name / "SKILL.md").as_posix(),
                                          command.read_text(encoding="utf-8"))
                    before = {path: path.stat().st_mtime_ns for path in skills.rglob("*") if path.is_file()}
                    self.assertIn("NO_OP", self.setup_bundled(host, project))
                    self.assertEqual(before, {path: path.stat().st_mtime_ns
                                              for path in skills.rglob("*") if path.is_file()})

    def test_bundled_install_places_workflow_and_all_member_skills(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            project = root / "project"
            project.mkdir()
            state = root / "state"

            result = cli.main([
                "setup", "--host", "codex", "--scope", "project",
                "--project-root", str(project), "--state-dir", str(state),
                "--capability", "andino-workflow", "--source", "bundled",
                "--yes", "--non-interactive",
            ])
            self.assertEqual(0, result)

            skills_root = project / ".agents" / "skills"
            self.assertTrue((skills_root / "andino-workflow" / "SKILL.md").is_file())

            member_skills = [
                d for d in skills_root.iterdir()
                if d.name.startswith("andino-") and d.name != "andino-workflow"
            ]
            portfolio_file = skills_root / "andino-workflow" / "references" / "portfolio.json"
            manifest_data = json.loads(portfolio_file.read_text(encoding="utf-8"))
            expected_ids = {"andino-" + name for name in manifest_data["members"]}
            self.assertEqual(expected_ids, {d.name for d in member_skills})

            # Codex lists every SKILL.md below a skills folder, so each name may appear once.
            names = [re.search(r"^name: *(\S+)", path.read_text(encoding="utf-8"), re.M)[1]
                     for path in skills_root.rglob("SKILL.md")]
            self.assertEqual(sorted({"andino-workflow", "focus", "search-first"} | expected_ids), sorted(names))

            for sample in ("andino-brainstorming", "andino-tdd", "andino-debugging"):
                skill_file = skills_root / sample / "SKILL.md"
                self.assertTrue(skill_file.is_file())
                content = skill_file.read_text(encoding="utf-8")
                self.assertIn(f"name: {sample}", content)
                self.assertIn("Andino Workflow Member Skill", content)

    def test_claude_code_install_and_clean_removal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            project = root / "project"
            project.mkdir()
            state = root / "state"

            result = cli.main([
                "setup", "--host", "claude-code", "--scope", "project",
                "--project-root", str(project), "--state-dir", str(state),
                "--capability", "andino-workflow", "--source", "bundled",
                "--yes", "--non-interactive",
            ])
            self.assertEqual(0, result)

            claude_skills = project / ".claude" / "skills"
            self.assertTrue((claude_skills / "andino-workflow" / "SKILL.md").is_file())
            self.assertTrue((claude_skills / "andino-brainstorming" / "SKILL.md").is_file())

            # Remove capability
            rem_res = cli.main([
                "remove", "--host", "claude-code", "--scope", "project",
                "--project-root", str(project), "--state-dir", str(state),
                "--capability", "andino-workflow", "--source", "bundled",
                "--yes", "--non-interactive",
            ])
            self.assertEqual(0, rem_res)
            self.assertFalse((claude_skills / "andino-workflow").exists())
            self.assertFalse((claude_skills / "andino-brainstorming").exists())


    def test_opencode_install_places_all_member_slash_commands_and_cleans_manual_legacy(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            project = root / "project"
            project.mkdir()
            state = root / "state"

            # Pre-create legacy manual command
            cmd_dir = project / ".opencode" / "commands"
            cmd_dir.mkdir(parents=True, exist_ok=True)
            legacy_file = cmd_dir / "manual-agent-skills.md"
            legacy_file.write_text("---\ndescription: legacy\n---\nbody")

            result = cli.main([
                "setup", "--host", "opencode", "--scope", "project",
                "--project-root", str(project), "--state-dir", str(state),
                "--capability", "andino-workflow", "--source", "bundled",
                "--yes", "--non-interactive",
            ])
            self.assertEqual(0, result)

            self.assertFalse(legacy_file.exists())
            self.assertTrue((cmd_dir / "andino-workflow.md").is_file())
            self.assertTrue((cmd_dir / "andino-brainstorming.md").is_file())
            self.assertTrue((cmd_dir / "andino-tdd.md").is_file())

            # Verify all member commands are present
            skills_root = project / ".agents" / "skills"
            portfolio_file = skills_root / "andino-workflow" / "references" / "portfolio.json"
            self.assertTrue(portfolio_file.is_file(), portfolio_file)
            manifest_data = json.loads(portfolio_file.read_text(encoding="utf-8"))
            for member in manifest_data["members"]:
                cmd_path = cmd_dir / f"andino-{member}.md"
                self.assertTrue(cmd_path.is_file(), f"Missing command: {cmd_path.name}")
                content = cmd_path.read_text(encoding="utf-8")
                self.assertIn("---", content)
                self.assertIn("description:", content)


if __name__ == "__main__":
    unittest.main()
