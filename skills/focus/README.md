# Focus

**Your agent answers first and drops the filler.**

Agents bury the answer under a preamble, a recap and three caveats. Focus makes every chat reply open
with the answer or the next action, sized to the question, in natural English or Bahasa Indonesia.

## Try it

```text
/focus how do I roll back the last database migration?    Claude Code, OpenCode, Antigravity
$focus how do I roll back the last database migration?    Codex
```

The reply starts with the command to run, then numbered steps of one line each, then one next action.
Installed with Andino Workflow, Focus is on by default. Say `stop focus` to switch it off.

## What's inside

| Part | What it changes |
|---|---|
| Length budget | Each kind of request gets a budget: a simple question gets 1-3 sentences, a how-to at most six one-line steps. |
| Cut rules | Background, side topics and caveats stay only when they change what you do next. |
| Shape rules | Answer first, numbered steps, "step 3 of 5 done" on long work, errors reported as symptom, cause and next check. |
| Language guides | Natural register for Indonesian and English, with 300 example sentences per language. |
| Explanation repair | When an answer did not land: the practical consequence first, the missing context, one concrete example. |

## When to use it

| Use it for | Skip it for |
|---|---|
| Chat answers, steps and status updates that get to the point | Essays, reports and thesis chapters (use `natural-writing`) |
| Clear commands you can run right away | Cutting investigation, testing or verification short |
| Progress reports that say what is done and what is next | Replacing a domain skill's method or deliverable |
| Replies in Indonesian or English that sound like a person | Overriding a style or format you asked for |

## Install

```sh
ai-rules setup --capability focus --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. Focus is part of
every setup profile. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/focus
cp -r andino-src/skills/focus "<skills-dir>/focus"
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

- **andino-workflow**: Focus is its default voice. The workflow runs the task; Focus shapes how the
  agent talks to you about it.
- **natural-writing**: Focus covers the conversation around a document. The document itself follows
  `natural-writing`.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): activation, length budgets, cut and shape rules with Bad/Good examples, when to break the shape.
- [`references/priority-a.md`](references/priority-a.md): A. PRIORITAS, the core communication rules.
- [`references/human-language-indonesia.md`](references/human-language-indonesia.md) and [`references/human-language-english.md`](references/human-language-english.md): the language guides.
- [`references/explanation-repair.md`](references/explanation-repair.md): loaded only when an explanation did not land.
- `references/legal/`: license notices and provenance.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Adapted from
[i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub Ghriss
([notice](references/legal/i-have-adhd-license.md)); absorbed Matt Pocock material keeps its
[notice](references/legal/matt-license.md).
