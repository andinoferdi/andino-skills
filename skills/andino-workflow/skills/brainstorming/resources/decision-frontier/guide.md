# Map decisions across sessions

Internal method ID: `andino-decision-map` (aliases: `decision-map`, `wayfinder`).

## Purpose and selection

Use a map when the destination is clear but consequential choices depend on one
another across sessions. For a single discussion use the ordinary brainstorming
round. For settled requirements use the authorized planning route. The map records
decisions and evidence. It grants no implementation or publishing authority.

## Procedure

1. **Orient.** Reuse the existing map, or start `docs/decision-maps/<topic>/map.md`
   with the [map and ticket format](resources/map-and-ticket-protocols.md).
   Write a one- or two-sentence Destination with an observable end state. Record
   constraints and context in Notes, and explicit exclusions in Out of Scope.
   Keep one line per resolution in Decisions So Far with its ID and evidence link.
   On resume read this index and the selected ticket, leaving other bodies unloaded.

2. **Chart in two passes.** First assign stable IDs and types to concrete questions.
   Then wire `blocked_by` using those IDs. Check for missing IDs and cycles.
   Only open tickets whose prerequisites are all resolved belong on the Frontier.
   Keep three to five at most, fewer when fewer are ready. Put deferred or unshaped
   questions in Fog of War (Not Yet Specified). Stop charting here if that was the
   request. Leave a clear next unclaimed ticket.

3. **Claim one ready ticket.** Follow the user's choice first. Record the owner,
   expected evidence and status before starting. Keep one interactive ticket per
   turn. Resolve research inline by default. Separate independent research only
   through `andino-delegation` with approval for the specific agents and scope.

   | Type | Action | Evidence needed to close |
   | --- | --- | --- |
   | Research | Inspect code, configuration, primary sources or an authorized isolated benchmark. | Reproducible command and observation, file location or primary source and its design implication. |
   | Interview | Ask one focused question with a grounded recommendation and trade-off. | The user's answer or explicit delegation and your reasoned call. |
   | Prototype | Agree on one disposable [probe](../feasibility-probe/guide.md) before building it. | Observed result against the success signal. Keep production untouched. |
   | Task | Perform an authorized prerequisite or describe the exact missing action. | Verified prerequisite. A request for access leaves it blocked. |

4. **Update the map.** Record the answer, evidence and consequence once. Recheck
   downstream questions, promote newly ready ones, and mark obsolete branches with
   the reason. A changed premise invalidates only decisions that relied on it.
   Reuse IDs across replies and sessions. An unrelated answer stays settled.

5. **Check for completion.** An empty frontier can mean blocked work. Name missing
   facts, cycles or unresolved claims. Only mark `CONVERGED` once all in-scope
   tickets are resolved and no uncertainty remains in Fog of War. Return the
   decisions for design confirmation. Hand off to `andino-planning` when authorized.

## Output and verification

Report the map path, changed decision IDs, evidence, open blockers and next ready
question. Verify the six sections, dependencies, owner and evidence on each closure.
Keep Markdown authoritative. For requested remote sync use the
[GitHub adapter](resources/gh-adapter.md) and obtain permission for external writes.
Use the [worked example](resources/worked-example.md) for a migration or the
[contract](contract.md) for the offline fixture and boundary checks.
