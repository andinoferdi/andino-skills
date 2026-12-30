import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ai_rules import cli
from ai_rules.catalog import load_catalog


def every_skill():
    from ai_rules.agent_defaults import DOMAIN_MAP, MEMBER_MAP
    return frozenset(name for _label, entries in MEMBER_MAP + DOMAIN_MAP for name, _text in entries) | {
        "andino-workflow", "focus"}


class AgentDefaultsTests(unittest.TestCase):
    def setUp(self):
        self._temp = tempfile.TemporaryDirectory()
        self.home = Path(self._temp.name) / "home"
        self.home.mkdir()
        self.state = Path(self._temp.name) / "state"
        self.hosts = load_catalog().hosts

    def tearDown(self):
        self._temp.cleanup()

    def test_host_instruction_paths(self):
        expected = {
            "codex": "~/.codex/AGENTS.md",
            "claude-code": "~/.claude/CLAUDE.md",
            "opencode": "~/.config/opencode/AGENTS.md",
            "antigravity-cli": "~/.gemini/AGENTS.md",
            "antigravity-ide": "~/.gemini/AGENTS.md",
        }
        self.assertEqual(expected, {h: self.hosts[h].global_instructions_path for h in expected})
        self.assertEqual("toml", self.hosts["codex"].mcp_config_format)

    def test_render_lists_only_detected_items(self):
        from ai_rules.agent_defaults import END, START, render_block
        block = render_block("id", frozenset({"andino-workflow", "focus", "threejs-skills"}), ("graphify",))
        self.assertTrue(block.startswith(START + "\n# Aturan kerja bawaan untuk semua tugas\n"))
        self.assertTrue(block.endswith(END + "\n"))
        self.assertIn("- MCP yang terpasang di host ini: `graphify` (peta relasi kode; cek ulang ke kodenya).", block)
        self.assertNotIn("`playwright`", block)
        self.assertIn("`threejs-skills`", block)
        self.assertNotIn("`impeccable`", block)
        self.assertNotIn("`search-first`", block)
        self.assertNotIn("`clone-website`", block)
        self.assertIn("pakai hanya jika lebih efektif", block)  # no andino-delegation
        self.assertNotIn("`andino-delegation`", block)

    def test_render_english(self):
        from ai_rules.agent_defaults import render_block
        block = render_block("en", frozenset(), ())
        self.assertIn("# Working defaults for every task", block)
        self.assertIn("- No MCP server was detected on this host.", block)
        with self.assertRaises(ValueError):
            render_block("fr", frozenset(), ())

    def test_render_is_reference_for_task_prompts(self):
        from ai_rules.agent_defaults import render_block
        for language, heading in (("id", "## Baca prompt tugas"), ("en", "## Read the task prompt")):
            block = render_block(language, frozenset(), ())
            self.assertIn(heading, block)
            positions = [block.index(f"- {slot}:") for slot in
                         ("`Skills`, `Tools/MCP`", "`Mode`", "`Task`", "`Context/evidence`", "`Done when`",
                          "`Constraints`")]
            self.assertEqual(sorted(positions), positions)
            for mode in ("`brainstorm first`", "`plan only`", "`just do it`"):
                self.assertIn(mode, block)

    def test_each_language_stays_in_its_language(self):
        import re
        from ai_rules.agent_defaults import MCP_NOTES, render_block
        skills = every_skill()
        mcps = tuple(MCP_NOTES) + ("custom-server",)
        english_words = {"the", "and", "if", "with", "when", "only", "fallback", "member", "connect",
                         "source", "codebase", "screenshot", "performance", "network", "default"}
        indonesian_words = {"yang", "dan", "jika", "atau", "untuk", "dengan", "tidak", "sebelum"}
        for language, banned in (("id", english_words), ("en", indonesian_words)):
            block = render_block(language, skills, mcps)
            prose = re.sub(r"`[^`]*`|<!--.*?-->", " ", block)
            words = set(re.findall(r"[a-z]+", prose.lower()))
            self.assertEqual(set(), words & banned, language)
        self.assertEqual(render_block("id", skills, mcps).count("\n"), render_block("en", skills, mcps).count("\n"))

    def test_named_choices_win(self):
        from ai_rules.agent_defaults import render_block
        cases = (("en", "Keep every skill, phase and order the user names",
                  ("always in this order", "Do not load members the task does not need", "must be")),
                 ("id", "Pertahankan setiap skill, fase dan urutan yang disebut user",
                  ("selalu dengan urutan ini", "Jangan memuat anggota yang tidak dibutuhkan", "wajib")))
        for language, kept, gone in cases:
            block = render_block(language, frozenset({"andino-workflow"}), ())
            self.assertIn(kept, block)
            for phrase in gone:
                self.assertNotIn(phrase, block, language)

    def test_design_conflict_example_needs_its_skill(self):
        from ai_rules.agent_defaults import render_block
        for language in ("id", "en"):
            self.assertNotIn("`design-taste-frontend`", render_block(language, frozenset(), ()))
            self.assertIn("`design-taste-frontend`", render_block(language, frozenset({"design-taste-frontend"}), ()))

    @staticmethod
    def _full():
        return every_skill(), ("chrome-devtools", "context7", "graphify", "playwright", "rea")

    def test_render_word_budget(self):
        from ai_rules.agent_defaults import render_block
        # The skill map takes about 400 of these words; it is what an agent sees on a host that hides descriptions.
        for language, limit in (("en", 1600), ("id", 1480)):
            self.assertLess(len(render_block(language, *self._full()).split()), limit, language)

    def test_size_and_always_rules_lead_every_variant(self):
        from ai_rules.agent_defaults import render_block
        rules = {
            "en": ("## Which instruction wins", "## Size the task first", "## Always",
                   "**Full effort, whatever the limit.**", "**Research before you build.**", "**Report, then wait**",
                   "**Cause before fix.**", "## Pick the skill", "## Read the task prompt"),
            "id": ("## Instruksi mana yang menang", "## Ukur tugasnya dulu", "## Selalu",
                   "**Usaha penuh, berapa pun sisa limit.**", "**Riset sebelum membuat.**", "**Lapor, lalu tunggu**",
                   "**Penyebab sebelum perbaikan.**", "## Pilih skill", "## Baca prompt tugas"),
        }
        for language, phrases in rules.items():
            for skills in (frozenset(), self._full()[0]):
                block = render_block(language, skills, ())
                positions = [block.index(phrase) for phrase in phrases]
                self.assertEqual(sorted(positions), positions, language)

    def test_only_a_large_task_waits_for_review(self):
        # In 24 trial runs one gate for every task stopped 5 of 6 clear, reversible ones; three sizes stopped none
        # of them and still stopped every large one.
        from ai_rules.agent_defaults import render_block
        for language, small, normal, large, waits in (
                ("en", "| Small |", "| Normal |", "| Large |", "wait for the user's review"),
                ("id", "| Kecil |", "| Biasa |", "| Besar |", "tunggu tinjauan user")):
            for skills in (frozenset(), self._full()[0]):
                rows = {key: next(line for line in render_block(language, skills, ()).splitlines()
                                  if line.startswith(key)) for key in (small, normal, large)}
                self.assertIn(waits, rows[large])
                self.assertNotIn(waits, rows[small])
                self.assertNotIn(waits, rows[normal])

    def test_research_covers_large_tasks_and_unknown_rules(self):
        from ai_rules.agent_defaults import render_block
        for skills in (frozenset(), self._full()[0]):
            block = render_block("en", skills, ())
            for phrase in ("for every large task, also when the project seems to answer it or you feel sure",
                           "a legal or business rule", "open at least two of the pages found",
                           "A search snippet does not count"):
                self.assertIn(phrase, block)

    def test_skill_map_lists_each_installed_skill_and_drops_the_rest(self):
        from ai_rules.agent_defaults import DOMAIN_MAP, MEMBER_MAP, render_block
        names = [name for _label, entries in MEMBER_MAP + DOMAIN_MAP for name, _text in entries]
        self.assertEqual(sorted(set(names)), sorted(names), "a skill has one place in the map")
        for language in ("en", "id"):
            full = render_block(language, *self._full())
            for name in names:
                self.assertIn(f"`{name}`", full)
            one = render_block(language, frozenset({"andino-workflow", "andino-handoff"}), ())
            self.assertEqual(1, sum(line.startswith("- **") and "\u00b7" not in line and "`andino-handoff`" in line
                                    for line in one.splitlines()))
            self.assertNotIn("`andino-planning`", one)
            self.assertNotIn("{}", full)

    def test_mcp_server_without_a_note_is_only_named(self):
        from ai_rules.agent_defaults import render_block
        self.assertIn("- MCP servers installed on this host: `custom`, `rea` (reverse engineering of local artifacts).\n",
                      render_block("en", frozenset(), ("rea", "custom")))

    def test_no_line_undoes_the_strict_rules(self):
        from ai_rules.agent_defaults import render_block
        english, indonesian = (render_block(language, *self._full()) for language in ("en", "id"))
        for gone in ("only when that need exists", "`just do it`, the default"):
            self.assertNotIn(gone, english)
        for gone in ("hanya saat kebutuhan itu ada", "`just do it`, perilaku bawaan"):
            self.assertNotIn(gone, indonesian)

    def test_honesty_line_in_every_variant(self):
        from ai_rules.agent_defaults import render_block
        for skills in (frozenset(), self._full()[0]):
            self.assertIn("Judge a claim, the user's or your own, on evidence, and change position only for new",
                          render_block("en", skills, ()))
            self.assertIn("Nilai klaim, milik user maupun milikmu, dari buktinya, dan ubah posisi hanya kalau",
                          render_block("id", skills, ()))

    def test_subagent_limit_is_concurrent_and_raisable(self):
        from ai_rules.agent_defaults import render_block
        self.assertIn("At most 3 run at once, not in total; up to 5 when the user approves that for one run.",
                      render_block("en", *self._full()))
        self.assertIn("Maksimal 3 berjalan bersamaan, bukan total; sampai 5 jika user menyetujuinya untuk satu pekerjaan.",
                      render_block("id", *self._full()))

    def test_guards_and_orchestration_present(self):
        from ai_rules.agent_defaults import render_block
        block = render_block("en", *self._full())
        for phrase in ("## Tools", "Stop a search or fix loop", "read only the matching range",
                       "Retry only a transient failure, at most twice", "count the units first",
                       "orchestration loop in `andino-workflow`", "Default to none"):
            self.assertIn(phrase, block)

    def test_test_runs_are_sized_in_every_variant(self):
        from ai_rules.agent_defaults import render_block
        for skills, mcps in (self._full(), (frozenset(), ())):
            english, indonesian = render_block("en", skills, mcps), render_block("id", skills, mcps)
            for phrase in ("the full suite once, before the push", "planning runs no full suite",
                           "past 10 minutes", "name the tests that were not run"):
                self.assertIn(phrase, english)
            for phrase in ("seluruh suite sekali saja, sebelum push", "saat planning jangan jalankan seluruh suite",
                           "lebih dari 10 menit", "sebutkan test yang tidak dijalankan"):
                self.assertIn(phrase, indonesian)

    def test_generic_variants_keep_guards(self):
        from ai_rules.agent_defaults import render_block
        english, indonesian = render_block("en", frozenset(), ()), render_block("id", frozenset(), ())
        self.assertNotIn("`andino-workflow`", english)
        self.assertIn("count the units first", english)
        self.assertIn("hitung unitnya dulu", indonesian)
        self.assertIn("Retry only a transient failure", english)
        self.assertEqual(indonesian.count("\n"), english.count("\n"))

    def test_duplicates_merged(self):
        from ai_rules.agent_defaults import render_block
        block = render_block("en", *self._full())
        for once in ("open at least two", "never claim it was used", "installs (packages or MCP servers)",
                     "Keep every skill, phase and order the user names"):
            self.assertEqual(1, block.count(once), once)

    def test_prompt_guide_layer_one_block_matches_renderer(self):
        import re
        from ai_rules.agent_defaults import render_block
        readme = (Path(__file__).resolve().parents[2] / "docs/how-to-prompt.md").read_text(encoding="utf-8")
        shown = re.search(r"```markdown\n(<!-- ai-rules:global-defaults:start -->.*?"
                          r"<!-- ai-rules:global-defaults:end -->\n)```",
                          readme.replace("\r\n", "\n"), re.S).group(1)
        self.assertEqual(render_block("en", *self._full()), shown)

    def test_detect_mcp_formats(self):
        from ai_rules.agent_defaults import detect_mcp_servers
        (self.home / ".claude.json").write_text(json.dumps({"mcpServers": {"context7": {}, "rea": {}}}), encoding="utf-8")
        (self.home / ".codex").mkdir()
        (self.home / ".codex/config.toml").write_text('[mcp_servers.playwright]\ncommand = "npx"\n', encoding="utf-8")
        (self.home / ".config/opencode").mkdir(parents=True)
        (self.home / ".config/opencode/opencode.json").write_text(json.dumps({"mcp": {"servers": {"graphify": {}}}}), encoding="utf-8")
        (self.home / ".gemini/config").mkdir(parents=True)
        (self.home / ".gemini/config/mcp_config.json").write_text("{not json", encoding="utf-8")
        self.assertEqual((("context7", "rea"), None), detect_mcp_servers(self.hosts["claude-code"], self.home))
        self.assertEqual((("playwright",), None), detect_mcp_servers(self.hosts["codex"], self.home))
        self.assertEqual((("graphify",), None), detect_mcp_servers(self.hosts["opencode"], self.home))
        names, warning = detect_mcp_servers(self.hosts["antigravity-ide"], self.home)
        self.assertEqual((), names)
        self.assertIn("MCP config unreadable", warning)

    def _targets(self, host_ids, language="id", planned=None):
        from ai_rules.agent_defaults import plan_targets, read_state
        return plan_targets([self.hosts[h] for h in host_ids], self.home, language,
                            planned or {}, read_state(self.state)["files"])

    def _apply(self, host_ids, **kwargs):
        from ai_rules.agent_defaults import reconcile
        return reconcile(self._targets(host_ids), self.state, apply=True,
                         replace_unmanaged=kwargs.get("replace", False), home=self.home)

    def test_install_appends_and_preserves_existing(self):
        from ai_rules.agent_defaults import START
        claude = self.home / ".claude/CLAUDE.md"
        claude.parent.mkdir()
        claude.write_bytes(b"@RTK.md\n")
        self.assertEqual("INSTALL", self._apply(["claude-code"])[0].status)
        text = claude.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("@RTK.md\n\n" + START + "\n"))
        before = claude.read_bytes()
        self.assertEqual("CURRENT", self._apply(["claude-code"])[0].status)
        self.assertEqual(before, claude.read_bytes())
        record = json.loads((self.state / "agent-defaults.json").read_text())["files"][str(claude)]
        self.assertEqual(["claude-code"], record["hosts"])
        self.assertFalse(record["created"])

    def test_crlf_preserved(self):
        claude = self.home / ".claude/CLAUDE.md"
        claude.parent.mkdir()
        claude.write_bytes(b"@RTK.md\r\n")
        self._apply(["claude-code"])
        data = claude.read_bytes()
        self.assertNotIn(b"\n", data.replace(b"\r\n", b""))
        self.assertEqual("CURRENT", self._apply(["claude-code"])[0].status)

    def test_update_when_mcp_changes(self):
        self._apply(["claude-code"])
        (self.home / ".claude.json").write_text(json.dumps({"mcpServers": {"playwright": {}}}), encoding="utf-8")
        self.assertEqual("UPDATE", self._apply(["claude-code"])[0].status)
        self.assertIn("`playwright`", (self.home / ".claude/CLAUDE.md").read_text(encoding="utf-8"))

    def test_edited_block_is_conflict(self):
        self._apply(["claude-code"])
        claude = self.home / ".claude/CLAUDE.md"
        edited = claude.read_text(encoding="utf-8").replace("## Tanya dulu", "## Izin saya")
        claude.write_text(edited, encoding="utf-8")
        result = self._apply(["claude-code"])[0]
        self.assertEqual("CONFLICT", result.status)
        self.assertEqual(edited, claude.read_text(encoding="utf-8"))

    def test_unrecorded_block_requires_replace(self):
        from ai_rules.agent_defaults import END, START
        claude = self.home / ".claude/CLAUDE.md"
        claude.parent.mkdir()
        manual = f"@RTK.md\n\n{START}\nmanual\n{END}\n"
        claude.write_text(manual, encoding="utf-8")
        self.assertEqual("CONFLICT", self._apply(["claude-code"])[0].status)
        self.assertEqual(manual, claude.read_text(encoding="utf-8"))
        self.assertEqual("REPLACE", self._apply(["claude-code"], replace=True)[0].status)
        self.assertNotIn("manual", claude.read_text(encoding="utf-8"))
        self.assertTrue(any((self.state / "backups").rglob("*-CLAUDE.md")))

    def test_shared_gemini_file_written_once(self):
        targets = self._targets(["antigravity-cli", "antigravity-ide"])
        self.assertEqual(1, len(targets))
        self.assertEqual(("antigravity-cli", "antigravity-ide"), targets[0].hosts)
        self.assertEqual(self.home / ".gemini/AGENTS.md", targets[0].path)

    def test_opencode_fallback_warning(self):
        (self.home / ".claude").mkdir()
        (self.home / ".claude/CLAUDE.md").write_text("x\n", encoding="utf-8")
        result = self._apply(["opencode"])[0]
        self.assertEqual("INSTALL", result.status)
        self.assertIn("instead of falling back to ~/.claude/CLAUDE.md", result.message)

    def test_remove_strips_block_and_deletes_created_file(self):
        from ai_rules.agent_defaults import remove
        claude = self.home / ".claude/CLAUDE.md"
        claude.parent.mkdir()
        claude.write_bytes(b"@RTK.md\n")
        self._apply(["claude-code", "codex"])
        results = {r.path: r.status for r in remove(self.state, paths=None, apply=True)}
        self.assertEqual({claude: "REMOVED", self.home / ".codex/AGENTS.md": "REMOVED"}, results)
        self.assertEqual(b"@RTK.md\n", claude.read_bytes())
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())

    def run_cli(self, *argv):
        out = io.StringIO()
        with patch.object(cli, "_home", return_value=self.home), contextlib.redirect_stdout(out):
            code = cli.main(list(argv) + ["--state-dir", str(self.state)])
        return code, out.getvalue()

    def _stub_executor(self):
        from ai_rules.execution.executor import ExecutionResult
        return type("Stub", (), {"execute": lambda self, plan, dry_run, yes: ExecutionResult(False, ())})()

    def test_setup_dry_run_previews_without_writing(self):
        code, out = self.run_cli("setup", "--host", "claude-code", "--source", "bundled",
                                 "--dry-run", "--non-interactive", "--agent-defaults")
        self.assertEqual(0, code, out)
        self.assertIn("agent-defaults -> claude-code: PREVIEW INSTALL", out)
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def test_non_interactive_without_flag_writes_nothing(self):
        code, out = self.run_cli("setup", "--host", "claude-code", "--source", "bundled",
                                 "--dry-run", "--non-interactive")
        self.assertEqual(0, code, out)
        self.assertNotIn("agent-defaults", out)
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def test_setup_apply_writes_block(self):
        with patch.object(cli, "_executor_for_plan", return_value=self._stub_executor()):
            code, out = self.run_cli("setup", "--host", "claude-code", "--source", "bundled", "--yes",
                                     "--non-interactive", "--agent-defaults", "--defaults-language", "en")
        self.assertEqual(0, code, out)
        text = (self.home / ".claude/CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("# Working defaults for every task", text)
        self.assertIn("`andino-workflow`", text)  # planned by the minimal profile, not yet on disk

    def test_update_reuses_recorded_language(self):
        self.test_setup_apply_writes_block()
        (self.home / ".claude.json").write_text(json.dumps({"mcpServers": {"rea": {}}}), encoding="utf-8")
        with patch.object(cli, "_executor_for_plan", return_value=self._stub_executor()):
            code, out = self.run_cli("update", "--source", "bundled", "--yes", "--non-interactive")
        self.assertIn("agent-defaults -> claude-code: UPDATE", out)
        self.assertIn("MCP servers installed on this host",
                      (self.home / ".claude/CLAUDE.md").read_text(encoding="utf-8"))

    def test_update_does_not_install_unrecorded_hosts(self):
        self.test_setup_apply_writes_block()
        with patch.object(cli, "_executor_for_plan", return_value=self._stub_executor()):
            code, out = self.run_cli("update", "--host", "codex", "--source", "bundled", "--yes",
                                     "--non-interactive")
        self.assertNotIn("agent-defaults -> codex", out)
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())

    def test_project_scope_skips_agent_defaults(self):
        project = Path(self._temp.name) / "project"
        project.mkdir()
        code, out = self.run_cli("setup", "--host", "claude-code", "--source", "bundled", "--dry-run",
                                 "--non-interactive", "--agent-defaults", "--scope", "project",
                                 "--project-root", str(project))
        self.assertIn("agent-defaults: SKIPPED", out)

    def test_interactive_declined_confirmation_writes_nothing(self):
        from ai_rules.interactive import InteractiveSelection
        with patch.object(cli, "prompt_selection", return_value=InteractiveSelection(("claude-code",), "minimal", ())), \
             patch.object(cli, "prompt_agent_defaults", return_value=(True, "id")) as ask, \
             patch.object(cli, "prompt_confirmation", return_value=False), \
             patch.object(cli, "_actual_state", return_value={}), \
             patch.object(cli, "print_setup_banner"):
            code, out = self.run_cli("setup", "--source", "bundled")
        ask.assert_called_once()
        self.assertIn("PREVIEW INSTALL", out)
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def test_doctor_and_remove_cli(self):
        self.test_setup_apply_writes_block()
        for name in ("andino-workflow", "focus", "search-first"):  # what a real install leaves on disk
            (self.home / ".claude/skills" / name).mkdir(parents=True)
            (self.home / ".claude/skills" / name / "SKILL.md").write_text("# x\n", encoding="utf-8")
        code, out = self.run_cli("doctor", "--host", "claude-code", "--source", "bundled")
        self.assertIn("agent-defaults -> claude-code: VERIFIED", out)
        code, out = self.run_cli("remove", "--agent-defaults", "--yes")
        self.assertEqual(0, code, out)
        self.assertIn("REMOVED", out)
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def setup_interactively(self, answer, *argv):
        """A plain `andino setup` at a terminal; `answer` is what the missing-block question returns."""
        from ai_rules.interactive import InteractiveSelection
        selection = InteractiveSelection(("claude-code",), "minimal", ())
        with patch.object(cli, "prompt_selection", return_value=selection), \
             patch.object(cli, "prompt_agent_defaults", return_value=(True, "en")), \
             patch.object(cli, "prompt_missing_block", return_value=answer, create=True) as asked, \
             patch.object(cli, "prompt_confirmation", return_value=True), \
             patch.object(cli, "_actual_state", return_value={}), \
             patch.object(cli, "_executor_for_plan", return_value=self._stub_executor()), \
             patch.object(cli, "print_setup_banner"):
            code, out = self.run_cli("setup", "--source", "bundled", *argv)
        return code, out, asked

    def installed_then_deleted(self):
        self.test_setup_apply_writes_block()
        claude = self.home / ".claude/CLAUDE.md"
        claude.unlink()
        return claude

    def test_interactive_setup_reinstalls_a_deleted_file_when_asked_to(self):
        claude = self.installed_then_deleted()
        code, out, asked = self.setup_interactively(True)
        self.assertEqual(0, code, out)
        self.assertTrue(claude.is_file(), out)
        self.assertIn("# Working defaults for every task", claude.read_text(encoding="utf-8"))
        asked.assert_called_once_with(claude, deleted=True, screen=None)

    def test_interactive_setup_skips_a_deleted_file_and_asks_again(self):
        claude = self.installed_then_deleted()
        for _run in range(2):
            code, out, asked = self.setup_interactively(False)
            self.assertEqual(0, code, out)
            self.assertIn("agent-defaults -> claude-code: SKIPPED", out)
            self.assertFalse(claude.exists())
            asked.assert_called_once()

    def test_cancelling_the_question_changes_nothing(self):
        claude = self.installed_then_deleted()
        code, out, _asked = self.setup_interactively(None)
        self.assertEqual(0, code, out)
        self.assertIn("setup cancelled; no changes made", out)
        self.assertFalse(claude.exists())

    def test_reinstalling_a_removed_block_keeps_the_rest_of_the_file(self):
        claude = self.installed_then_deleted()
        claude.write_bytes(b"@RTK.md\n")
        code, out, asked = self.setup_interactively(True)
        self.assertEqual(0, code, out)
        self.assertTrue(claude.read_text(encoding="utf-8").startswith("@RTK.md\n\n<!-- ai-rules:"))
        asked.assert_called_once_with(claude, deleted=False, screen=None)

    def test_no_question_when_nothing_is_missing_or_the_flag_already_answers(self):
        self.test_setup_apply_writes_block()
        _code, _out, asked = self.setup_interactively(True)
        asked.assert_not_called()
        (self.home / ".claude/CLAUDE.md").unlink()
        for flag in ("--replace-agent-defaults", "--dry-run"):
            _code, _out, asked = self.setup_interactively(True, flag)
            asked.assert_not_called()

    def apply_without_a_terminal(self):
        with patch.object(cli, "_executor_for_plan", return_value=self._stub_executor()):
            return self.run_cli("setup", "--host", "claude-code", "--source", "bundled", "--yes",
                                "--non-interactive", "--agent-defaults")

    def test_a_missing_block_message_says_what_happened_and_what_to_run(self):
        claude = self.installed_then_deleted()
        code, out = self.apply_without_a_terminal()
        self.assertEqual(1, code, out)
        self.assertIn("the file was deleted; to reinstall run: andino setup --replace-agent-defaults", out)
        self.assertIn("andino remove --agent-defaults --host claude-code --yes", out)
        claude.write_bytes(b"@RTK.md\n")
        code, out = self.apply_without_a_terminal()
        self.assertIn("the managed block was removed from the file", out)

    def test_an_edited_block_message_names_the_command(self):
        self.test_setup_apply_writes_block()
        claude = self.home / ".claude/CLAUDE.md"
        claude.write_text(claude.read_text(encoding="utf-8").replace("## Ask first", "## Mine"), encoding="utf-8")
        code, out = self.apply_without_a_terminal()
        self.assertEqual(1, code, out)
        self.assertIn("edited locally; preserved, to overwrite it (backup kept) run: andino setup "
                      "--replace-agent-defaults", out)

    def test_forgetting_a_deleted_file_succeeds(self):
        self.installed_then_deleted()
        code, out = self.run_cli("remove", "--agent-defaults", "--host", "claude-code", "--yes")
        self.assertIn("ABSENT", out)
        self.assertEqual(0, code, out)


if __name__ == "__main__":
    unittest.main()
