# Improve an existing skill or workflow member

- Current skill name = [name]
- Reference skill = [repository URL or local path]
- Example that falls short = [request, observed result and intended result]
- Strengths to preserve = [behaviors that already work]

## Research before editing

Use `andino-workflow`, `andino-skill-maker`, `andino-brainstorming`, `search-first`,
`focus` and `andino-agent-document-authoring`. Read `AGENTS.md` and
`docs/specs/changing-skills.md` in this clone. Work on a contributor branch from
the latest upstream `main`. Preserve other people's changes.

Reproduce the gap in the current version. Trace the failure to the trigger,
instructions, resources, installer or host. Check whether the reference actually
does better on the same request. Look through its source, issue reports and
change history for fixes that explain the difference. Verify whether the same
failure occurs here. Link at least two primary sources and check the license
before adapting any material.

Report your findings with links, open questions, proposed changes and the tests
you would use. Wait for my review before editing. If a design trade-off warrants
`council`, explain why first.

## After approval

Use `andino-planning` and `andino-plan-execution` to implement the approved
direction. Keep the family's layout and invocation rules. Update registration,
routing, tests, inventories and evals affected by the change together. Keep
third-party notices in the appropriate `references/license.md`.

Keep a baseline from the old version. Run the same tasks against the old
skill, revised skill and reference under comparable conditions. Include the
reported failure, a case the original already handles well and a near miss that
should leave the skill inactive. Show which changes helped, which hurt and which
comparisons remain untested. Keep a regression check for each reproducible fix.

Use `andino-verification`. Try `ai-rules setup` from the clone in an isolated
project as shown in `CONTRIBUTING.md`. Run `python scripts/ci_checks.py --group skills`
and the installer checks if affected. Use `andino-git-skills` for delivery.
When authorized, commit the reviewed paths, run `python scripts/ci_checks.py`
on that commit, push the branch and open a PR to `main`. Report the PR and CI
status. Merging releases the change to users. Wait for green CI and explicit
merge approval. Ask before installing anything into my normal environment.

## Delegation and continuity

Work inline by default. If independent work would benefit from subagents,
use `andino-delegation`. Give the count, each task, model and effort, and wait
for approval. Use the lowest suitable settings, at most three agents at once,
never max effort or all agents on the strongest model or high effort. Ask before
retrying a failed or stopped agent.

If a session limit approaches, record completed checks, outstanding work and
the next action so the next session can continue at the same quality.
