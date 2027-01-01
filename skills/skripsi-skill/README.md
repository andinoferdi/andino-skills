# Skripsi Skill

**Thesis drafts you can defend, built only from evidence you actually have.**

*Teman mengerjakan skripsi, tesis dan disertasi: draf BAB I-V, revisi dosen, cek sitasi, sampai persiapan sidang.*

A thesis needs real sources, a method that survives the examiners and revisions that answer the
supervisor. Skripsi Skill writes the chapter you asked for as connected academic prose and marks every
missing piece (`[PERLU RUJUKAN: …]`, `[PERLU DATA: …]`) instead of inventing sources, numbers or
approvals. Your campus guide always outranks its defaults.

## Try it

```text
/skripsi-skill Judul saya sudah disetujui. Buatkan draf BAB I dari catatan bacaan dan pedoman kampus ini.    Claude Code, OpenCode, Antigravity
$skripsi-skill Sidang saya minggu depan. Siapkan pertanyaan penguji yang paling berisiko.                     Codex
```

The agent delivers the chapter first, in full where the evidence supports it, with visible
placeholders where it does not, then one short note on what to fill in and the next step. It enters
at your current stage and keeps decisions your supervisor already approved.

## What's inside

| Mode | What you get |
|---|---|
| Draft (default) | BAB I-V sections, abstracts or article parts in thesis prose, with placeholders for missing evidence |
| Review and revise | Prioritized review by severity and location, supervisor or examiner simulation, and a revision tracker (lembar revisi) |
| Verify | A check per reference: citation match both ways, existence by DOI or search, claim support, one verdict each |
| Guided | Questions that help you write the chapter yourself, for learning or when your campus forbids AI-written chapters |
| Defense | Sempro and sidang preparation from your actual thesis: risky questions, answer cards, mock rounds |
| Plan | Direction, feasibility, research questions, design, sampling, measurement and analysis plans |

After the thesis, it helps turn it into a journal article (SINTA conventions included).

## When to use it

| Use it for | Skip it for |
|---|---|
| Drafting or reviewing BAB I-V, proposals and abstracts | Polishing one sentence (use `natural-writing`) |
| Literature search, reading and synthesis | Coding work unrelated to the thesis |
| Supervisor or examiner revisions, sempro and sidang preparation | Producing data, results or approvals that do not exist |
| Citation and claim checks, Indonesian campus and journal conventions | General factual research (use `search-first`) |

## Install

```sh
ai-rules setup --capability skripsi-skill --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. The
`research-skripsi` profile installs it with Natural Writing, Andino Workflow, Focus and Search First
(`ai-rules setup --profile research-skripsi --host <host>`). New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

<details>
<summary>Manual install: copy the folder</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/skripsi-skill
cp -r andino-src/skills/skripsi-skill "<skills-dir>/skripsi-skill"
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

- **natural-writing**: register and flow of the prose; Skripsi Skill keeps research validity and
  thesis craft.
- **search-first**: runs the lookups behind citation and claim checks when installed.
- **andino-workflow**: keeps the project lifecycle; Skripsi Skill returns the chapter, the research
  state and its limits.
- **focus**: shapes the conversation around the chapter, never the chapter itself.

Drafts are working drafts for you to verify, understand and revise. Follow your campus rules on AI
use; Guided mode exists for that.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): output contract, modes, authority and routing.
- [`references/writing-craft.md`](references/writing-craft.md): evidence map, paragraph blueprint, length control.
- [`references/writing-bab-1-3.md`](references/writing-bab-1-3.md) and [`references/writing-bab-4-5.md`](references/writing-bab-4-5.md): what each chapter must do.
- [`references/citation-verification.md`](references/citation-verification.md): the reference and claim check.
- [`references/indonesian-academic-conventions.md`](references/indonesian-academic-conventions.md): campus guides, EYD V, citation styles, SINTA, AI use, ethics.
- [`references/thesis-to-article.md`](references/thesis-to-article.md): from thesis to journal article.
- [`assets/worked-example-bab-ii.md`](assets/worked-example-bab-ii.md): one complete worked example.
- [`references/license.md`](references/license.md): every license and third-party notice.

</details>

MIT, see [`references/license.md`](references/license.md). Adapted third-party material
keeps its notices in the same file.
