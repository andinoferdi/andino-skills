---
name: andino-brainstorming
description: Use when the goal, success criteria or a consequential product or architecture choice is open, or the user asks to brainstorm, interview, grill or stress-test a design. Operates under Andino Workflow governance.
---

# Find out what the user wants before anything is built

Internal method ID: `andino-brainstorming` (aliases: `brainstorming`, `interview-me`, `grilling`, `grill-me`, `grill-with-docs`).

> **Andino Workflow Member Skill**
> Operates under Andino Workflow: proportional investigation, evidence-based
> decisions, one durable checkpoint and clean handoff. Do not invoke the workflow
> recursively. Loading this resource changes neither tools nor permissions.

## Purpose

Help the user settle what to build and why. The useful result of a round is a decision
that changes the design. Spend the user's attention where two plausible answers would
lead to different outcomes.

## Trigger and non-trigger

Use for an unclear goal, a consequential choice the user still owns, or an explicit
request to brainstorm, interview, grill or stress-test a design. Keep settled decisions
even when explicitly invoked.

**Fast exit.** For a fully specified change, approved plan, routine fix, explanation or
comparison of known options, answer or follow the authorized route directly. Respect
requests to discuss only. If a small choice is reversible and delegated, make it and
give the reason. A clear task needs no interview or design ceremony.

## Select a resource, not a second lifecycle

Stay in this file for ordinary rounds and short designs. Read only the matching
resource when the condition occurs. Direct use of a resource starts no extra workflow.

| Current need | Resource | Skip when |
| --- | --- | --- |
| Consequential decisions span sessions and need a persistent dependency map | [Decision frontier](resources/decision-frontier/guide.md) | A conversation can settle them |
| One feasibility or visual question needs a disposable experiment | [Feasibility probe](resources/feasibility-probe/guide.md) | Existing evidence answers it |
| The user wants to generate and validate competing product directions | [Idea validation](resources/idea-validation/guide.md) | Reviewing one choice against a known goal |
| Someone outside this conversation must answer later | [Async questions](resources/async-questions/guide.md) | The user or the project can answer |
| Writing a full architectural design, ADR or glossary entry | [Templates](resources/adr-and-glossary-template.md) | A short design in chat suffices |

## Prerequisites

