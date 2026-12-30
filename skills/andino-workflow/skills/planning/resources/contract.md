# Planning task contract

The plan and task templates, what each kind of step contains, the rehearsal, readiness, density,
and how plan state changes during execution. The workflow's `references/execution-plan.md` owns the
checkpoint lifecycle (resolve it from the installed workflow root as the planning guide says);
this file gives the planning content that goes into it. If the project already uses another
plan shape, keep equivalent fields.

## Plan template

One file, saved where the planning guide's Prerequisites say. Replace every placeholder with an
inspected fact, a decision with its reason, or a named blocked item. Leave out a section that
would only say "none" or repeat another; the [density table](#density) says what a small plan
needs.

````markdown
# <Feature> implementation plan

Status: TODO | IN_PROGRESS | BLOCKED | DONE
Plan Depth: LITE | STANDARD | DEEP
Spec: <path to the accepted spec or design; when the developer will not have it, put each
  requirement's exact rule and texts in the task that builds it, once>
Last Updated: <YYYY-MM-DD>

## Executive Snapshot
<Two or three lines: what is ready, what is blocked and on whom, where to start.>

## Goal
<One sentence: what this builds and for whom.>

## Global Constraints
<Every project-wide requirement from the spec, copied verbatim, one line each: runtime and
version floors, dependency limits, money or unit rules, data compatibility, wording rules.
Every task implicitly includes this section.>

## Decisions the spec leaves open
<One line each: the gap, contradiction or wrong example, the call made, the reason. The requester
confirms these; the reply lists them.>

## Baseline and traps
<Each project-wide command in the form that works, with today's result or "not run while planning"
and its known duration. Name the task check (type check, lint, build and the tests of the packages a
task changes) and the delivery check (the full suite, once, before the push, or what the project
rule allows instead). Existing code or data that will mislead the developer.>

## Review Focus
<Three to five inputs or conditions the spec implies but does not state, most likely to break
first, each with the behaviour a reasonable person expects and the task whose tests cover it.>

## File map
<Each file to create or modify, with its one responsibility.>

## Execution Board
| Task | Status | Readiness | Lane | Executor | Depends on | Files |
| --- | --- | --- | --- | --- | --- | --- |

## Coverage
| Requirement | Task | Check |
| --- | --- | --- |

## Tasks
<One block per task in the task template.>

## Blocked and discovery items
<Each unknown: what is missing, who provides it, what proceeds without it, the seam where it
plugs in, and the exit check that ends the block.>

## Risks
| Risk | Effect | Covered by |
| --- | --- | --- |

## NEXT ACTION
<One concrete action: the task, its first step and its first check.>
````

## Task template

````markdown
### T1 - <observable deliverable>
Status: TODO
Readiness: READY | NEEDS_DETAIL (<missing decision>) | WAITING_ON D1
Requirements: R1, R2
Depends on: none | T0
Lane: L1
Executor: worker (Standard/`medium`) | worker (Fast/`low`) | parent - <reason>
Files: Create `path/new.py`; Modify `path/existing.py` (`symbol`); Test `tests/test_x.py`
Interfaces:
- Consumes: <exact name and signature from an earlier task or existing code, with its file>
- Produces: <exact name, parameters and return type later tasks rely on>
Acceptance: <literal input or state -> expected output or side effect; the failure cases>

Change Specification:
- `path/existing.py::symbol`: today <inspected behaviour>; change to <result, with the exact
  names, literals and error rules>. File and symbol, never a bare line number.
- `path/new.py` (proposed): <what it holds; signatures; the rule's logic when the signature and
  tests do not fix it>.

Steps, one behaviour at a time (with several tests, repeat 1 to 3 for each in the order given):
- [ ] 1. Write the test in `tests/test_x.py`:

```python
def test_specific_behaviour(self):   # catches <the wrong behaviour>
    self.assertEqual(function(spec_input), spec_value)   # <how the value was worked out>
```

- [ ] 2. RED: run `<test command>` from `<directory>`. Expect `test_specific_behaviour` to
      fail with `<the assertion message>`. A test that passes already is a guard: say what it protects.
- [ ] 3. Make the change in the Change Specification.
- [ ] 4. GREEN: the named tests pass, then the task check from Baseline.
- [ ] 5. Last task of a user-facing path: run `<real command>` on `<concrete data>`; expect exactly
      `<output>`.
- [ ] 6. Commit `<owned files>` (only when commits are authorized).

Result / Evidence: Not run - planned checks only.
````

Leave out Interfaces when a task changes no cross-task interface. When every task has the same lane
and executor, write both once above the tasks instead of in each. A risk that a decision, trap or
Review Focus line already covers needs no row under Risks.

## What a step contains

A step is ready when the developer can write exactly one reasonable thing from it. Each kind of
step carries what makes it unambiguous and nothing more:

| Step | Carries |
| --- | --- |
| Test | Its name and assertions as code, with the spec's exact values or how a value was worked out, using the project's real fixtures and helpers; the wrong behaviour it catches. |
| RED | The command, the working directory and the assertion that must fail. For a new module, a stub with the signature comes first so RED fails on behaviour. |
| Change | The file and symbol, the exact signature, the literals the spec pins, and code only for logic the signature and tests do not fix. |
| GREEN | The same command and the named tests that pass; exit code or exact output. No test totals. |
| Reference to another task | That task's Interfaces line; never a copy of its code. |
| Static artifact | The exact text or setting to add or replace, and the check that shows it (a grep, a parse, a rendered page). |

Code that belongs in a plan: test code; a formula or rounding rule; a sort key; the order of
checks with their messages and exit codes; a schema, enum or config key; exact user-facing text.
Code that does not: bodies the signature and the tests already determine, imports, argument
parser boilerplate, loops that only apply a stated rule, whole modules.

Lines that decide nothing are gaps: "TBD", "as appropriate", a type or function no task defines,
or any phrase the guide's "One reasonable thing" rule names.

## Rehearsal

The rehearsal shows that the plan works before someone spends a session on it.

1. Copy the project's tracked files to a scratch folder outside the project. Reuse dependencies
   already installed; install nothing. Use test data only, never live data, credentials or a real
   service.
2. Take the test code out of the saved plan file, so what you try is what the developer gets.
3. Walk the tasks in plan order. In each: RED fails with the stated message, the roughest change
   that follows the Change Specification turns it GREEN, the task check passes, and the
   end-to-end run prints the stated output. No step leaves behind a file the plan does not name.
   For a guard, break the behaviour once and see it fail.
4. When the run differs, find out which is wrong, the plan or the rough change. Correct the plan
   and repeat from that task. When you had to decide something the plan does not say, add it.
5. Delete the copy. Paste none of the rough code into the plan. Write one line under Baseline:
   which tasks were rehearsed, on which runtime, and which were not and why.

The rehearsal's test runs share planning's 10 minute test budget. When a full rehearsal would pass it
or take longer than the build is worth, rehearse the tasks that compute
values, change stored data or remove something, and mark the rest as not rehearsed.

## Readiness and discovery

Readiness says whether a task is specified enough to start; status says how far it got. Keep
the canonical statuses `TODO`, `IN_PROGRESS`, `BLOCKED`, `DONE`, `SKIPPED`.

- `Readiness: READY`: the files were inspected, the Change Specification is complete, and the
  tests and checks are concrete.
- `Readiness: NEEDS_DETAIL (<gap>)`: a decision or fact is still missing; the gap is named.
- `Readiness: WAITING_ON D1`: the task needs a discovery item's answer.

`Executor` says who can build the task. `worker` means a developer holding only this plan and the
named files can build it: the Change Specification and tests leave no decision open. Use
`worker (Fast/low)` only when the task gives complete code or is one mechanical file. Use `parent`
for a task that needs the conversation, a decision the plan cannot hold, or integration across
lanes. Tasks that share files or build on each other share a lane. Executor is a recommendation;
a `worker` task alone is no reason to delegate, since plan-execution weighs the tasks' size and
settles the method with the user.

A discovery item (D1, D2, ...) states the uncertainty, the source or person that answers it,
the questions to answer, the decision it produces and the tasks it unblocks. When it completes,
write the answer into the waiting tasks' Change Specifications in the same plan; marking D1
DONE alone leaves the consumers guessing. A plan may mix READY and waiting tasks; hand it off as
ready only for the READY ones. Independent ready tasks keep moving.

## Density

| Density | Use when | Keep |
| --- | --- | --- |
| LITE | One or two tasks, one subsystem | One page: goal with the request, decisions, traps, the task with its tests, RED, change, GREEN and end-to-end run. No board, coverage table, file map or section that says "none" |
| STANDARD | Several dependent tasks or material decisions | Every section of the plan template |
| DEEP | Migrations, cross-system work, costly mistakes | STANDARD plus decision evidence, rollback or staged gates, and fault or load checks for broad claims |

File counts alone do not set density. Density never removes a READY task's tests, RED, GREEN or
Change Specification. At any density, when code blocks other than tests are most of the plan,
replace bodies with signatures and the rule's logic; when a step leaves a value, a name or an
order to guess, add it.

## Coverage and integration

Walk the spec, not the task titles. Every task serves a requirement, a Review Focus line or a
named prerequisite. A helper test cannot prove behaviour that spans collaborators: test the public
entry point where acceptance crosses modules. "Check the output by hand" is not a check. Broad
claims (durability, performance, concurrency) need their own fault or load condition and
expected observation, or a narrower stated scope.

The graph has unique IDs, existing dependencies and no cycles. Consumers use the producer's
exact names, types and error rules. Tasks that share a fixture, schema or generated file run in
sequence too; parallel eligibility does not start workers.

## State, drift and authority

Planned and rehearsed checks stay separate from results. After execution, record in the owning
task the command, the observed result, the tested content and environment, and limits. `DONE`
needs that evidence, not a checked box or a worker's report. A `BLOCKED` task names its blocker.
The board and the task blocks agree.

Completed evidence survives replanning unless drift invalidates it. A local correction updates
the affected task; a changed interface invalidates its consumers and their evidence, which are
rebaselined before execution. Ask the user only when a change exceeds authority or alters a
requirement they own.

Commits, a clean tree, tracker writes and publishing are not implicit acceptance criteria.
Include a commit step only under existing authorization and stage only owned paths. `NEXT ACTION`
names the next task, step and check, or `None - task complete` after verified completion.
