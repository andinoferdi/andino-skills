# AI Codebase Rescue

**Fix the module that keeps breaking, without losing what still works.**

Rushed and agent-made patches pile up until one area breaks every week and nobody trusts its tests.
AI Codebase Rescue pins current behavior first, then changes one concern at a time and checks after
every step, so the edge cases that already work stay working.

## Try it

```text
/ai-codebase-rescue investigate repeated payment timeout regressions in checkout    Claude Code, OpenCode, Antigravity
$ai-codebase-rescue assess the session refresh code and propose steps, do not edit  Codex
```

The agent records a baseline run and says how far the current tests can be trusted. It ranks where
to start by churn, complexity and consumers, and sweeps for phantom imports, swallowed errors and
duplicated rules that drifted apart. Then it gives every area it inspected one decision and reports
each check as PASS, FAIL or UNVERIFIED.

## What's inside

| Part | What it does |
|---|---|
| Assess mode | Read-only diagnosis: findings, ranked targets and proposed steps. Used when no edits are authorized. |
| Stabilize mode | Pins current behavior (known bugs are pinned, not quietly fixed), then one structure-only or behavior-only step at a time. A red refactor step is reverted, not debugged forward. |
| Remake mode | A clean replacement behind the same contracts, only after an area passes all six remake gates. |
| Five decisions | `KEEP` (works, leave it), `REFACTOR` (same contract, cleaner inside), `REMAKE`, `REMOVE` (proven unused, config and plugin consumers included), `INVESTIGATE` (evidence still missing). |
| Failure signals | A sweep for what rushed or agent-made patches tend to leave behind. Each signal is a lead that needs its own evidence. |

## When to use it

| Use it for | Skip it for |
|---|---|
| Repeated regressions in the same module | Routine one-file bug fixes (use `andino-debugging`) |
| Code the team is afraid to touch because tests cannot be trusted | Cosmetic cleanup, linting or formatting |
| Duplicated logic, swallowed errors or phantom imports from rushed patches | New features |
| A fragile prototype that has to hold up in production | Rewrites justified only by "AI wrote it" |

## Install

```sh
ai-rules setup --capability ai-codebase-rescue --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. The `engineering`
and `everything` profiles include it. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/ai-codebase-rescue
cp -r andino-src/skills/ai-codebase-rescue "<skills-dir>/ai-codebase-rescue"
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

- **andino-workflow**: keeps the plan and the checkpoints, and hands a bounded recovery job to this
  skill, which reports back into that plan.
- On its own, it creates no state file, tag or second plan in your project.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): modes, evidence, decisions, the Stabilize loop, the report.
- [`references/triage-and-hotspots.md`](references/triage-and-hotspots.md): choosing where to start.
- [`references/ai-failure-signals.md`](references/ai-failure-signals.md): signals common in rushed or agent-made patches, and their checks.
- [`references/safety-net-techniques.md`](references/safety-net-techniques.md): characterization tests, known-bug pins, seams.
- [`references/refactoring-moves.md`](references/refactoring-moves.md): step discipline and named moves.
- [`references/rescue-report.md`](references/rescue-report.md) and [`references/worked-example.md`](references/worked-example.md): the report and one complete run.
- [`references/legal/provenance.md`](references/legal/provenance.md): adapted sources and their notices.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Material adapted from Rune and
Wondel.ai is used under their MIT licenses; see [provenance](references/legal/provenance.md).