Start with the request, decisions already made and relevant project instructions.
Use the current ticket and comments, the applicable glossary (follow `GLOSSARY-MAP.md`
by context), nearby specs, ADRs, configuration, code and tests to settle facts. Read
the parts that could change a question or recommendation. Reuse findings until the
source or the premise changes. For unattended work see [Fallback](#fallback).

## Procedure

1. **Find the gap.** Identify the user, the moment that needs to improve, the desired
   result and the binding constraint. Distinguish the outcome from the requested
   feature. Check whether an existing path already solves it. If the request conflicts
   with current behavior, show both and their impact. For a reversal, name the ADR,
   ask whether to supersede it and why, and propose a replacement record.
   **Done when** every missing item is a decision, a checked fact or a named gap with
   what would settle it.

2. **Open at the first real uncertainty.** In the user's language, give your reading
   and the finding that matters in a sentence or two. Keep the first reply under 200
   words. Use one of these endings.

   | Situation | End with |
   | --- | --- |
   | The purpose is missing or vague | One open question about an actual moment, with a tentative guess, its basis and what the answer changes. Let them describe it before suggesting features. |
   | Purpose known, decisions open | The ready questions from step 3. Skip asking why again. |
   | The user wants a feasibility check | The exact question, cheapest throwaway probe, success signal and request to run it. |
   | Enough is known for a design | Your recommendation and short design for approval. For an already approved design, use step 6. |

   For separate projects, agree the order. For several sessions show the dependent
   decisions and where you will track them, then start at the root. If you initiated
   the interview, offer to proceed on your stated reading instead. **Done when** the
   next reply can settle something material. If the purpose stays vague, ask for the
   last time the problem happened. When further questions teach you nothing, say
   which assumption still prevents a useful recommendation.

3. **Ask only ready questions.** Track stable IDs, dependencies and answers privately
   or in the existing map. Separate confirmed decisions, your proposals (including
   delegated calls with reasons), and open items with the work each blocks.
   A decision is ready only when **every prerequisite is settled**, including facts
   that could reverse your recommendation. Inspect those facts yourself. While a
   check is pending, give a safe interim choice only when needed and identify the decisive check. Hold any
   affected question or recommendation until the evidence arrives.

   With a clear purpose, ask the independent user decisions together, most important
   first. Use one short numbered item each. Anchor it in evidence or their last
   answer, give a reasoned recommendation and its cost, and phrase it so “yes”
   accepts the recommendation. Hold both the question and suggested answer for a dependent choice until
   its prerequisite is settled, even under time pressure. Make routine technical calls yourself. **Done when** each question
   has an answer that would change what you build.

4. **Read the entire reply before moving on.** Apply the [answer table](#handling-replies).
   Recompute dependencies, retaining unaffected answers. Recap only what changed
   and what it unlocks after a pivot, three questions on a branch or a request to
   speed up. Stop interviewing when you can explain how the user would judge the
   next choices and no material user decision remains. **Done when** every prior
   item is answered, explicitly delegated, still open or dropped for a stated reason.

5. **Recommend and test a design.** Compare two or three viable approaches on the
   same constraints. Lead with your pick, the evidence, the cost and what would
   change it. If only one fits, explain the deciding constraint. When the user owns
   a real trade-off, let them choose before drafting. When they delegated the means
   or already picked, go straight to the design.

   Walk through the hardest concrete case. Try to make the design fail even when
   implemented exactly as written. If you cut a feature, show how the remaining
   design still achieves the goal. Turn the risk into an observable check.
   **Done when** the [output](#output) preserves the outcome, identifies whose
   decisions it contains and gives a builder a way to tell success from failure.

6. **Confirm the change they saw.** Ask for explicit approval of the visible design
   once. Reuse existing approval for unchanged scope. Before approval, stop short
   of implementation, scaffolding, installs and new projects. An authorized
   throwaway probe stays disposable. If the user explicitly opts out of interviewing,
   state your reading and significant defaults and follow the authorized route.
   **Done when** the design is confirmed or the unresolved choice and blocked work
   are clear. Respect a request to stop. Only continue into planning or execution
   when that next step is authorized.

## Handling replies

| Reply | Action |
| --- | --- |
| A short, unambiguous answer | Close exactly what it answers. Silence settles nothing. |
| Partial answer or request for context | Keep the original numbers. Explain the trade-off first. Name the remaining open IDs briefly and wait. Skip the next round and avoid repeating the questions. |
| A correction to the goal | Drop obsolete branches and reopen only answers that relied on the old premise. |
| “Yes” plus new evidence | Check the evidence before acting. Show any material change and seek approval only for that revision. |
| “Whatever you think” | Take that choice only. For a hard-to-reverse decision, present two concrete options with your pick and wait. |
| “Sounds good” to an idea | Carry the direction forward. Approval covers only a design they actually saw. |
| “Best practice”, “modern” or similar | Ask what they would change if they had nothing to justify. Translate it into observable behavior. |
| “Hurry” | Combine ready choices with defaults. Keep blockers visible. |

## Language and decisions

Use plain language, not internal method names. Use a concrete example to separate overloaded terms. When two concepts share a name
within one context, qualify it by its owner. Across contexts the context can suffice.
Resolve conflicts with the glossary before adopting a new term. In authorized docs
work, record resolved terms immediately in the right glossary. Start one only for
terms that carry behavior. Keep code names in the design.

Offer an ADR only for a confirmed, hard-to-reverse trade-off that would surprise
a future reader. Record the reason and consequence after confirmation, within the
project's writing permissions. Use the [relevant format](resources/adr-and-glossary-template.md).

## Shortcuts that skip the decision

| Shortcut | Correction |
| --- | --- |
| “I'll ask which files need changing.” | Inspect them. Bring a proposal the user can correct. |
| “The name tells me what it does.” | Check actual behavior before recommending a dependent choice. |
| “They said yes.” | Check what was shown and what else changed in that message. |
| “The spike works, I'll keep building on it.” | A production change needs its own decision and authorization. |

## Red flags

- a question whose answer is already in the conversation or the project;
- a dependent question asked before its prerequisite is settled;
- implementation, scaffolding or an install before the design is approved.

## Ownership and permission boundary

Andino coordinates progress and authority. This method owns the interview and design.
It grants no permission to write, install, publish, commit, message others or start
agents. Consult `andino-delegation` when considering a subagent and follow the user's
approval limits. Prefer inline fact checks.

## Output

- **Spike.** Give the question, test and signal. After an authorized run, report the
  observation, limits and design implication. No spec or ADR.
- **Bounded change.** In chat, use a short paragraph and a concrete check. State the
  agreed behavior and affected area, your call and why, any blocker and what stays
  out. Name the failure to avoid. Show one case that should work and one that must not. Ask for approval.
  Skip files and repeated headings. After approval, use `andino-tdd` or the authorized route.
- **Architectural change.** For a new subsystem, boundary, data model or integration,
  use the [full design](resources/adr-and-glossary-template.md#design-document).
  State outcome, user, why now, success, constraint, out of scope and anti-goal once.
  Include failure behavior and a sketch for visual work. Read it as a builder with
  no chat history. Use a fresh reader when authorized and available. Fill gaps from evidence, label minor calls and take remaining
  material questions back together. After confirmation, hand off to `andino-planning`.

Escalate when wider impact emerges and explain why. Keep the stronger checks once
that impact is known. Carry terms and checks into tests and consequences into review.

## Verification

- [ ] Every question changes the result and has no answer in the conversation or project.
- [ ] The recommendation survives the edge case, or the design says what must change.
- [ ] Every open choice retains its identity and blocks only the work that depends on it.
- [ ] The user can distinguish agreed scope, your proposals and unresolved decisions.
- [ ] Approval still covers the current design and the authorized next action is clear.

## Worked example and anti-pattern

See [customer export](resources/worked-example.md) for a partial answer and an approved
design. Asking about link expiry before anyone needs a link creates work the answer
may eliminate.

## Fallback

Without a reachable user, return confirmed scope, reversible proposals, missing
evidence and what each open item blocks. Stop before blocked work. Without a permitted
independent reader, do the architectural review yourself and label it self-review.

## Local resources

Use the [resource table](#select-a-resource-not-a-second-lifecycle) for the four
specialized procedures and writing formats. [License notices](references/license.md).

## Operational example (offline)

This fixture checks the distinction between resolved prerequisites, a material
open frontier and design confirmation. It does not measure interview quality.

```python andino-operational-example
import os

def next_step(decisions, design_confirmed):
    settled = {name for name, (_, done) in decisions.items() if done}
    frontier = tuple(
        name for name, (dependencies, _) in decisions.items()
        if name not in settled and settled.issuperset(dependencies)
    )
    if len(settled) < len(decisions):
        return ("ask", frontier) if frontier else ("blocked", ())
    return ("handoff", ()) if design_confirmed else ("confirm", ())

if __name__ == "__main__":
    decisions = {
        "roles": ((), True),
        "sharing": (("roles",), False),
        "expiry": (("sharing",), False),
    }
    assert next_step(decisions, False) == ("ask", ("sharing",))
    assert next_step(decisions, True) == ("ask", ("sharing",))
    decisions["sharing"] = (("roles",), True)
    assert next_step(decisions, False) == ("ask", ("expiry",))
    decisions["expiry"] = (("sharing",), True)
    assert next_step(decisions, False) == ("confirm", ())
    assert next_step(decisions, True) == ("handoff", ())
    raise SystemExit(1 if os.environ.get("ANDINO_NEGATIVE") == "1" else 0)
```

## Provenance

Adapted from Addy Osmani's `interview-me` (addyosmani/agent-skills 1d32b88), Matt Pocock's
`grilling` (mattpocock/skills 7739eae), `grill-with-docs` (447ca70) and `domain-modeling`
(2b7ab8c), and Jesse Vincent's superpowers `brainstorming` (obra/superpowers 22f0b46), under the
MIT license. See [references/license.md](references/license.md). Sizing, decision
states, the four sub-resources and the workflow handoff come from the earlier Andino skill.
