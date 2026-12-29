<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo/andino-skills-horizontal-dark.svg">
    <img alt="Andino Skills: an A whose crossbar is a check mark, next to the words andino skills" src="docs/brand/logo/andino-skills-horizontal.svg" width="420">
  </picture>
</p>

<h1 align="center">Andino Skills</h1>

<p align="center">
  <strong>Done means proven.</strong> · <em>Selesai berarti terbukti.</em><br>
  Agent skills for Claude Code, Codex, OpenCode and Antigravity, in English and Bahasa Indonesia.<br>
  Your agent says "done" only after every <code>Done when</code> point has passed a real check.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-15171C"></a>
  <img alt="Hosts: Claude Code, Codex, OpenCode, Antigravity" src="https://img.shields.io/badge/hosts-Claude%20Code%20·%20Codex%20·%20OpenCode%20·%20Antigravity-D97A00">
  <img alt="Languages: English and Bahasa Indonesia" src="https://img.shields.io/badge/bahasa-English%20·%20Indonesia-15171C">
</p>

Your AI coding agent replies "Fixed!" and nothing ran. It rewrites working code on a guess, calls an
API that does not exist and tries the same failed idea twice. Andino Skills gives the agent the habits
of a careful engineer: find the cause first, write the test first, research before adopting a
library, and prove each point of your finish line before it reports.

## What "done means proven" looks like

An illustrative session. You write the finish line once:

```text
Task: fix the login redirect loop after the session expires.

Done when:
- Expired sessions land on /login once, with no loop.
- A regression test covers it and passes.
```

Without the skills, the agent edits a file and replies "Fixed! The redirect should work now." With
Andino Skills, `andino-debugging` finds the cause before any edit, `andino-tdd` writes the failing test
first, and `andino-verification` holds the report until each line above has evidence:

```text
Done when, checked:
- Expired session → /login once: reproduced before the fix, gone after (manual run).
- Regression test: tests/auth/test_expiry.py fails on the old code, passes now.
Not verified: logout on mobile Safari (no device here).
```

> **Untuk developer Indonesia:** tulis prompt dalam bahasa Indonesia, dan
> `andino setup --agent-defaults --defaults-language id` memasang aturan dasar agent dalam bahasa
> Indonesia juga. `focus` dan `natural-writing` punya panduan bahasa Indonesia sendiri, dan
> `skripsi-skill` menemani pengerjaan skripsi sesuai pedoman kampus.

## Quick Start

You need Python 3.11+, Git and one of the supported agents.

```sh
git clone https://github.com/andinoferdi/andino-skills.git
cd andino-skills
python -m pip install -e .
andino setup
```

Install once. After that, `andino setup` works from any folder and always brings the newest version from
GitHub `main`. Inside the clone it uses the clone as it is, so there you run `git pull` first. Keep the
clone where it is: `-e` starts the command from that folder.

Setup asks for your agent and a profile; pick **Minimal** the first time. Start a new agent session
and the skills are ready: `/andino-workflow` in Claude Code, OpenCode and Antigravity,
`$andino-workflow` in Codex. `andino` and `ai-rules` are the same command.

<details>
<summary>No Python? Use the standalone binary</summary>

