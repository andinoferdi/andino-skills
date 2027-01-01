# Contributing

Thanks for helping. `main` is the release: what is merged reaches every user at their next
`andino setup`, so every change goes through a pull request with green CI.

## Start with a skill

| Goal | Contributor prompt | What to supply |
|---|---|---|
| Create a skill or member | [make-skill.md](make-skill.md) | A proposed name, example request and reference skill |
| Improve a skill or member | [enhance-skill.md](enhance-skill.md) | Its current name, an example that falls short and a reference skill |

Copy the prompt into your coding agent, fill in the first lines and review the
research before making changes. For a small fix, go straight to the files below.

## Set up

You need Python 3.11+ and Git. On Windows use a short clone path. If you plan to
contribute from a fork, clone your fork and target this repository's `main` in the PR.

```sh
git clone https://github.com/andinoferdi/andino-skills.git
cd andino-skills
python -m pip install -e .
```

## Where things are

| Path | What it holds |
|---|---|
| `skills/<id>/` | the skills users get; this is what most changes touch |
| `skills/<family>/skills/<method>/GUIDE.md` | one member of `andino-workflow` or `threejs-skills` |
| `src/ai_rules/` | the installer behind the `andino` and `ai-rules` commands |
| `scripts/` | validators, the CI entry point and manual evaluation tools |
| `tests/` | skill tests here, installer tests in `tests/installer/` |
| `evals/` | prompts with the expected behaviour, for manual runs with a model |
| `docs/` | specs, decisions and what CI covers |
| `packaging/` | the release binary build |

Words such as *family* or *local source* are defined in [CONTEXT.md](CONTEXT.md).

## Make a change

1. Start a branch from the latest upstream `main`.
2. Edit the files.
3. Run `ai-rules setup` inside the clone. Look for `Skill source: local folder`.
   This includes uncommitted edits. To keep your normal setup intact, use a
   separate project and state directory. For example, in Bash or Git Bash:

   ```sh
   trial=$(mktemp -d)
   mkdir "$trial/project"
   ai-rules setup --host codex --capability focus --scope project \
     --project-root "$trial/project" --state-dir "$trial/state" --non-interactive --yes
   ```

   Replace `focus` with the skill ID. For a member use its family ID
   (`andino-workflow` or `threejs-skills`). Check the result in
   `$trial/project/.agents/skills/`.
4. Update the tests, counts, inventories or evals your change affects, in the same commit.
5. Run the checks. On Windows use Git Bash; each group takes about 5 minutes.

   ```sh
   python scripts/ci_checks.py --group skills      # you changed a skill
   python scripts/ci_checks.py --group installer   # you changed the installer
   ```

6. On the commit you plan to push, run `python scripts/ci_checks.py`. The release
   staging step reads Git's committed files. Open a pull request to `main` with
   the change and test results. See [CI coverage](docs/ci-coverage.md) for details.

Adding or removing a skill touches more files: follow
[docs/specs/changing-skills.md](docs/specs/changing-skills.md).

## Rules for a skill

- Folder layout, README headings and the one `GUIDE.md` of a family member:
  [Skill layout](docs/specs/changing-skills.md#skill-layout).
- `SKILL.md` frontmatter needs a unique `name` (lowercase letters, digits and hyphens, at most 64
  characters, same as the folder) and a `description` (at most 1024 characters) that says when to
  use the skill and when not to.
- All licenses and notices of a skill go in its `references/license.md`. Keep the notice of
  anything you adapt, and do not invent a source or a license.
- No secrets, personal configuration, empty placeholders, symlinks or submodules.
- A skill gives no permission to commit, push, publish or deploy.
- Claim only behaviour you saw. A passing check shows structure, not what a model will do.

## What goes in the repository

Only files that the skills, the installer, the checks or their users need. Notes, plans and trial
records stay out; `docs/exec-plans/` is ignored by Git for them.
