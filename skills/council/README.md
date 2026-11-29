# Council

**Five independent advisors pressure-test a costly decision before you commit.**

A single agent tends to agree with however you framed the question. Council gives the same neutral
brief to five advisors who argue from opposite angles, has their answers reviewed without names, and
hands back one recommendation with exactly one first step.

## Try it

```text
/council rebuild the billing pipeline in Go or optimize the existing Node service?    Claude Code, OpenCode, Antigravity
$council PostgreSQL partitioning or sharding for our telemetry data?                  Codex
```

The agent writes one brief with every fact tagged `[verified]`, `[reported]`, `[assumption]` or
`[unknown]`. Five advisors answer it without seeing each other. Three reviewers rank the answers as
Responses A-E without knowing who wrote them. The main agent then checks the deciding claims against
their tags and writes the verdict.

## What's inside

```text
                    DECISION BRIEF
   Contrarian · First Principles · Expansionist · Outsider · Executor
                 ANONYMOUS PEER REVIEW
              VERDICT AND ONE FIRST STEP
```

| Part | What it does |
|---|---|
| Five lenses | Contrarian (failure modes), First Principles (the real question), Expansionist (upside), Outsider (what a newcomer would not get), Executor (what happens on Monday morning). |
| Peer review | Each reviewer names the strongest answer, challenges the weakest claim and says what everyone missed. |
| Verdict | Recommendation, where the advisors agree, where they clash, blind spots, what would change the verdict, and one first action. In Indonesian too. |
| Run budget | 8 subagents in waves of at most 3, mid-tier models at medium or low effort, announced before anything starts. Hosts without subagents get a labeled single-agent review. |

## When to use it

| Use it for | Skip it for |
|---|---|
| Architecture forks that are hard to undo | Simple facts and lookups |
| Library or stack choices with real trade-offs | Cosmetic preferences |
| Replace-or-refactor decisions | Routine bug fixes and drafting |
| Method choices in thesis research | Decisions that are already settled |

## Install

```sh
ai-rules setup --capability council --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. The `everything`
profile includes it, and setup installs Focus with it. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/council
cp -r andino-src/skills/council "<skills-dir>/council"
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

- **andino-workflow**: keeps scope, planning and verification. Council returns a decision and one
  next action, and never starts a second plan.
- **focus**: shapes how the verdict is written.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): when to convene, the run budget, host limits and the verdict layout.
- [`references/prompts.md`](references/prompts.md): advisor, reviewer and single-agent templates, plus the chair checklist.
- [`references/worked-example.md`](references/worked-example.md): one complete run.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Inspired by
[Ole Lehmann's LLM Council](https://github.com/aiwithremy/claude-skills-llm-council) and
[Andrej Karpathy's llm-council](https://github.com/karpathy/llm-council); no text or code from them
is included.
