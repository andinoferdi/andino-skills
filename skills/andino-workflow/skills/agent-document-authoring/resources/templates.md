# Templates

Read this when starting a new agent document. Each template is a set of slots: fill a slot
only when the document has something for it, and delete the rest, heading included. A slot
filled to match the template costs every reader and tells them nothing.

## Choosing the shape

| Shape | Structure | Fits |
| --- | --- | --- |
| Root and spokes | A short entry file plus disclosed references | Several branches that share a few universal rules |
| Router | One file naming other documents or skills and when to reach for each | More documents or hand-run skills than people remember |
| Sequenced phases | One file per phase, each reached after the previous one ends | Long procedures where later steps pull attention from the current one |
| Flat catalog | One file of peer rules under uniform headings | Review rules and checklists applied as a whole |

## Root guidance (AGENTS.md, CLAUDE.md)

Always loaded, so every line pays on every turn.

```markdown
# <Project> agent guide

<What this repository is, only when the code does not make it obvious.>

## Rules for every task
- <A convention the code does not show, stated as the target behavior.>
- <A guardrail that cannot be phrased positively>, and <what to do instead>.

## Gotchas
- <A fact no file or error message reveals, with its consequence.>

## When to read more
- <Leading word>: `<path>`.
```

Commands, scripts and directory trees the agent can read from the repository stay out.

## Project reference set

The documents agents read for one repository, written or audited together. Each file has one
job:

| File | Job |
| --- | --- |
| `AGENTS.md` | Root guidance above, plus the order of sources when documents disagree |
| `CLAUDE.md` | The single line `@AGENTS.md`, so Claude Code reads the same file |
| `CONTEXT.md` | Domain terms and what each means in this repository |
| `docs/adr/` | One record per architectural decision already in the code, once its reason is known |
| `docs/OPEN-QUESTIONS.md` | What the code and documents do not answer, each question naming the file it blocks |

Per-domain files under `docs/` join only when `AGENTS.md` would grow too long without them.
Rules for the set; the last four each answer a failure an agent made without them
([reference-set example](reference-set-example.md)):

- Audit before writing: mark every existing document as reference or work record (plan, test
  log, finished spec, change note). Work records leave the set; propose their deletion.
- Change an existing reference file only after the owner approves a proposal or diff.
- Write an ADR only when its reason is known. An unknown reason is a question in
  `docs/OPEN-QUESTIONS.md`, never an ADR that says "not recorded".
- A file that does not exist is an open question, never an entry in the order of sources.
- Write inside the repository folder only.

A person can ask for the set with this request. Its Constraints repeat the rules so the
request still holds where this skill is not loaded:

```text
Skills: andino-agent-document-authoring, andino-documentation-and-adrs
Mode: brainstorm first
Task: prepare the reference documents agents read in this repository:
- AGENTS.md: what the project is, rules the code does not show, gotchas, the order of sources when documents disagree, and pointers to other documents
- CLAUDE.md containing the single line @AGENTS.md
- CONTEXT.md: domain terms and their meanings
- docs/adr/: one ADR for each architectural decision already used in the code
- per-domain documents under docs/ only when AGENTS.md would grow too long without them
Context/evidence: read the code, README, config and existing docs first. If the repository already has documents, audit them first and separate reference from work records (plans, test logs, finished specs).
Done when: every rule points to its source, in the code or in my answers; nothing the agent can read straight from the repository (commands, folder trees) is copied; open points are in docs/OPEN-QUESTIONS.md; there is a list of files created, changed and proposed for deletion.
Constraints:
- do not guess the reason for a decision; ask me
- write no plans, test notes or documents agents do not read
- delete nothing and commit nothing until I approve
- change no existing reference file until I approve; show a proposal or diff first
- write an ADR only when its reason is known; otherwise record it in docs/OPEN-QUESTIONS.md
- never use a file that does not exist as a source of truth
- write nothing outside the repository folder
```

## Disclosed reference

Reached only through a pointer.

```markdown
# <Topic>

<The branch this file serves, in one sentence.>

## <Concept>
<Definition, rules and caveats together under one heading.>

## Done when
- <The observable state that ends the work this file governs.>
```

## Pointer lines

```markdown
- Schema changes: `docs/db.md`.
- Releases: `docs/release.md`, before tagging a version.
```

Leading word first, one trigger per branch, no summary of the target.

## Skill description

Model-invoked, when the agent must find the skill on its own:

```yaml
description: Use when <first trigger branch>, or when <second distinct branch>.
```

User-invoked, when only a person fires it (Claude Code field; see
[skill mechanics](skill-mechanics.md) for other hosts):

```yaml
description: <One line telling a person what the skill does.>
disable-model-invocation: true
```

## Router skill

```markdown
---
name: <team>-workflows
description: Index of the team's hand-run skills.
disable-model-invocation: true
---

# <Team> workflows

| Need | Skill | Skip when |
| --- | --- | --- |
| <situation> | `/<skill>` | <near miss> |
```
