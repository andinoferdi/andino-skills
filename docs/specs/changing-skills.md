# Changing, adding and removing skills

Every first-party skill is a folder in `skills/<id>/` on `main`. Merging a PR to
`main` is the release. See [ADR 0002](../adr/0002-skills-live-on-main.md).

## Skill layout

Every first-party skill has the same shell, so readers and agents find the same
things in the same places. `tests/test_skill_layout.py` checks it.

```
skills/<id>/
  SKILL.md           required: the runtime contract the agent loads
  README.md          required: the human page, with the headings below
  references/        supporting documents the agent reads on demand
    license.md       required: every license notice and provenance record
  scripts/           optional: runnable helpers the skill calls
  assets/            optional: templates copied into the user's work
  skills/<method>/   optional: members of a family skill, one GUIDE.md each
```

- No other top-level entries. Add `scripts/`, `assets/` or `skills/` only when
  the skill uses them; never create an empty folder.
- `references/license.md` is the one license file of a skill: the MIT notice for
  Andino Skills content first, then one section per third-party notice (full
  text, and the files it covers) and the record of absorbed material. No other
  license, notice or provenance file, also not beside an asset or example. A
  family member may keep its own `references/license.md`.
- A family member is one folder, `skills/<method>/`, with one instruction file:
  `GUIDE.md`, frontmatter included. It has no `SKILL.md` and no `README.md`. Codex
  lists every `SKILL.md` below a skills folder, so a second one would show the
  member twice.
- Setup turns the guide into the native skill. `andino-workflow/skills/tdd/` is
  installed as `andino-tdd/`, with `GUIDE.md` named `SKILL.md`. A Three.js
  specialist gets a short generated `SKILL.md` that points to its guide.
- The installed name counts toward the 64-character limit: `andino-<method>`, prefix
  included. In `andino-workflow` the other files of a member do not link its
  `GUIDE.md`, because the installed file has another name; refer to "the skill".
- Every `andino-workflow` guide has the same main sections in the same order, and
  every Three.js guide has the same note under its title. `tests/test_skill_layout.py`
  holds both lists.
- After changing a Three.js file, update its `runtime_sha256` in
  `src/ai_rules/verification/data/threejs_inventory.json`, using LF line endings for
  text. Keep the original source digest.
- `SKILL.md` frontmatter holds only `name` and `description`. Its body headings
  stay specific to the method.

`README.md` is a pitch card for a first-time visitor: these level-2 headings in
this order, and nothing invented. Show what the agent does; never a made-up
transcript or result. Links stay inside the skill folder or are full GitHub URLs,
because the README is copied into installed skill folders.

| Heading | Content |
|---|---|
| `# <Skill name>` | A bold one-line promise on the next line, then one or two sentences: the problem, and what changes. |
| `## Try it` | The real invocation for Claude Code (`/<id> ...`) and Codex (`$<id> ...`) in one code block, then what the agent does, in words. |
| `## What's inside` | A table of the modes, rules, stages or catalog. A large family groups by category and links its full index. |
| `## When to use it` | A table with the columns `Use it for` and `Skip it for`. |
| `## Install` | The `ai-rules setup --capability <id> --host <host>` command, then a collapsed manual install that copies `skills/<id>/` from `main`. |
| `## Works with` | Who owns what when other skills are active. |
| `## Files and license` | A collapsed list of `SKILL.md`, the main references and the license file, then the license line linking `references/license.md`. |

Do not separate sections with `---` rules.

## Changing a skill

1. Branch from `origin/main` and edit `skills/<id>/`.
2. Run `ai-rules setup` from the clone to try it (it reads `skills/` from disk).
3. In the same commit, update whatever the change affects: inventories
   (`src/ai_rules/verification/data/threejs_inventory.json`), counts or allow-lists in
   `scripts/validate_skills.py`, `evals/<id>.json`, and the tests in `tests/`.
4. Run `python scripts/ci_checks.py --group skills`, then open a PR.

## Adding a skill

One PR:

1. `skills/<id>/` with `SKILL.md` (`name: <id>`) and `README.md`.
2. `src/ai_rules/catalog/data/capabilities.json`: copy an existing first-party
   entry; set `id`, and `source` to `branch` `main`, `subpath` `skills/<id>`.
3. `src/ai_rules/profiles/data/profiles.json`: add the id to `everything` and to
   any profile that should install it.
4. `scripts/validate_skills.py`: add the id to `RUNTIME_SKILLS` (a family with
   internal methods gets its own validator instead, like `threejs-skills`).
5. `evals/<id>.json`: at least one `behavior` and one `negative-trigger` case.
6. `src/ai_rules/agent_defaults/text.py`: one entry in `DOMAIN_MAP`, in both languages, then
   refresh the block in `docs/how-to-prompt.md`. A new `andino-workflow` member goes in
   `MEMBER_MAP`; many hosts hide skill descriptions, so this map tells an agent when to use it.
7. `docs/ci-coverage.md` coverage map and the README tables.

Done when `python -m unittest tests/test_skill_registry_consistency.py` and
`python scripts/ci_checks.py` pass.

## Removing a skill

Reverse the seven steps in one PR, and delete tests and fixtures that exist only
for that skill (`tests/test_<id>.py`, `tests/installer/test_<id>.py`,
`evals/<id>*.json`). Installed copies stay on users' machines; setup no longer
offers the skill. Done under the same two checks.
