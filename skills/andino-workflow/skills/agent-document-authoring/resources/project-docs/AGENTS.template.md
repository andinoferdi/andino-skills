<!-- AGENTS.md, about 120 lines at most. -->
# <Project> agent guide

<What this repository is and what it is not, in one or two sentences.>

## Rules for every task

- <A convention the code does not show, stated as the target behavior.>
- <A guardrail that cannot be phrased positively>, and <what to do instead>.

## Before calling work done

- <The check that must pass, and what it does not cover.>

## Code rules

<!-- All code rules stay here while the file fits. When it no longer does, keep the ones whose
breach leaks or loses data, money or access, and move the rest to docs/STANDARDS.md. -->

- <A code rule>. Enforced by: `<lint rule, test or command>`, or review.

## Gotchas

- <A fact no file or error message reveals>: <its consequence>.

## When documents disagree

1. <The source that wins.>
2. <The next one.>

## When to read more

<!-- One line per file that exists. -->

- A business term you would otherwise guess: `CONTEXT.md`.
- Adding a module, or a call between modules: `docs/ARCHITECTURE.md`.
- Writing or reviewing code: `docs/STANDARDS.md`.
- Working on <feature>: `docs/<feature>/README.md`.
- The reason behind a choice: search `docs/adr/` and `docs/DECISIONS.md` for the topic instead of reading them whole.
- Behavior nobody has decided: `docs/OPEN-QUESTIONS.md`.
- Reading or changing tickets: `docs/agents/issue-tracker.md`.
- Labelling tickets: `docs/agents/triage-labels.md`.
