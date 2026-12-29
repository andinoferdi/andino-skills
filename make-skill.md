Skill name=
Reference skill=

Use andino-workflow, andino-skill-maker, andino-brainstorming, search-first, focus, and andino-agent-document-authoring.

I really like [reference skill] and want to create a similar skill called [skill name] in andino-skills. Before creating it, check whether the repo already has a skill or member that does something similar. If it does, tell me, because enhancing it may be better than creating a new one.

Study [reference skill] through its repo, issues, and change history. Find out what makes its output good, and which problems have been reported so they don't happen again in [skill name]. Don't copy it wholesale. Check its license first, and if you take any part of it, add the attribution.

I own andino-skills and want [skill name] to be at least on par with, or even better than, [reference skill]. Prove it by comparing the results with no skill, with [skill name], and with [reference skill] on the same tasks, then report the results as they are. If needed, use the `council` skill to decide on the best approach. Also recommend whether [skill name] fits better as a standalone skill in `skills/` or as a member of andino-workflow, and let me choose. Make sure the layout and style are consistent with the other skills.

Once the direction and solution are clear, write a plan with the andino-planning skill, then implement it right away with the andino-plan-execution skill. Follow `AGENTS.md` and `docs/specs/changing-skills.md`, including the registration so the skill shows up in `ai-rules setup`. If it becomes a member of andino-workflow, follow the pattern of the existing members, including their routing. Verify the result with the andino-verification skill. After that, use the andino-git-skills skill to commit, push to a new branch, open a PR to `main`, and merge once CI is green, because `ai-rules setup` installs skills from `main`. Finally, run `ai-rules setup` so the new skill is ready to use.

Whenever you consider a subagent, whether for implementation, research, review, verification, council, or any other workflow, use the andino-delegation skill. Use subagents only when they are actually more effective than doing the work yourself. Every subagent has a large start-up cost, so do small work, or work closely tied to your context, yourself. Choose the model and reasoning effort yourself based on each task's complexity, risk, and needs. Pick the lowest model that is safe for the task.

Before running any subagent, state the number of agents and each one's task, model, and effort, then wait for my approval. Run at most 3 subagents at the same time. Never use max effort, don't put every agent on the strongest model or on high effort, and don't rerun a failed or stopped agent without asking first.

I understand this is a challenging task, but don't hold back just because your usage limit
is about to run out. Give it your all. If you run out of usage, we can continue in the
next session.

Before you start: you are not a smart or perfect AI, you are a "dumb" AI. The way to become
smart and perfect is to do deep research first to determine the best components,
implementation methods, algorithms, architecture, assets and solutions for this need. Find
people who have faced similar problems and learn how they solved them. Don't rely only on
your own knowledge. Base your decisions on what your research shows.

After the research, tell me what you have understood so far, your findings with their
sources, what you are going to do, the important questions that are still unclear, and your
recommendation. Wait for my review before you start working.
