---
name: andino-planning
description: Use when accepted requirements, an approved design or a spec need an implementation plan, a task breakdown or a writing-plans step before code is written, so that another developer can build the work without the conversation. Operates under Andino Workflow governance.
---

# Write a plan another developer can build from without asking

Internal method ID: `andino-planning` (alias: `planning`).

> **Andino Workflow Member Skill**
> Operates under Andino Workflow: proportional investigation, evidence-based
> decisions, one durable checkpoint and clean handoff. Do not invoke the workflow
> recursively. Loading this resource changes neither tools nor permissions.

## Purpose

Turn accepted requirements into a saved plan that a developer who has not seen this conversation
can build task by task. Assume they write good code once they know the exact interface and the
exact test. What they cannot know is what you decided: which files, which names and signatures,
which values, which tests prove each task, what is blocked and on whom. The plan writes those
down and nothing more, and it has been tried on a copy of the project before anyone builds from
it. The deliverable is the plan file in the [plan template](resources/contract.md#plan-template)
and a short reply to the requester.

## Trigger and non-trigger

Use when:

- a spec, an approved design or accepted requirements need tasks, order and checks before code;
- the user asks for a plan, a task breakdown, an implementation plan or a writing-plans step;
- work spans several files or steps and another session or developer will build it;
- an existing plan must be extended or replanned after the requirements changed.

Do not select for:

- Open product direction, or a requirement only the user can settle: `brainstorming`.
- A one-file change whose edit and check fit in a few lines: do it, or write a LITE plan if the
  user asked for one.
- Executing an accepted plan: `plan-execution`.
- Tracker tickets that agents or people pick up later: `writing-tickets`.
- A bug with an unknown cause: `debugging` first; plan the fix after the cause is proven.

## Select a resource, not a second lifecycle

Load only the resource the current step names. It runs inside this procedure and current
authority; it starts no second plan.

| Current need | Resource | Skip when |
| :--- | :--- | :--- |
| Plan and task templates, readiness, what a step contains, density, drift | [task contract](resources/contract.md) | Never before gate 4 |
| A complete plan end to end, a LITE plan and the transcription anti-pattern | [worked examples](resources/worked-example.md) | The templates are already clear |
| Given/when/then acceptance for behaviour that is still vague | [behavior readiness](resources/behavior-readiness/guide.md) | Acceptance is already concrete |
| A large graph: dependency waves, parallel lanes, shared-state conflicts | [dependency slicing](resources/dependency-slicing/guide.md) | Fewer than about six tasks in one line |
| A recurring operational process or runbook rather than a one-time change | [recurring process](resources/recurring-process/guide.md) | One-time implementation work |

## Prerequisites

- Find the accepted requirements (spec, design, issue or the user's message) and read all of it.
- Find the plan location: the user's path, the project's convention, otherwise
  `docs/exec-plans/active/<task>.md`. Reuse the plan for the same work and keep its decisions
  and evidence. Never overwrite or rename another task's unfinished plan, even one that looks
  stale: use another path, or stop and ask when the path is the same.
- Read the project instructions (`AGENTS.md`, `CLAUDE.md`, README) for commands, test style and
  the quality floor.

## Procedure

Seven gates, in order. Each ends with a **Done when** line; do not start the next gate before it
holds. Edit only the plan, never the project's source, data or accepted spec.

1. **Read the code and run what it documents.** Open every file the work will touch, its callers
   and its tests. Note helpers the plan should reuse and traps: a helper whose behaviour differs
   from its name, a shared file, a runtime that differs between this machine and the target. Run
   the project's quick checks (type check, lint, build) and the tests of the packages the plan
   touches, exactly as written, and record the result, including a command that fails as
   documented and the form that works. The full test suite runs here only when it finishes in
   under a minute; otherwise write its command and known duration into the plan for delivery
   (the workflow's test-run rule, `references/test-runs.md`).
   Only read a script that changes data, deploys or reaches a service. Check what the spec assumes about stored data against the real data or
   schema, read-only: missing values, duplicates, old formats. Done when every file, symbol and
   command the plan will name has been seen or run, each assumption about data is checked, and
   each fact you could not find is written down with where you looked.
2. **Settle the plan-wide decisions.** Write the Goal in one sentence and copy the project-wide
   constraints verbatim into **Global Constraints**. Recompute the spec's own examples. List each
   gap, contradiction and wrong example under **Decisions the spec leaves open**, with your call
   and its reason, for the requester to confirm; when a rule and its example disagree, follow the
   rule. Leave the accepted spec file as it is: correcting it is the requester's decision. Stop
   for an answer only when no task can proceed without it. Turn each unknown into a blocked or
   discovery item: what is missing, who provides it, what the rest does without it, and the seam
   where it plugs in later. Done when no task needs a decision that is not either written in the
   plan or named as blocked.
3. **Map files, slices and order.** List each file to create or modify with its one
   responsibility. Cut the work into vertical slices, each running through the real entry point to
   something a person or test can observe. Fold setup, configuration and documentation into the
   slice that needs them. Split a task that touches more than about five files or two subsystems,
   or whose title needs "and". Then walk the order: an interface is produced before a task
   consumes it, and every caller moves before, or in the same task as, the removal of what it
   calls. Tasks that edit the same file run one after the other. Done when every requirement
   belongs to a slice, no two tasks that may run together own the same file, and the project's
   checks can pass after every single task.
4. **Write each task.** Read [the task contract](resources/contract.md), then fill the task
   template for every slice: files, interfaces with exact signatures, acceptance, the Change
   Specification and the steps, one behaviour at a time. Point at code by file and symbol; line
   numbers go wrong with the first edit. Mark readiness (READY, NEEDS_DETAIL or WAITING_ON a
   discovery item) apart from status, and give tasks a lane and executor. Done when every
   READY task lets a developer write the test, see it fail for the stated reason, make the change
   and see it pass, without asking anything.
5. **Close coverage and look for what breaks in use.** Map every requirement to its owning task
   and named check. List three to five inputs or conditions the spec implies but never states,
   most likely to break first (a boundary, an empty or zero input, a malformed argument, an old
   data file, an output that cannot be written) in **Review Focus**, each with the behaviour a
   reasonable person expects and its test in the owning task. End each user-facing path with a
   run of the real command on concrete data and its exact expected output. Then play the accepted
   rules forward: take one record through its whole life (created, changed, settled, removed) and
   the result to the people and programs that use it. An amount that vanishes, a step nobody can
   undo or a reader left on the old format goes in the reply, even when the spec allows it. Done
   when every requirement and Review Focus line points to a task and a check, and the consequences
   the requester may not expect are listed.
6. **Rehearse the saved plan, then read it as a stranger.** Follow
   [rehearsal](resources/contract.md#rehearsal): on a scratch copy outside the project, take the
   tests from the saved plan file, walk the tasks in order with the roughest change that follows
   each Change Specification, and see every RED, GREEN, task check and end-to-end output
   happen as written. Correct the plan where the run differs; the rough code stays out of it.
   Then read only the plan: could a step produce two different things, does a name differ between
   producer and consumer, does a sentence repeat or decide nothing? Done when the last run
   matches the saved plan, each task you could not rehearse is marked with the reason, and the
   reading finds nothing to fix. A finished plan is handed over now, not after a test run that is
   still going.
7. **Hand off.** Set one concrete NEXT ACTION. Reply to the requester in their words: where the
   plan is, what is ready to build, what is blocked on them and exactly what you need, and the
   decisions they should confirm. Recommend an execution method: manager-worker when the worker
   tasks are large (building each clearly outweighs reading its diff, rerunning its check,
   recording and committing it) and the host can choose a model per agent; inline otherwise, with
   the reason, since short tasks cost more that way (delegation's host calibration). Keep a method
   the user already chose. A planning-only request stops here. When execution is authorized,
   continue with `skills/plan-execution/GUIDE.md`. Done when the reply names every blocker and
   every decision that waits for the requester.

## Rules for every plan

- **One reasonable thing.** A step is ready when the developer can write exactly one reasonable
  thing from it. "Handle edge cases", "add validation", "write tests for the above" and "follow
  the existing pattern" without naming it decide nothing.
- **Write the decisions, leave the routine.** Files, names, signatures, literals, tests, and the
  logic the signature and tests do not fix (a formula, a rounding rule, a sort key, the order of
  checks). A plan longer than the code it describes has written the code instead.
- **Say it once.** Each fact has one home in the plan; everything else points to it.
- **Tests carry the values and can fail.** Test steps are code with exact numbers and strings. A
  value the spec does not state shows how it was worked out. Each test names, by its name or a
  short comment, the wrong behaviour it catches.
- **The spec beats the code.** When they disagree, the plan follows the spec and says so.
- **Real commands only.** Use the project's own commands as you saw them work, with the working
  directory. Never prescribe a tool the project does not have.
- **Rehearsed is not built.** A run on the scratch copy proves the plan, not the project. Every
  check in the plan stays open until someone runs it on the real change.

## Shortcuts that break plans

| Shortcut | What to do instead |
| --- | --- |
| "The code is in my head, so the full body is the clearest specification." | Give the signature, the tests and the rule's logic. |
| "RED: fails because the module doesn't exist." | That is setup. Create the stub first and name the assertion that fails. |
| "The numbers look right, no need to try them." | Rehearse. Expected values, order and commands are where finished-looking plans fail. |
| "GREEN: 58 tests pass." | Name the tests that must pass; a total is wrong as soon as anyone adds one. |
| "The format isn't known, I'll assume a reasonable one." | Mark it blocked, say who provides it, and plan the seam. |
| "The spec has an obvious typo, I'll fix it there." | Leave the spec, state the call under Decisions, and raise it first in the reply. |
| "I'll add a commit step to every task." | Only when commits are authorized. |

## Red flags

- A format, column, flag or command that appears in no file and no spec.
- A bare line number as the only pointer to code.
- A one-line change with a plan of several pages.
- A reply that calls the project built or tested, or hides that the plan was not rehearsed.

## Ownership and permission boundary

Andino coordinates selection, shared progress, resource guards and final status from evidence.
This skill owns its procedure, templates and checks; coordinator brevity never shortens the
plan's required content. Native `andino-planning` and this guide expose one method, without
recursive workflow invocation.

Resolve workflow-wide resources from the installed `andino-workflow` root: for a nested member,
use its containing workflow package; for standalone `andino-planning`, use the
sibling `andino-workflow` package. The canonical paths are `references/execution-plan.md` (checkpoint
fields), `references/test-runs.md` (which tests run when), `skills/tdd/GUIDE.md` (RED and GREEN)
and `skills/plan-execution/GUIDE.md` (execution). Load only the guide the current gate needs. If
the package is unavailable, say so and keep the templates here; do not claim it was loaded.

A planning-only request ends with the saved plan and the reply. A plan grants no authority to
implement, commit, push, publish, install, message anyone or delete anything; the rehearsal's own
scratch copy is the one thing you create and remove. Reuse authorization already given; ask only
for a missing decision or permission. Naming a tracker does not authorize creating issues.
Preserve unrelated user changes.

## Output

The saved plan in the [plan template](resources/contract.md#plan-template), at the
[density](resources/contract.md#density) the work needs, then the reply to the requester:

```text
Plan: <path>
Ready to build: <tasks>, in order <...>
Execution: <manager-worker | inline> recommended - <reason>; workers: <lanes, tier, effort>
Blocked on you: <item> - I need <exact thing> (for example a sample file with its columns)
Decisions to confirm: <mistakes in the spec first, then each gap, with the call made>
Worth knowing: <consequences of the accepted rules; who must switch or check something, and when>
Not done: nothing is built yet; the plan was rehearsed on a copy <all tasks | except ..., why>.
```

## Verification

Before you hand off, every gate's Done when line holds. Easiest to miss:

- [ ] the plan uses each project command in the form that works;
- [ ] every requirement has a task and a named check, and R-numbers match the spec;
- [ ] the task check passed after each task of the rehearsal, not only at the end;
- [ ] the scratch copy is gone, and the project and the accepted spec are unchanged;
- [ ] the reply names every blocker, decision and consequence, and what was not rehearsed.

These checks are properties of the saved plan. How a model follows this skill stays
NOT_VERIFIED without a real trial.

## Worked example and anti-pattern

[The worked examples](resources/worked-example.md) carry one spec through all seven gates into a
STANDARD plan, show a LITE plan, and show the anti-pattern with its fix.

Anti-pattern: a 700-line plan that pastes every function body of the new module. It hides the
four decisions that matter and goes stale with the first review comment.

## Fallback

- No test suite: name the concrete check the project supports (a script run, a manual step with
  its expected output), or plan a test-setup task first; never invent a test command.
- No rehearsal possible (no shell, a missing runtime, a service or device): check values by hand,
  run what can run, and say in the plan and the reply what stayed untried.
- No requester reachable: make the smallest reasonable call for each open decision, list it, and
  keep each unknown blocked.
- The workflow package is unavailable: keep the templates here and say the checkpoint fields
  could not be checked.

## Local resources

- [Task contract](resources/contract.md): plan and task templates, rehearsal, readiness, density,
  drift.
- [Worked examples](resources/worked-example.md).
- The three sub-resources in the [resource table](#select-a-resource-not-a-second-lifecycle).
- MIT notices: [references/license.md](references/license.md).

## Operational example (offline)

This fixture checks a task graph before handoff: unknown dependencies, cycles and two tasks
that may run together owning one file. It does not measure plan quality.

```python andino-operational-example
import os

def graph_findings(tasks):
    ids = {task["id"] for task in tasks}
    deps = {task["id"]: set(task["deps"]) for task in tasks}
    findings = [f"{t}: unknown dependency {d}" for t in deps for d in sorted(deps[t] - ids)]

    def reaches(start, goal, seen=()):
        return any(d == goal or (d in deps and d not in seen and reaches(d, goal, seen + (d,)))
                   for d in deps.get(start, ()))

    findings += [f"{t}: cycle" for t in sorted(deps) if reaches(t, t)]
    ordered = [task for task in tasks if task["id"] in deps]
    for i, a in enumerate(ordered):
        for b in ordered[i + 1:]:
            linked = reaches(a["id"], b["id"]) or reaches(b["id"], a["id"])
            shared = set(a["files"]) & set(b["files"])
            if shared and not linked:
                findings.append(f"{a['id']}+{b['id']}: parallel writes to {sorted(shared)}")
    return findings

if __name__ == "__main__":
    good = [
        {"id": "T1", "deps": [], "files": ["store.py", "test_store.py"]},
        {"id": "T2", "deps": ["T1"], "files": ["rules.py", "test_rules.py"]},
        {"id": "T3", "deps": ["T2"], "files": ["cli.py", "test_cli.py"]},
        {"id": "T4", "deps": ["T3"], "files": ["cli.py", "test_cli.py"]},
    ]
    assert graph_findings(good) == []
    clash = good[:3] + [{"id": "T4", "deps": ["T2"], "files": ["cli.py"]}]
    assert graph_findings(clash) == ["T3+T4: parallel writes to ['cli.py']"]
    assert graph_findings([{"id": "A", "deps": ["B"], "files": []},
                           {"id": "B", "deps": ["A"], "files": []}]) == ["A: cycle", "B: cycle"]
    assert graph_findings([{"id": "A", "deps": ["X"], "files": []}]) == ["A: unknown dependency X"]
    raise SystemExit(1 if os.environ.get("ANDINO_NEGATIVE") == "1" else 0)
```

## Provenance

Adapted from Jesse Vincent's `writing-plans` (obra/superpowers, `skills/writing-plans`) and Addy
Osmani's `planning-and-task-breakdown` with its definition-of-done reference
(addyosmani/agent-skills), both MIT. From obra: the plan header, Global Constraints, Review
Focus, the Interfaces block, the "one reasonable thing" test, the proportion rule, the self-review
and the execution-method choice at hand-off, as a recommendation. From Addy: vertical slices, task
sizing, a working project after every task, the risks table, never overwriting an unfinished plan,
and the rationalisations and red-flag lists. The Change Specification, readiness and discovery
items, the coverage table, the baseline run, the rehearsal, Decisions the spec leaves open and the
gates are Andino's. MIT notices are in [references/license.md](references/license.md). No upstream
bootstrap, mandatory worker dispatch, automatic commits or approval ritual is imported.
