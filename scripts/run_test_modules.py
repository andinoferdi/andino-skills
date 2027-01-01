"""Run each test module of a folder in its own process, several at a time.

The tests spend most of their time on subprocesses and file access, and every
module works in its own temporary folders, so modules can overlap. A module is the
unit: its tests still run one after another in one process. Modules import the
ai_rules package of this checkout, also when another copy is installed.
"""

import argparse
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_module(folder: Path, name: str) -> tuple[int, str, float]:
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(
        filter(None, [str(ROOT / "src"), str(ROOT / "tests"), os.environ.get("PYTHONPATH")])))
    command = [sys.executable, "-m", "unittest", "discover", "-s", str(folder), "-p", name]
    if sys.version_info >= (3, 12):
        command += ["--durations", "10"]
    started = time.monotonic()
    done = subprocess.run(command, capture_output=True, text=True, errors="replace", env=env)
    return done.returncode, done.stdout + done.stderr, time.monotonic() - started


def run(folder: Path, jobs: int) -> int:
    names = sorted(path.name for path in folder.glob("test_*.py"))
    if not names:
        print(f"FAIL: No test modules in {folder}", flush=True)
        return 1
    total = 0
    failed = []
    timings = []
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {pool.submit(run_module, folder, name): name for name in names}
        for future in as_completed(futures):
            name = futures[future]
            code, output, seconds = future.result()
            ran = re.search(r"^Ran (\d+) test", output, re.MULTILINE)
            count = int(ran[1]) if ran else 0
            total += count
            timings += [(float(took), test) for took, test in re.findall(r"^(\d+\.\d+)s\s+(.+)$", output, re.MULTILINE)]
            # Python 3.11 exits 0 when a module holds no test; that is not a pass.
            if code or not count:
                failed.append(name)
                print(f"==> {name} failed (exit {code})\n{output}", flush=True)
            else:
                print(f"ok {name}: {count} tests in {seconds:.0f}s", flush=True)
    if timings:
        print("Slowest tests:")
        for took, test in sorted(timings, reverse=True)[:10]:
            print(f"  {took:.1f}s {test}")
    if failed:
        print(f"FAIL: {', '.join(sorted(failed))}", flush=True)
        return 1
    print(f"PASS: {total} tests in {len(names)} modules", flush=True)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 1,
                        help="modules run at the same time (default: one per CPU)")
    args = parser.parse_args()
    # A test may print a character the console cannot; show it as ? instead of crashing.
    sys.stdout.reconfigure(errors="replace")
    return run(args.folder, args.jobs)


if __name__ == "__main__":
    raise SystemExit(main())
