"""Entry point of the andino and ai-rules commands.

Inside a clone the clone's own installer code runs, so `git pull` is enough to update it.
Anywhere else the code of GitHub main runs. Either way the installed copy only starts it.
`python -m ai_rules` and the release binaries always run their own code.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from ai_rules.platform import state_root
from ai_rules.release import origin
from ai_rules.release.checkout import find_checkout


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    clone = find_checkout(Path.cwd())
    if clone is None:
        asks_for_help = not argv or {"-h", "--help"} & set(argv)
        return run(argv) if asks_for_help else _run_origin(argv)
    if (clone / "src/ai_rules").resolve() != Path(__file__).resolve().parent:
        return _run_code(clone / "src", argv)
    return run(argv)


def run(argv: list[str] | None = None) -> int:
    """Run this copy's command line; name the fix when a new dependency is not installed yet."""
    try:
        from ai_rules.cli import main as cli_main
        return cli_main(argv)
    except ModuleNotFoundError as exc:
        project = Path(__file__).resolve().parents[2] / "pyproject.toml"
        if not project.is_file():
            raise
        packages = tomllib.loads(project.read_text(encoding="utf-8"))["project"]["dependencies"]
        print(f"ai-rules: the Python package {exc.name} is not installed. Run this once:\n"
              "  python -m pip install " + " ".join(f'"{package}"' for package in packages), file=sys.stderr)
        return 2


def _run_origin(argv: list[str]) -> int:
    with tempfile.TemporaryDirectory(prefix="ai-rules-code-", ignore_cleanup_errors=True) as temp:
        try:
            source, environment = origin.prepare(state_root() / "origin.git", Path(temp))
        except KeyboardInterrupt:
            print("ai-rules: stopped while downloading; nothing changed.", file=sys.stderr)
            return 130
        except (OSError, ValueError) as exc:
            reason = str(exc).partition("\n")[0]
            if os.environ.get("AI_RULES_SOURCE_COMMIT") or os.environ.get("AI_RULES_SOURCE_BRANCH"):
                print(f"ai-rules: {reason}", file=sys.stderr)  # never replace a version asked for by name
                return 2
            print(f"Could not get the newest installer; using the installed copy. {reason}", file=sys.stderr)
            return run(argv)
        return _run_code(source, argv, environment)


def _run_code(source: Path, argv: list[str], environment: dict[str, str] | None = None) -> int:
    path = os.pathsep.join(filter(None, [str(source), os.environ.get("PYTHONPATH")]))
    # Not os.execv: on Windows it gives the prompt back while the new process still runs.
    process = subprocess.Popen([sys.executable, "-P", "-m", "ai_rules", *argv],
                               env=dict(os.environ, **(environment or {}), PYTHONPATH=path))
    while True:
        try:
            return process.wait()
        except KeyboardInterrupt:  # Ctrl+C reaches both processes; let the other one clean up and answer
            continue
