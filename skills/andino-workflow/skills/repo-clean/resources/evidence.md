# Evidence: status, consumers, trial removal and tracing

Steps 2 to 4 of the procedure. Each candidate ends with its status, the mechanisms searched,
every consumer found, and its evidence: an evidence level for a tracked path, a named command
(or "no named command") for an untracked one.

## Status commands

| Question | Command |
| --- | --- |
| Which paths are tracked? | `git ls-files` |
| Which are untracked (`??`) or ignored (`!!`)? | `git status --porcelain --ignored` |
| Which ignored files would Git remove? | `git clean -ndX` (the `-n` makes it a dry run; never run it without `-n`) |
| Which untracked files are not ignored? | `git ls-files --others --exclude-standard` |
| Which tracked files have uncommitted changes? | `git diff --name-only` and `git diff --cached --name-only` |
| Which folders are submodules? | `git submodule status`; also any folder holding its own `.git` |
| How big is a candidate? | `du -sh <path>`; PowerShell: `(Get-ChildItem -Recurse -File <path> \| Measure-Object Length -Sum).Sum` |

A path that `git ls-files` lists is tracked, even when a `.gitignore` pattern also matches it.

## Consumer mechanisms

Search every row of this table for every candidate. A grep for the filename is the first search,
never the only one.

| Mechanism | Where to look | The search that sees it |
| --- | --- | --- |
| CI configuration | `.github/workflows/*.yml`, `.gitlab-ci.yml`, `azure-pipelines.yml`, `Jenkinsfile`, `.circleci/config.yml`, and the Makefile or script targets those jobs call | Read each job's commands. A script that CI runs counts as a consumer, and so does every file that script reads. |
| package manifest | `MANIFEST.in`, `pyproject.toml` (package data, includes), `setup.cfg`, `package.json` (`files`, `exports`, `bin`), `.npmignore`, `Cargo.toml` (`include`), `*.gemspec`, a `Dockerfile` `COPY` | Read the include rules. A pattern such as `include data/*.csv` covers files that no grep names. |
| runtime path built from parts | Code that joins a folder and a variable: `Path(root) / "templates" / f"{name}.txt"`, `path.join(dir, kind + ".json")`, a template-string `import()` | Grep the folder name, then read how the path is built and which values the variable takes. |
| glob | `glob("*.json")`, `rglob`, `fs.readdirSync`, `os.listdir`, test discovery patterns | Find directory listings and glob calls over the candidate's folder; check whether the candidate matches the pattern. |
| tool configuration | Test runners, linters, type checkers, bundlers, pre-commit: `pytest.ini`, `tsconfig.json` `include`, `.eslintrc*`, `vite.config.*`, `.pre-commit-config.yaml` | Read the keys that list paths or patterns. |
| entry-document links | README, `AGENTS.md`, `CLAUDE.md`, CONTEXT, CONTRIBUTING, a docs index | Search for the relative link and for the bare filename. |
| docs-site nav | `mkdocs.yml` `nav`, Docusaurus `sidebars.js`, Sphinx `toctree`, VitePress or Astro sidebar config | A page in the nav is official documentation even when no page links to it. |
| readers outside the repository | Files the package ships, raw-file URLs in documentation, other repositories that fetch a path | Usually not searchable from here. A shipped or documented file stays, or goes to NEEDS-DECISION with that note. |

A test that names a path is not a reader by itself. Read what the test does with the path: a test
that only checks the README does not link to a folder never opens that folder.

When knip (JavaScript and TypeScript) or vulture (Python) is already installed, run it and add its
report as one more search. Never install either.

## Trial removal

For tracked candidates only: a fresh worktree holds tracked files, so an untracked candidate cannot
be tested this way. Create the worktree with `git worktree add` in a temporary folder outside the
repository, remove the candidates there, run the checks, and delete it with `git worktree remove`.
This throwaway worktree is the only worktree this skill creates or removes.

Bash:

```bash
trial=$(mktemp -d)/trial
git worktree add --detach "$trial" HEAD
cd "$trial" && git rm -r -q -- <candidate> <candidate>
<the repository's checks, then each CI command that runs locally>
cd - >/dev/null && git worktree remove --force "$trial"
```

PowerShell:

```powershell
$trial = Join-Path ([IO.Path]::GetTempPath()) ("trial-" + [guid]::NewGuid())
git worktree add --detach $trial HEAD
Push-Location $trial; git rm -r -q -- <candidate> <candidate>
<the repository's checks, then each CI command that runs locally>
Pop-Location; git worktree remove --force $trial
```

- Run the checks the repository names and the commands its CI runs, not only the unit tests. A
  check that cannot run here (it needs a secret, a service or the network) is named in the row as
  not run.
- If the checks need dependencies that live in untracked folders (`node_modules/`, a virtual
  environment), reuse the ones the repository already has: run the repository's own interpreter,
  or link the dependency folder into the worktree (`ln -s <repo>/node_modules node_modules`;
  PowerShell `New-Item -ItemType Junction`). Remove the link before `git worktree remove`
  (`rm node_modules`; PowerShell `cmd /c rmdir node_modules`) so the removal cannot reach the
  real folder. If the checks cannot run without installing something, install nothing: those
  rows are static search only.
- A failing check means one of the removed files is needed. Split the batch and rerun until you
  know which file; that file is KEEP with the failing check named. Never edit the check.
- On Windows, a deep temporary path can pass 260 characters: create the worktree with
  `git -c core.longpaths=true worktree add`.

## File-open tracing

A trace shows which files the checks actually open. Use it where it is cheap; it adds evidence, it
does not replace the consumer search.

Python checks: put this `sitecustomize.py` in a temporary folder outside the repository, never in
the worktree's tracked tree, and run the checks with that folder on `PYTHONPATH`:

```python
import os, sys

_log = open(os.environ["OPEN_LOG"], "a", encoding="utf-8")

def _hook(event, args):
    if event == "open" and isinstance(args[0], str):
        _log.write(os.path.abspath(args[0]) + "\n")

sys.addaudithook(_hook)
```

`PYTHONPATH=<temp> OPEN_LOG=<temp>/opened.txt <the Python check command>`, then look for each
candidate's path in `opened.txt`. This covers Python processes only; files read by other programs
the checks start are missed.

Linux, any language: `strace -f -e trace=openat -o <temp>/opened.txt <check command>`.

Elsewhere there is no portable tracer: say so and rely on the trial removal.

## Evidence levels

Every tracked candidate gets exactly one, written in its row:

- **trial removal green with `<checks>`**: removed in the throwaway worktree, and the named checks
  passed;
- **never opened in a trace**: a trace of the checks shows no open of the candidate;
- **static search only**: neither ran. Such a row is never REMOVE; it goes to NEEDS-DECISION.

A trial removal or a trace says what the checks do. It cannot see a package manifest, the docs-site
nav or a reader outside the repository, so a consumer found by mechanism keeps the file at any
evidence level.

## Regenerability

An untracked candidate comes back only through a named command in the repository: a script in
`package.json`, a Makefile target, a test runner option in its config (`--cov-report=html` in the
pytest settings produces `htmlcov/`; `--junitxml=<path>` produces a results file). Find the command
and the config that makes it write that path, then write "regenerated by `<command>`" in the row.
Without a named command, write "no named command"; the row is not recoverable once deleted.

Propose a `.gitignore` line only for a path a named command regenerates. A deleted tracked file is
kept by git history and gets no ignore line.
