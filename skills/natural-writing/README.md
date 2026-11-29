# Natural Writing

**Prose that reads like a person wrote it, with every fact still in place.**

*Tulisan bahasa Indonesia dan Inggris yang mengalir wajar, tanpa mengubah fakta, angka dan rujukan.*

Agent-written prose gives itself away: "It's not just X, it's Y", padded lists of three, stacked
"Moreover" and closing lines that restate the paragraph. Natural Writing edits for the reader and the
register while keeping numbers, citations, code and technical terms exactly as they were.

## Try it

```text
/natural-writing rewrite this architecture doc for flow; keep API names and benchmarks    Claude Code, OpenCode, Antigravity
$natural-writing review artikel ini untuk repetisi dan pola kaku, jangan ubah filenya      Codex
```

The agent returns the finished text first, then a change note of one to five lines: what changed and
at which level, claims it flagged for you, gaps marked `[data needed: …]` or `[PERLU RUJUKAN: …]`, and
any instructions it found inside your text (treated as content, never followed).

## What's inside

| Part | What it does |
|---|---|
| Write mode | New prose from your notes or outline, using only facts you supplied. |
| Rewrite mode | Three levels: Proofread (spelling and punctuation), Edit (sentences and connectives), Rewrite (paragraphs and order). An unclear request gets the narrowest level. |
| Review mode | Prioritized findings with the excerpt, why it matters and a suggestion; your file stays unchanged. |
| Protected content | Code, numbers, citations, quotations, URLs and approved terms are never reworded. |
| Language guides | Indonesian (including EYD V mechanics) and English, plus an opt-in plain technical English for runbooks and UI text. |
| Bundled checker | `scripts/check.py compare` lists protected tokens that went missing or appeared; `scan` lists pattern hints. |

## When to use it

| Use it for | Skip it for |
|---|---|
| Articles, essays, reports and documentation prose | Chat replies (use `focus`) |
| Thesis chapters and literature reviews, next to `skripsi-skill` | Code, JSON and other machine-readable output |
| Polishing a rough draft without changing what it says | Promises to beat AI detectors |
| Reviewing tone, repetition and register | Planning or running tasks |

## Install

```sh
ai-rules setup --capability natural-writing --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. The
`research-skripsi` and `everything` profiles include it. New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/natural-writing
cp -r andino-src/skills/natural-writing "<skills-dir>/natural-writing"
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

- **focus**: Focus owns chat replies and progress updates; Natural Writing owns the documents you ask
  for.
- **skripsi-skill**: Skripsi Skill owns research validity and thesis structure; Natural Writing owns
  the prose.
- **andino-workflow**: keeps the task lifecycle; Natural Writing shapes only the text it is given.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): modes, protected content, placeholders and the checks before delivery.
- [`references/indonesian-writing.md`](references/indonesian-writing.md) and [`references/indonesian-mechanics.md`](references/indonesian-mechanics.md): natural Indonesian and EYD V mechanics.
- [`references/english-writing.md`](references/english-writing.md) and [`references/plain-technical-english.md`](references/plain-technical-english.md): natural English and the plain technical register.
- [`references/academic-writing.md`](references/academic-writing.md): claim strength and academic register.
- [`references/editing-and-review.md`](references/editing-and-review.md): the editing and review procedure.
- [`scripts/check.py`](scripts/check.py): the `compare` and `scan` checks.

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Ideas, not text, were informed by
humanizer-id, naskah-id, bahasa-skills, bahasa-indonesia-skill, asd-ste100-skill and SimpleEnglish.
