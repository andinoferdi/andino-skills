Skill name=
Reference skill=

Use andino-workflow, andino-skill-maker, andino-brainstorming, search-first, focus, and andino-agent-document-authoring.

I really like [reference skill], and I have built a similar skill, [skill name]. I think [skill name] already has a good foundation and even some advantages over [reference skill]. However, the AI output it produces is still lower in quality.

My guess is that [reference skill] is better because it has a solid community. That community reports issues, and the owner regularly fixes and updates the skill. Check this guess against the repo, issues, and change history of [reference skill]. Also check whether the problems reported there happen in [skill name].

I own andino-skills and don't want to lose to that skill's owner. Improve [skill name] until it is at least on par with, or even better than, [reference skill], without losing the strengths it already has. Prove it by comparing the results of the old version of [skill name], the new version, and [reference skill] on the same tasks, then report the results as they are. If needed, use the `council` skill to assess the weaknesses and decide on the best way to improve. Make sure the layout and style are consistent with the other skills in andino-workflow.

Once the direction and solution are clear, write a plan with the andino-planning skill, then implement it right away with the andino-plan-execution skill. Verify the result with the andino-verification skill, following the rules in `AGENTS.md`. After that, use the andino-git-skills skill to commit, push to a new branch, open a PR to `main`, and merge once CI is green, because `ai-rules setup` installs skills from `main`. Finally, run `ai-rules setup` so the new version is ready to use.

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

