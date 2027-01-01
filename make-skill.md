# Create a skill or workflow member

- Proposed skill name = [name]
- Reference skill = [repository URL or local path]
- Example request = [a task the skill should handle]

## Research before editing

Use `andino-workflow`, `andino-skill-maker`, `andino-brainstorming`, `search-first`,
`focus` and `andino-agent-document-authoring`. Read `AGENTS.md` and
`docs/specs/changing-skills.md` in this clone. Work on a contributor branch from
the latest upstream `main`. Preserve other people's changes.

Check the catalog and existing members for overlapping triggers. If improving
an existing skill would serve this request better, explain the overlap. Otherwise
compare a standalone skill with a family member and recommend where it belongs.
Let me choose the direction.

Study the reference implementation, its issues, fixes and license. Open the
relevant source files and at least two primary sources. Identify which decisions
improve results, what fails and how the proposed skill would handle those cases.
Write original instructions and credit any permitted adaptations.

Report your findings with links, open questions, proposed changes and the tests
you would use. Wait for my review before editing. If a design trade-off warrants
`council`, explain why first.

## After approval

Use `andino-planning` and `andino-plan-execution` to implement the approved
direction. Keep the family's layout and invocation rules. Update registration,
routing, tests, inventories and evals affected by the change together. Keep
third-party notices in the appropriate `references/license.md`.

Define success before writing the skill. Include a direct request, a realistic
edge case and a near miss that should leave the skill inactive. Compare the same
tasks without a skill, with the new skill and with the reference. Show the
observed differences, including any regressions. Mark unrun comparisons explicitly.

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
