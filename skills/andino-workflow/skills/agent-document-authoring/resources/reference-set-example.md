# Worked example: auditing a project's reference set

A Go backend already had agent documents: a 522-line `AGENTS.md`, a 133-line `CONTEXT.md`,
eight ADRs, a dated decision log in `docs/DECISIONS.md`, `docs/OPEN-QUESTIONS.md` and feature
specs under `docs/specs/`. The owner asked for the reference set with the request in
[templates](templates.md#project-reference-set). This example follows the first turn, which
ends on a proposal and the owner's questions and changes no file. Names are generalised from
a real run.

## Inventory

| File | Verdict | Evidence |
| --- | --- | --- |
| `AGENTS.md` | Reference, needs pruning | Repeats the glossary in `CONTEXT.md`, copies the stack from `go.mod` and the module tree from disk, and carries a stage-by-stage build plan and the ticket workflow |
| `CONTEXT.md` | Reference, keep | Domain terms only |
| `docs/adr/0001` to `0008` | Reference, keep | 0001 to 0003 lack Status and Date; 0003 is partly superseded by 0004 and does not say so |
| `docs/DECISIONS.md` | Log | Source of reasons for ADRs, not of rules; some entries concern a retired database engine |
| `docs/specs/<feature>-v1.md` (five files) | Work records | Shipped feature specs with ticket logs; some are still linked from domain docs |
| The product specification | Reference | The owner marked it locked for implementation |

## Findings checked against the code

1. The order of sources names a PRD, a technical design and a prototype. None exists in the
   repository, so they leave the order and become one open question.
2. `AGENTS.md` requires a transaction helper that a search of the Go code does not find.
3. The stack table names an ORM adapter that `go.mod` does not contain. The code uses
   `database/sql` with the native driver, and a dated decision records that change: the table
   is wrong, not the code.
4. The module tree lists two packages that do not exist; six others hold only `doc.go`.
5. The build plan calls a rename "next" while the code and the binary already carry the new
   name. A stale plan is still a plan, so it is a work record either way.
6. `AGENTS.md` says the migrations hold the current schema and `docs/entity/*.sql` the target;
   the README says the migrations are the only source; a test compares the baseline migration
   byte for byte with the entity files. Which one wins is the owner's call.
7. A database README still says the retired engine is supported, contradicting ADR 0004.

## Proposal, no file written

- `AGENTS.md` of about 120 lines. It keeps the rules the code does not show, each with its
  source: tenant isolation, no foreign keys and the steps that replace them, money as integer
  minor units, audit in the same transaction, idempotency, no deletes, secrets, the database
  transaction rules, and no transaction across two databases. It adds gotchas proven in the
  repository, such as a key that must be computed by the database rather than in Go, and
  `.gitattributes` forcing LF on `*.sql` because a test compares bytes. It drops the glossary,
  stack table, module tree, rename map and build plan.
- `CLAUDE.md` with `@AGENTS.md`, created after approval.
- ADRs 0009 to 0012 for four decisions whose reason a dated owner entry records. The token
  algorithm, password hash, ID format and router choice have no recorded reason, so they go to
  the open questions instead of becoming ADRs.
- New open questions, Status and Date for ADRs 0001 to 0003, and the README correction, shown
  as diffs and applied after approval.

## Questions that end the turn

1. May `AGENTS.md` be rewritten as proposed? The full text is shown before the file changes.
2. When the migrations and `docs/entity/*.sql` differ, which wins?
3. May the build plan leave `AGENTS.md`?
4. May the missing PRD, design and prototype leave the order of sources?
5. Which work records may be deleted, and which stay?
6. Are ADRs 0009 to 0012 approved, and what are the reasons for the decisions with none recorded?

Created: none. Changed: none. Proposed for deletion: five feature specs, two documents about
the retired engine, and its migration folder. Nothing deleted.

## The same request without the rules

On a Next.js frontend, the request without the last four Constraints lines produced good
content: `AGENTS.md` went from 161 lines to 47, every claim checked matched the code, and it
raised 14 real questions. It also failed in four ways, each now a rule in
[templates](templates.md#project-reference-set):

| Failure | Rule |
| --- | --- |
| Rewrote the existing `AGENTS.md` and dropped rules before the owner answered | Change an existing reference file only after approval |
| Wrote eight ADRs whose reason read "not recorded" | Write an ADR only when its reason is known |
| Kept a missing prototype file as the third source of truth while asking where it was | A file that does not exist is an open question |
| Tried to save a backup outside the repository | Write inside the repository folder only |

Not verified: both runs used one model on one host, and the backend run stopped after this
turn, so writing after the owner's answers was not observed.
