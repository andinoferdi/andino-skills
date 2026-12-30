# Test runs: which tests, when, and for how long

Every member that builds, fixes, checks or delivers code sizes its test runs here. A member decides
what a test must prove; this file decides how much of the suite runs at that moment. It exists
because members that each asked for the full suite added up to about twenty full runs in one
six-task plan, and to planning phases that waited half an hour for tests of code nobody had changed.

**A project rule wins.** When the project instructions, the plan or the user name which tests to
run, reserve a command for CI or rule the full suite out, follow that at every moment below,
delivery included, and list what it left out under **Not run**.

**A fast suite needs no sizing.** When the full suite finishes in under a minute (the last run or
the project's notes show it), run it whenever a check is due. The rest of this file is for slower ones.

## What runs at each moment

| Moment | Run | Leave for later |
| --- | --- | --- |
| Planning, brainstorming, research | The tests of the packages the plan touches, plus quick project checks (type check, lint, build). No full suite: no code changed. Write its command and known duration into the plan. | Full suite, slow modes |
| Before the first edit | The tests of the packages you are about to change, unless an earlier phase ran them on this same code | Full suite |
| While editing | The named test, red then green | Everything else |
| Closing a task or a fix | The tests of each changed package and of the packages that call it directly | Full suite |
| Before delivery: the first push, PR or merge, or the final report when none follows | The full suite, once, on the final code, after review findings are fixed | |
| After an edit that follows the full run | The tests the edit can affect. A new full run only when it changed something most packages use: a shared helper, a schema or migration, configuration, a dependency | |

"Package" is the smallest unit the project's runner accepts: a Go package, a test file or folder, a
workspace.

A failure in the full run that you have not seen before may be older than your change. Run that one
test on the base commit in a disposable copy; that answers it without a full baseline up front.

## Budget

- **10 minutes of test time per phase** (planning, building, delivery), added up over its runs, or
  the budget the user names.
- **Estimate first.** Use the duration of an earlier run or the project's notes; otherwise time one
  package. When a run would pass the budget, ask before starting it: the command, the estimate, and
  what stays unproven without it. Keep doing work that does not depend on the answer. With nobody to
  ask, leave it and list it under Not run with its command.
- **Set a timeout** near the estimate on every run that takes longer than a minute. Do not rerun it
  with a longer timeout after it is hit: narrow it, or report it.

## Keep a run cheap

- **Reuse a result** while the code, the command and the environment are the same. A baseline from
  planning is the baseline for building. Say which commit it covered.
- **Slow modes** (`-race`, coverage, mutation, browser end-to-end) run on the related tests only,
  and only when the change touches what they detect: `-race` for goroutines, locks, shared state or
  transactions that compete.
- **Leave the runner's speed alone.** Do not disable its cache (`-count=1`) or serialise packages
  (`-p=1`) unless the project documents why, such as a shared port or database.
- **Start one heavy run at a time.** Two at once compete for the machine and both take longer.
- **Hand over finished work.** A plan, answer or diff that is ready goes to the user now, with the
  name of the run still going; it does not wait for a test run it does not depend on.

## Report it

One line for what ran and, whenever something was left out, one for what did not:

```text
Tests: <command> -> <passed/failed counts>, <duration>, on <commit or "working tree">
Not run: <suite or mode> - <project rule | over budget | not this phase>; run it with <command>
```

A subset is never reported as the whole suite. Sizing a run is not a skipped check under the
[strict rules](../SKILL.md#strict-rules): every changed behaviour still has a test that was seen
failing and then passing, and what did not run is named.
