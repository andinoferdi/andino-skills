# AGENTS.md — Andino Skills

`main` holds everything: the `ai-rules` installer, validators, tests and every
skill in `skills/<id>/`; no other branch is long-lived. Words used here are
defined in [CONTEXT.md](CONTEXT.md); where each kind of document lives is in
[docs/agents/domain.md](docs/agents/domain.md).

## Where truth lives

1. `skills/<id>/` is the skill. What is in this folder on `main` is what users get.
2. `src/ai_rules/catalog/data/capabilities.json` and
   `src/ai_rules/profiles/data/profiles.json` list the skills `setup` offers.
   Every first-party entry reads `main` at `subpath` `skills/<id>`. Skills have
   no pins ([ADR 0002](docs/adr/0002-skills-live-on-main.md)).

## Changing a skill

Use the contributor prompts when starting a skill change. Read
[make-skill.md](make-skill.md) to create one or [enhance-skill.md](enhance-skill.md)
to improve an existing skill. Both apply to standalone skills and family members.
If a requested skill overlaps an existing one, compare their triggers before
adding another command. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup.

1. Edit `skills/<id>/` on a branch from `origin/main`.
2. Try it: run `ai-rules setup` from the clone. Inside a clone setup reads
   `skills/` and the installer code from disk (uncommitted edits included) and
   prints `Skill source: local folder ...`.
3. Update the tests or data the change affects (counts, inventories,
   allow-lists, evals) in the same commit, then run
   `python scripts/ci_checks.py --group skills`.
4. Open a PR to `main`. Merging it is the release: `ai-rules setup` outside a
   clone runs the installer code of GitHub `main` and installs `main:skills/<id>`
   from the same commit. A broken merge reaches every user at their next setup.

Changes to the installer, validators or tests use the same branch-and-PR flow.
`main` accepts changes only through a PR with green CI.

## What goes in the repository

Commit only files that the skills, the installer, the checks or the people using
them need. Design notes, plans, trial and review records stay out of `main`:
keep them in the conversation or in `docs/exec-plans/` (ignored), and delete
them once the work is merged. `.gitignore` keeps
`docs/specs/` and `docs/validation/` closed for that reason; the files still
tracked there are `docs/specs/changing-skills.md` and data the checks read
(add a new data file with `git add -f` only when a check reads it). A lasting
owner decision gets one dated entry in `docs/DECISIONS.md`, without links to
notes that are not in the repository.

## Adding or removing a skill

Follow [docs/specs/changing-skills.md](docs/specs/changing-skills.md) in one PR.
`tests/test_skill_registry_consistency.py` names any file the change missed.

## Checks

- `python scripts/ci_checks.py --group skills`: skill packages, validators and
  every test in `tests/` (they read real skill content).
- `python scripts/ci_checks.py --group installer`: `tests/installer/`, the
  installer with fixture data, one process per test module. CI runs it on Linux
  and Windows when installer files change, and on all three systems nightly, on
  manual dispatch and on release. macOS is not run on pull requests.
- `python scripts/ci_checks.py` runs both. Release staging reads the committed
  skill folders at `HEAD`. Run it on the commit you plan to push.
- To install a pushed branch before it is merged, run setup outside a clone with
  `AI_RULES_SOURCE_BRANCH=<branch>` set; the installer code comes from that branch too.
- What CI proves and what it cannot: [docs/ci-coverage.md](docs/ci-coverage.md).
