# Open questions

- What makes a plan task "large" enough for the manager-worker offer (found
  2026-11-29 in the review of PR 62). plan-execution step 3 offers manager-worker,
  and planning's hand-off recommends it, only when the remaining worker tasks are
  large, without a size an agent can observe. The 2026-11-29 trial measured five
  short tasks only, and no run has produced the offer yet. The owner sets an
  observable threshold (for example changed lines or files per task); then a
  behaviour eval covers a plan with large tasks (offer made), a plan with short
  tasks (`Executor: inline - <reason>`) and a host without a model per agent (no
  offer).
