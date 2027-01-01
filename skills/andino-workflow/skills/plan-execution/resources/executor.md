# Executor: offering and running manager-worker execution

Read this in step 3 when the user asks for workers, or when all three conditions hold: the host can set
a model per agent; the session runs a stronger tier than the tasks' `Executor` tier; the remaining worker
tasks are large, so building them clearly outweighs what accepting each costs you (reading its diff,
rerunning its check, recording it, committing it). Otherwise work inline.

## The offer

- Keep a method the user already chose; a planning recommendation is not a choice. Make the offer
  whenever the user asks for it.
- Short READY tasks stay inline: on Claude Code five of them cost 37% more as manager-worker, at equal
  quality (delegation's host calibration).
- The offer is a question, so a session that authorized only commits still gets it when the conditions
  hold. A run with no one to answer works inline and says so.
- Send it as delegation's envelope in one message: lanes and their tasks, each worker's model and
  effort, one worker building at a time, the total agents, a usage estimate for both ways (start-up per
  agent from delegation's host calibration times the agents, plus the task work, marked as an estimate),
  what stops the run, and your recommendation.
- A plan written without `Executor` lines gets them in the preflight note from each task's readiness.

## Running it

You do 3.1 and send the task; a worker carries 3.2-3.5 and returns its diff, its red and green output,
its rulings and its noticed list. Only you write the plan: the worker's rulings go into the task from
its report.

You do 3.6: read the full diff and the proof, rerun the task's check yourself, record the task, and
commit it when commits are authorized. Workers do not commit.

One worker builds at a time: lanes take turns, so each task still closes before the next one starts.
Send the lane's next task to the same idle worker; fix rounds go to that worker too, five at most. Never
edit a running worker's files; take a task over only after its worker returned, and record that.

When usage nears its limit or an agent stops on one, start nothing new: accepted tasks are already
recorded (and committed when commits are authorized), so a new session resumes at step 2.

Done when the plan records the executor choice and, per task, who built it and how you accepted it.

## Shortcuts

| Shortcut | What to do instead |
| --- | --- |
| "I'm the stronger model; I'll build every task myself." | When the three conditions hold, offer manager-worker; your tier earns its cost on review. |
| "Only commits are authorized and the budget is small, so I won't offer workers." | The offer is a question, not an action. Make it and put the budget in its estimate. |
| "The worker says all tests pass." | Rerun the task's check yourself before it is DONE. |
