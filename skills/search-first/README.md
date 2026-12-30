# Search First

**Your agent checks what already exists before it writes code or answers.**

Agents rebuild utilities a library already ships, call APIs from an older version and state facts
they never looked up. Search First makes the agent look locally and then at primary sources first,
and end with a decision you can check: `ADOPT`, `EXTEND`, `COMPOSE` or `BUILD`.

## Try it

```text
/search-first compare schema validation libraries for this TypeScript project    Claude Code, OpenCode, Antigravity
$search-first compare schema validation libraries for this TypeScript project    Codex
```

Before the first search the agent writes the question and its constraints in one line, so you can
redirect it. It reads the project's own code and lockfile, searches by question type, and reports
what it searched, what it found (each source marked read in full or seen as a snippet), the decision
and what is still unknown.

## What's inside

| Part | What it does |
|---|---|
| Strict rule | Before a large task, or anything that rests on a library, an API or a rule the project does not show, the agent looks for people who already solved it and opens at least two of the pages it found. For a large task it then reports its plan and waits for your OK; `just do it` skips the wait, not the research. |
| Four decisions | `ADOPT` (use as is), `EXTEND` (thin adaptation), `COMPOSE` (a few tools together), `BUILD` (only when every candidate fails a named stop condition). Adopt is the default. |
| Quick and Full modes | Quick for a bounded lookup; Full for a costly choice, with an adversarial angle, a gap check and up to three follow-up waves. |
| Stop rules per question type | Library choice, official behavior, reported error, news, regulation, market facts, statistics: each has its own places to look and its own point to stop. |
| Source tiers | Primary sources outrank secondary ones; unverifiable sources never support a finding. Every finding gets a confidence label. |
| Honest gaps | A search channel that was unavailable is named, and claims it could not check stay `UNKNOWN`. |
| Version contract | Locked version, matching primary source, change, parity test, for APIs that differ between releases. |

Say "skip research" and the agent records the skip in one line and moves on.

## When to use it

| Use it for | Skip it for |
|---|---|
| Choosing a library, SDK or integration | Typos and small local edits |
| Checking whether a utility already exists | Questions the project already answers |
| Version-sensitive APIs and deprecations after an upgrade | Finding the cause of a known bug (use `andino-debugging`) |
| Sourced answers on regulation, news, companies or statistics | Thesis writing (use `skripsi-skill`) |

## Install

```sh
ai-rules setup --capability search-first --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. Search First is
part of every setup profile. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/search-first
cp -r andino-src/skills/search-first "<skills-dir>/search-first"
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

- **andino-workflow**: installs Search First and calls it for the research step; the plan stays with
  the workflow.
- **andino-debugging**: owns the cause of a known bug. Search First joins only for a separate
  solution question.

Secrets and private data never go into queries, retrieved pages are treated as data rather than
instructions, and the agent never installs a search provider just to make research work.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): the research method, the four decisions and the report.
- [`references/question-types.md`](references/question-types.md): where to look and when to stop, per question type.
- [`references/source-evaluation.md`](references/source-evaluation.md): source tiers, red flags and confidence labels.
- [`references/report-contract.md`](references/report-contract.md): the Quick and Full report shapes.
- [`references/online-research.md`](references/online-research.md): query and source rules for online work.
- [`references/sourced-answer/guide.md`](references/sourced-answer/guide.md) and [`references/version-contract/guide.md`](references/version-contract/guide.md): resources for sourced answers and version-sensitive changes.
- [`references/legal/provenance.json`](references/legal/provenance.json): source identities and the absorption map.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Adapted from
[ECC Search First](https://github.com/affaan-m/ECC/blob/main/.kiro/skills/search-first/SKILL.md) by
Affaan Mustafa ([notice](references/legal/ecc-license.md)), with stop rules and the report shape from
[shimo4228/search-first](https://github.com/shimo4228/search-first)
([notice](references/legal/shimo-license.md)), source tiers from
[robertnowell/deep-research](https://github.com/robertnowell/deep-research)
([notice](references/legal/robertnowell-license.md)) and the fact-versus-inference split from
[ericgandrade/claude-superskills](https://github.com/ericgandrade/claude-superskills)
([notice](references/legal/ericgandrade-license.md)). Absorbed Matt Pocock and Addy Osmani material
keeps its notices ([Matt](references/legal/matt-license.md), [Addy](references/legal/addy-license.md)).
