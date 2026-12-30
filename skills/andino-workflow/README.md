# Andino Workflow

**Your agent works like a careful engineer, and says "done" only with proof.**

Left alone, an agent jumps into code, guesses at the cause of a bug and reports success it never
checked. Andino Workflow picks the right method for each phase of the task (brainstorm, plan, test,
debug, verify) and holds the final report until every `Done when` point has passed a real check.

## Try it

```text
/andino-workflow fix the login redirect loop after the session expires    Claude Code, OpenCode, Antigravity
$andino-workflow fix the login redirect loop after the session expires    Codex
```

The agent finds the cause before it edits anything, writes a test that fails on the bug, fixes it, and
reports each `Done when` point with the check that proved it, plus what it could not verify. Each
member also works on its own: `/andino-tdd`, `/andino-debugging`, `$andino-planning`.

## What's inside

34 member skills, each installed with its own command. The workflow loads only the one the current
phase needs.

| Phase | Members |
|---|---|
| Shape the work (7) | `andino-brainstorming`, `andino-planning`, `andino-plan-execution`, `andino-delegation`, `andino-writing-tickets`, `andino-api-and-interface-design`, `andino-architecture-survey` |
| Build and prove it (9) | `andino-tdd`, `andino-testing`, `andino-debugging`, `andino-verification`, `andino-code-review`, `andino-browser-testing-with-devtools`, `andino-code-simplification`, `andino-constraint-driven-development`, `andino-doubt-driven-development` |
| Ship it safely (8) | `andino-security-and-hardening`, `andino-performance-optimization`, `andino-ci-cd-and-automation`, `andino-shipping-and-launch`, `andino-git-skills`, `andino-deprecation-and-migration`, `andino-observability-and-instrumentation`, `andino-repo-clean` |
| Knowledge and handoff (10) | `andino-handoff`, `andino-documentation-and-adrs`, `andino-agent-document-authoring`, `andino-skill-maker`, `andino-optimize-prompt`, `andino-issue-triage`, `andino-session-diagnostics`, `andino-human-procedure`, `andino-learning-workspace`, `andino-article-shaping` |

Two habits run under every task:

- **One checkpoint.** Progress, decisions and evidence live in one plan file, so another session or
  another agent can resume without replaying the chat.
- **Many similar units.** "Fix every call site" gets a counted list, a second sweep by another method
  and a coverage line at the end ([orchestration loop](references/orchestration.md)).

The selection rules for every member and internal method are in the
[method index](references/internal-method-index.md).

## When to use it

| Use it for | Skip it for |
|---|---|
| Work with more than one step, where the right method matters | Plain questions, code explanations and small edits |
| Bugs of unknown cause and uncertain problems | Replacing a selected skill's own method |
| Resuming earlier work from its checkpoint | Granting permissions you have not given |
| Asking for a phase order: "brainstorm, then council, then plan" | Loading every skill up front |

## Install

```sh
ai-rules setup --capability andino-workflow --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. Every setup
profile includes it, together with Focus and Search First. Setup also installs each `andino-*` member
as its own command, with backups and rollback. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

A manual copy installs only the coordinator. The `andino-*` member commands come only from
`ai-rules setup`.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/andino-workflow
cp -r andino-src/skills/andino-workflow "<skills-dir>/andino-workflow"
```

| Host | Global skills folder | Project skills folder |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.agents/skills/` |
| Antigravity CLI | `~/.gemini/antigravity-cli/skills/` | `.agents/skills/` |
| Antigravity IDE | `~/.gemini/config/skills/` | `.agents/skills/` |

</details>

## Works with

- **focus**: the default voice. The workflow runs the task; Focus shapes how the agent reports it.
- **search-first**: the research step before a library, an integration or an unfamiliar API.
- **council**: five independent advisors when a decision is costly to reverse.
- **ai-codebase-rescue**, **skripsi-skill**, **threejs-skills**: domain methods the workflow hands
  the work to when the task needs them.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): the coordination contract.
- [`references/internal-method-index.md`](references/internal-method-index.md), [`references/method-dispatch.md`](references/method-dispatch.md) and [`references/routing.md`](references/routing.md): how a member gets selected.
- [`references/execution-plan-template.md`](references/execution-plan-template.md): the checkpoint template.
- [`references/orchestration.md`](references/orchestration.md): the multi-unit loop.
- [`references/test-runs.md`](references/test-runs.md): which tests run when, and the time budget.
- [`references/portfolio.json`](references/portfolio.json): the exact member list the installer reads.
- `skills/<member>/`: the 34 members, each with `SKILL.md` and `GUIDE.md`.
- [`references/legal/provenance.md`](references/legal/provenance.md): where each adapted method comes from.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Adapts methods from
[Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills),
[Matt Pocock's skills](https://github.com/mattpocock/skills) and
[Superpowers](https://github.com/obra/superpowers) under MIT
([Addy](references/legal/addy-license.md), [Matt](references/legal/matt-license.md),
[Superpowers](references/legal/superpowers-license.md)).
