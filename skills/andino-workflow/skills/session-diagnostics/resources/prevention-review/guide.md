# Improve the working environment

Internal method ID: `environment-retrospective`. Conditional adaptation: use only for the concrete requested context; upstream beta/frozen status does not imply general readiness.

## Purpose and selection

Turn observed session failures into proportionate improvements to navigation, checks and review context.

Activate for: An explicit retrospective, repeated evidenced friction worth preventing, or a correction that arrives a second time. A written rule that was broken again counts as the second time: the text did not hold.

If the cause of the repeated failures is still unknown, select session-diagnostics
first. Use this retrospective once the failure evidence and causes are established
and the current need is prevention; do not collapse diagnosis and future safeguards.

Do not activate for: A smooth trivial task or an excuse to rewrite global instructions or unrelated code.

## Inputs and dependencies

Selected session evidence, existing check scripts/CI/hooks, standards/navigation docs and current write scope.

Use resources progressively: [worked procedure and example](resources/worked-example.md). It is local and self-contained. Optional project tools are discovered when needed, never installed merely to load this method.

## Procedure

1. Read the selected actual session or narrowly scoped log; default to current work if requested generally. Use agent-document-authoring concepts before judging steering files.

2. For each candidate cite the concrete failure, its consequence and existing safeguard. Inspect actual check commands and wiring before proposing another tool.

3. Put the fix at the highest level that works, and say why each higher level did not:

   1. **Structure.** One owner for the state, one supported way to do the task, a type or a database constraint that makes the wrong version impossible to write.
   2. **Check.** A lint, type, test or CI check whose message names the file, type or function to use instead. A check already present but unwired is a wiring finding. When the mistake is already common, fail only on new occurrences.
   3. **Text.** One line in the project's instruction file or review standards, only for a judgment no check can make. Nothing fails when an agent skips it.

   When a check replaces a written rule, propose removing the rule, so one source remains. Clear out the old examples of the mistake that sit in the task's scope and list the rest, because the next agent copies what it finds.

4. Look for hidden dependencies, missing navigation, expensive repeated calls, inaccessible diagnostics, stale/no-op steering and duplicated facts. Distinguish tactical completion from strategic future improvement without interrupting current work.

5. Rank candidates by impact and cost; allow none. Recommend removal of harmful or obsolete instructions, not endless accumulation of prose.

6. Apply only authorized local improvements; access grants, global files, hooks and scheduled monitors require their own authority. Within a task, build the guard when it fits the task's scope and the project's existing tooling; a new dependency, CI change or wide cleanup is proposed in the report instead. Verify a new check rejects the real mistake that was corrected and accepts a valid case.

## Ownership, precedence and permissions

Andino coordinates selection, shared progress, resource guards and final status from evidence.
This skill owns its full procedure, required resources, artifact detail and technical
checks. Coordinator brevity/density never truncates these. User/project authority,
Focus/research/domain boundaries and real invocation controls still apply.
Use this resource through `andino-session-diagnostics`. Do not restart the workflow.

Existing scope authorization persists. Local examples use disposable data; real Git mutations, external messages/tracker writes, credentials, global setup, deployments and recurring jobs require their actual authority. A source example never grants it. Preserve user edits, secrets and current staging.

## Outputs and verification

Every suggestion traces to observed session evidence; actual tooling was checked; a proposed new guard has discriminating positive/negative behavior.

Apply the worked example to observe an artifact and independent expected outcomes. Its deterministic result proves only that bounded procedure; it does not prove model routing, live host parity or optional external tool execution. Record actual command/tool, current content identity, result and unresolved limits before claiming success.

## Example and anti-patterns

Positive request: “The repeated failure causes are already established in the session log. Inspect the existing checks and propose guardrail improvements.”

Negative request: “Change one typo in the README.”

Generic category-filling advice, 'always improve environment first', all work delegated by rule, or adding another AGENTS line for a mechanical violation.

## Fallback

Produce an evidence-backed recommendation without edits where scope is read-only. No memory service or recurring schedule is required.

## Provenance

Independently adapted from these audited local snapshot paths (provenance only; runtime never reads or installs those repositories):

- `mattpocock/skills:skills/engineering/retro/SKILL.md`
- `mattpocock/skills:skills/in-progress/chief-of-staff/SKILL.md`

Step 3 draws on Lauren Tan’s [pstack correct](https://github.com/cursor/plugins/tree/main/pstack/skills/correct). See the [MIT notice](../../references/license.md).

Snapshot identities and licensing are recorded in the package provenance/legal records. Upstream bootstrap, automatic commit/push, hooks and installers are not imported as authority.