Download the binary for your system from
[Releases](https://github.com/andinoferdi/andino-skills/releases/latest)
(`ai-rules-windows-x64.exe`, `ai-rules-macos-arm64` or `ai-rules-linux-x64`), check it against
`SHA256SUMS`, and run it with the same commands:

```sh
# Windows (PowerShell)
.\ai-rules-windows-x64.exe setup

# macOS / Linux
chmod +x ai-rules-linux-x64 && ./ai-rules-linux-x64 setup
```

</details>

<details>
<summary>Windows: keep the clone path short</summary>

Some Three.js example files sit deep inside `skills/`. Keep the clone folder under about 100
characters (for example `C:\Users\you\andino-skills`) or run `git config --global core.longpaths true`
before cloning.

</details>

<details>
<summary>Update, check, remove and scripted setup</summary>

```sh
# Install the engineering profile for Claude Code in this project
ai-rules setup --host claude-code --profile engineering --scope project --project-root . --yes --non-interactive

# Update installed skills, check their health, write the agent defaults block
ai-rules update --host claude-code --profile engineering --scope project --project-root . --yes --non-interactive
ai-rules doctor --host claude-code --scope project --project-root .
ai-rules setup --host claude-code --agent-defaults --defaults-language id --yes --non-interactive
```

Inside a clone, setup installs the skills from its `skills/` folder and prints
`Skill source: local folder ...`; anywhere else it downloads them from GitHub `main`.

| Flag | Source |
|---|---|
| `--source auto` (default) | `skills/` inside a clone, otherwise GitHub `main` |
| `--source local` | `skills/` in the clone you are in, uncommitted edits included |
| `--source latest` | GitHub `main`, even inside a clone |
| `--source bundled` | the skills packaged inside a release binary |

The installer code comes from the same place as the skills: the clone you are in, otherwise the same
commit of GitHub `main`. Run it only in clones you trust. A release binary always uses its own code.

Outside a clone, the first run downloads the repository (about 95 MB) into `~/.ai-rules/origin.git`;
later runs fetch only what changed. Offline, setup uses the copy downloaded earlier and says so. If a
new version causes trouble, set `AI_RULES_SOURCE_COMMIT` to an earlier commit from the
[history](https://github.com/andinoferdi/andino-skills/commits/main) and run setup again outside a
clone. Going back can take a minute or two; the next setup without it returns to the newest version.

```sh
# Windows (PowerShell)
$env:AI_RULES_SOURCE_COMMIT = "a87975b"; andino setup; Remove-Item Env:AI_RULES_SOURCE_COMMIT

# macOS / Linux
AI_RULES_SOURCE_COMMIT=a87975b andino setup
```

Installed before with `python -m pip install .`, or coming from the old branch-per-skill installer?
Run `git pull` and `python -m pip install -e .` once, then `andino setup`; it updates your skills in
place. Repeat the install only after you move the clone. When a new version needs another Python
package, setup prints the command that installs it. No `Skill source:` line still means an old copy:
find it with `where.exe ai-rules` (Windows) or `which -a ai-rules` (macOS, Linux) and remove it.

</details>

<details>
<summary>Change a skill and use it right away</summary>

1. Edit the files in `skills/<name>/` in your clone.
2. Run `ai-rules setup` again from the clone. It installs your edit, no commit needed.
3. Start a new agent session so the agent reads the new version.
4. Happy with it? Open a pull request. Everyone who runs `ai-rules setup` after the merge gets it.

Setup never overwrites a skill you edited by hand inside an agent's skill folder (for example
`~/.claude/skills/focus`). It stops, keeps your file and tells you.

</details>

<details>
<summary>Where each agent finds the skills</summary>

| Agent | Global folder | Project folder | Command |
|---|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | `/andino-workflow` |
| Codex | `~/.agents/skills/` | `.agents/skills/` | `$andino-workflow` |
| OpenCode | `~/.config/opencode/skills/` | `.agents/skills/` | `/andino-workflow` |
| Antigravity CLI | `~/.gemini/antigravity-cli/skills/` | `.agents/skills/` | slash command or the native `skill` tool |
| Antigravity IDE | `~/.gemini/config/skills/` | `.agents/skills/` | slash command or the native `skill` tool |

</details>

## What you get

| Skill | What it does for you | Reach for it when |
|---|---|---|
| [andino-workflow](skills/andino-workflow) | Picks the right method for each phase and holds "done" until every check passes. Brings 34 member skills (`andino-tdd`, `andino-debugging`, `andino-planning` ...). | Any task with more than one step |
| [focus](skills/focus) | Replies open with the answer, sized to the question, in English or Indonesian, and judge your claims on evidence rather than on how you framed them. | Always on with the workflow |
| [search-first](skills/search-first) | Checks the project and primary sources before building, and ends in `ADOPT`, `EXTEND`, `COMPOSE` or `BUILD`. | Choosing a library, checking a fact |
| [ai-codebase-rescue](skills/ai-codebase-rescue) | Pins what works, then fixes one concern at a time with a check after each step. | One module keeps breaking |
| [council](skills/council) | Five independent advisors and an anonymous review, ending in one recommendation. | A choice that is costly to undo |
| [natural-writing](skills/natural-writing) | Prose without the usual AI tells, with facts, numbers and citations untouched. | Articles, docs, thesis chapters |
| [skripsi-skill](skills/skripsi-skill) | Thesis chapters, supervisor revisions, citation checks and sidang prep, with no invented evidence. | Skripsi, tesis, disertasi |
| [threejs-skills](skills/threejs-skills) | 149 specialists. Call `$threejs-3d-generator` directly or let the router choose. | 3D scenes, shaders, browser games |
| [WebBased](https://github.com/andinoferdi/andino-skills/tree/WebBased) branch | A. PRIORITAS and 7 daily modules to upload or paste into Claude.ai, ChatGPT or Gemini. | Web chatbots |

Setup profiles pick a bundle for you:

| Profile | Installs |
|---|---|
| **Minimal** (default) | `andino-workflow`, `focus`, `search-first` |
| **Engineering** | Minimal + `ai-codebase-rescue` |
| **Research / Skripsi** | Minimal + `skripsi-skill` + `natural-writing` |
| **Three.js Development** | Minimal + `threejs-skills` |
| **Everything** | All 8 skills |

## How a task runs

```text
  BRAINSTORM          PLAN              BUILD               VERIFY             REPORT
 what and why  ──▶  tasks, files  ──▶  test first,   ──▶  each Done when ──▶  evidence, plus
 you agree on       and checks         real cause         gets a real check   what is unverified
```

You don't have to name the phases: `andino-workflow` picks the member each phase needs. Name them
when you want a specific order, for example "brainstorm first, then council, then plan".

## How to prompt

Write the task in your own words; these labels help the agent find what matters:

```text
Skills: threejs-skills
Mode: brainstorm first

Task: build an interactive solar system with orbital controls.

Context/evidence: reference video [link]

Done when:
- Every planet orbits at its own speed.
- It runs at 60 fps on a mid-range laptop.

Constraints: keep the current page style.
```

The **Done when** list is what the agent has to prove. The full guide,
[How to Prompt](docs/how-to-prompt.md), covers the defaults you write once per agent
(`andino setup --agent-defaults`), which skill or MCP to name, and worked examples.

## Why Andino Skills

Andino Skills builds on [Superpowers](https://github.com/obra/superpowers),
[Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills) and
[Matt Pocock's skills](https://github.com/mattpocock/skills), and credits them in
[Provenance](#provenance-and-licenses). They are excellent; read them. Pick Andino Skills when you want
these together:

| You want | Andino Skills gives you |
|---|---|
| A finish line the agent must prove | A `Done when` contract; `andino-verification` withholds "done" until every point has evidence |
| Your own language | Indonesian agent defaults (`--defaults-language id`), Indonesian guides in `focus` and `natural-writing`, and `skripsi-skill` |
| One setup for every agent you use | One installer for Claude Code, Codex, OpenCode, Antigravity CLI and IDE, with backups, rollback and `doctor` |
| Skills that load only when needed | 34 `andino-*` member skills; the workflow loads the one the current phase needs |
| No name clashes with your other skills | Every workflow member carries the `andino-` prefix |

## Optional add-ons

These skills and MCP tools are installed separately, each from its own project's instructions.
Andino picks one when it is installed and the task needs it; a listing here installs or connects
nothing. Install only what your tasks need.

| For | Skills and tools |
|---|---|
| UI and design | [Taste Skill](https://www.tasteskill.dev/), [Impeccable](https://github.com/pbakaus/impeccable), [AI Website Cloner](https://github.com/JCodesMore/ai-website-cloner-template), [Anti-Slop](https://github.com/miqdadbadjuber/anti-slop) |
| Leaner code and large codebases | [Ponytail](https://github.com/DietrichGebert/ponytail), [Graphify](https://graphify.com/) |
| Marketing and branding | [LinkedIn Skills](https://github.com/sergebulaev/linkedin-skills), [Marketing Skills](https://github.com/coreyhaines31/marketingskills), [Logo Design Skill](https://github.com/kaankiziltug/logo-design-skill) |
| Academic presentations | [Academic PPTX](https://github.com/gabberflast/academic-pptx-skill) |
| Reading web and social links | [Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| Shorter shell output | [RTK](https://github.com/rtk-ai/rtk) |
| Reverse engineering | [REA](https://github.com/morluto/rea) |
| Authorized security testing and bug bounty | [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) |
| Library docs and browser checks (MCP) | [Context7](https://github.com/upstash/context7), [Playwright MCP](https://github.com/microsoft/playwright-mcp), [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| Task-specific MCP | [Git MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/git), [Draw.io MCP](https://www.npmjs.com/package/@drawio/mcp), [StarUML MCP](https://www.npmjs.com/package/staruml-mcp-server), [Premiere Pro MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP), [Cheat Engine MCP bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) |

The methods adapted from Addy Osmani, Matt Pocock and Superpowers ship inside Andino Skills, so their
upstream plugins are not needed. External services still need their own tools and permissions.

## Provenance and licenses

- Code, installer and documentation on `main`: [MIT License](LICENSE), copyright 2026 andinoferdi.
- The Andino Skills name and logo follow the [brand guide](docs/brand/README.md); please do not alter the mark.
- `andino-workflow` adapts techniques from Addy Osmani's Agent Skills, Matt Pocock's skills and Superpowers ([provenance](skills/andino-workflow/references/legal/provenance.md)).
- `focus` credits [Ayoub Ghriss's i-have-adhd](https://github.com/ayghri/i-have-adhd); `search-first` credits [Affaan Mustafa's ECC Search First](https://github.com/affaan-m/ECC/blob/main/.kiro/skills/search-first/SKILL.md); `council` draws on [Ole Lehmann's](https://github.com/aiwithremy/claude-skills-llm-council) and [Andrej Karpathy's](https://github.com/karpathy/llm-council) LLM councils.
- `threejs-skills` keeps the MIT, CC0 and GPL notices of its upstream resources.
- Adding or removing a skill touches a few more files than editing one; the steps are in [AGENTS.md](AGENTS.md).

## Made by Andino

Written and maintained by [Andino Ferdiansah](https://github.com/andinoferdi), a developer from
Indonesia. If the skills save you from a bad "done", star the repo so other developers can find it,
and open an [issue](https://github.com/andinoferdi/andino-skills/issues) with what worked or broke.
