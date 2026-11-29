# Open questions

- Stale routing-readiness assertions (found 2026-11-22, updated 2026-11-23).
  `tests/test_andino_routing_readiness.py` still reads the old local branch
  `andino-workflow`, which no longer exists, so it always skips. Pointed at
  `skills/andino-workflow` (`ANDINO_RUNTIME_DIR=skills/andino-workflow`), four
  assertions fail against the current content:
  `test_entrypoint_separates_discoverable_facts_from_user_owned_direction`,
  `test_method_index_covers_mixed_execution_and_uncertainty`,
  `test_readiness_distinguishes_what_is_open` and
  `test_research_contract_preserved_and_task_guides_precede_focus` (they still
  expect, for example, `skills/decision-interview/GUIDE.md` and the phrase
  `before Focus`). The owner decides per assertion whether the contract is still
  wanted; then the test reads `skills/andino-workflow` by default like the other
  Andino tests, or the assertion is deleted.

- What makes a plan task "large" enough for the manager-worker offer (found
  2026-11-29 in the review of PR 62). plan-execution step 3 offers manager-worker,
  and planning's hand-off recommends it, only when the remaining worker tasks are
  large, without a size an agent can observe. The 2026-11-29 trial measured five
  short tasks only, and no run has produced the offer yet. The owner sets an
  observable threshold (for example changed lines or files per task); then a
  behaviour eval covers a plan with large tasks (offer made), a plan with short
  tasks (`Executor: inline - <reason>`) and a host without a model per agent (no
  offer).
