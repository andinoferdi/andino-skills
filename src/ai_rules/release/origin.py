"""The installer code of GitHub main, for a command used outside a clone."""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import zipfile
from importlib import resources
from pathlib import Path


def prepare(cache: Path, target: Path) -> tuple[Path, dict[str, str]]:
    """Fetch main into `cache`, put its code in `target`, return (folder to import from, environment).

    The environment makes Git answer for the GitHub repository with that same commit from
    `cache`, so setup reads its skills from the commit its code came from, without a second download.
    """
    repository, branch = _source(resources.files("ai_rules.catalog.data").joinpath("capabilities.json").read_text("utf-8"))
    branch = os.environ.get("AI_RULES_SOURCE_BRANCH") or branch
    if not (cache / "HEAD").is_file():
        cache.parent.mkdir(parents=True, exist_ok=True)
        _git("init", "--quiet", "--bare", str(cache))
        print("Downloading Andino Skills from GitHub. The first time can take a minute.", file=sys.stderr, flush=True)
    problem = None
    try:
        _git(f"--git-dir={cache}", "fetch", "--quiet", "--no-tags", "--", repository,
             f"+refs/heads/{branch}:refs/heads/{branch}")
    except ValueError as exc:
        problem = exc
    pinned = os.environ.get("AI_RULES_SOURCE_COMMIT")
    try:
        commit = _git(f"--git-dir={cache}", "rev-parse", "--verify", "--quiet", "--end-of-options",
                      f"{pinned or f'refs/heads/{branch}'}^{{commit}}").decode().strip()
    except ValueError:
        if problem or not pinned:
            raise problem or ValueError(f"no branch {branch} in {repository}") from None
        raise ValueError(f"AI_RULES_SOURCE_COMMIT {pinned} is not in {branch} of {repository}") from None
    if problem:
        date = _git(f"--git-dir={cache}", "show", "--no-patch", "--format=%cs", commit).decode().strip()
        print(f"Could not check GitHub; using the copy downloaded earlier ({commit[:7]}, {date}).",
              file=sys.stderr, flush=True)

    archive = _git(f"--git-dir={cache}", "-c", "core.autocrlf=false", "archive", "--format=zip", commit,
                   "src", "pyproject.toml")
    zipfile.ZipFile(io.BytesIO(archive)).extractall(target)
    source = target / "src"
    # A repository that holds only this commit's branch name and borrows its objects from the cache.
    answer = target / "origin.git"
    _git("init", "--quiet", "--bare", str(answer))
    objects = (cache / "objects").as_posix()
    (answer / "objects/info/alternates").write_text(objects + "\n", encoding="utf-8", newline="\n")
    _git(f"--git-dir={answer}", "update-ref", f"refs/heads/{branch}", commit)
    repository, _ = _source((source / "ai_rules/catalog/data/capabilities.json").read_text("utf-8"))
    count = int(os.environ.get("GIT_CONFIG_COUNT") or 0)
    return source, {
        "GIT_ALTERNATE_OBJECT_DIRECTORIES": os.pathsep.join(
            filter(None, [objects, os.environ.get("GIT_ALTERNATE_OBJECT_DIRECTORIES")])),
        "GIT_CONFIG_COUNT": str(count + 1),
        f"GIT_CONFIG_KEY_{count}": f"url.{answer.as_posix()}.insteadOf",
        f"GIT_CONFIG_VALUE_{count}": repository,
    }


def _source(catalog: str) -> tuple[str, str]:
    """(repository, branch) every first-party skill is read from."""
    return next((row["source"]["repository"], row["source"]["branch"])
                for row in json.loads(catalog)["capabilities"] if row["ownership"] == "FIRST_PARTY")


def _git(*args: str) -> bytes:
    # A stalled download stops after 20 seconds without data instead of hanging.
    env = {"GIT_HTTP_LOW_SPEED_LIMIT": "1", "GIT_HTTP_LOW_SPEED_TIME": "20", **os.environ, "GIT_TERMINAL_PROMPT": "0"}
    result = subprocess.run(["git", *args], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", "replace").strip() or f"git {args[0]} failed")
    return result.stdout
