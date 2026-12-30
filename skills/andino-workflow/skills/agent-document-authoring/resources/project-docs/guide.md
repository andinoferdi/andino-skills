# Project document set

Read this to install, adapt or audit the documents one repository keeps for agents and for
people. Twelve skeletons sit beside this file. Copy a skeleton to its path, fill it from the
project, and delete every slot, heading and comment that has no content.

## Which documents, and when

Three are always installed. Each of the other nine needs its condition met by something you can
point at: a file, a tracker, a number or the owner's answer. Finding something to write is not a
condition.

| Document | Reader | Create when | Skeleton |
| --- | --- | --- | --- |
| `AGENTS.md` | Agents | Always | [AGENTS](AGENTS.template.md) |
| `CLAUDE.md` | Claude Code | Always; the single line `@AGENTS.md` | [CLAUDE](CLAUDE.template.md) |
| `README.md` | People | Always | [README](README.template.md) |
| `CONTEXT.md` | Both | A business term has two names or two meanings across code, screens and people, or would be guessed wrong from its name | [CONTEXT](CONTEXT.template.md) |
| `docs/ARCHITECTURE.md` | Both | Two or more modules or services exist, and a rule says which may call or change which | [ARCHITECTURE](ARCHITECTURE.template.md) |
| `docs/STANDARDS.md` | Both | With the code rules in it, `AGENTS.md` passes about 120 lines | [STANDARDS](STANDARDS.template.md) |
| `docs/DECISIONS.md` | Both | A small decision, or a deviation from a written rule, is already made and its reason is known | [DECISIONS](DECISIONS.template.md) |
| `docs/OPEN-QUESTIONS.md` | Both | A question is left that neither the code nor the owner answered | [OPEN-QUESTIONS](OPEN-QUESTIONS.template.md) |
| `docs/adr/NNNN-<title>.md` | Both | A decision is hard to reverse and its reason is known | [ADR](adr.template.md) |
| `docs/<feature>/README.md` | People | A feature spans several files and has a rule, state or failure that no single file shows | [feature](feature.template.md) |
| `docs/agents/issue-tracker.md` | Agents | Agents read or write tickets for this project | [issue tracker](issue-tracker.template.md) |
| `docs/agents/triage-labels.md` | Agents | That tracker marks the state or kind of a ticket with labels | [triage labels](triage-labels.template.md) |

## Procedure

1. **Audit what exists.** List every document, map it to the table by its job rather than its
   name, and mark it as reference or as work record (plan, test log, finished spec, change note).
   Check its claims against the code and against the other documents. Done when every document has
   a verdict and every contradiction is listed with both locations.
2. **Decide the set.** For each row write create, change, keep or skip, with the evidence for its
   condition. A project that is new or small usually ends with the first three. Done when all
   twelve rows have a verdict.
3. **Propose, then wait.** Show the verdicts, the text of new files, a diff for each existing one
   and the questions only the owner can answer. In a repository shared with others, ask whether
   the team agreed to the new files. Change no existing file before the owner approves. Done when
   the owner has answered.
4. **Write the approved files.** Fill from the code, the configuration and the owner's answers,
   and keep the source of each rule for the report. In `AGENTS.md` keep only the pointers whose
   file exists. Done when no `<slot>` or comment from a skeleton is left, every path named in a
   document exists, every rule of a document you shortened has a verdict in the
   [preservation ledger](../audit-rubric.md), and a search for each rule in `AGENTS.md` finds it
   stated in no other file.
5. **Hand over for pruning.** List each rule with its source and ask the owner to cut what they
   would not defend in a review: in one study files written by developers helped agents more than
   files a model generated. Done when the report lists the files created, changed, skipped with
   the reason, and proposed for deletion.

## Rules for the set

- **One home per fact.** Move content between documents and leave a pointer; a copy in two files
  is how they start to contradict each other, and a shortened copy is still a copy.
- **Split code rules by what a breach costs.** A rule whose breach leaks or loses data, money or
  access stays in `AGENTS.md`, one line each, because an agent may never open the other file. How
  to apply it, and every other code rule, goes to `docs/STANDARDS.md`, which names the rule it
  details and does not state it again. A rule that binds one feature goes to that feature's README.
- **Moving is not deciding.** A moved or shortened rule keeps its meaning, its numbers and its
  exceptions, and the order of sources stays as it was. When one looks wrong, keep it and report
  both locations; the owner decides.
- **A check beats a sentence.** Name the lint, test or command that enforces a rule only after
  finding it in the repository. Say it runs in CI only when the CI configuration runs it.
- **Record rules, do not invent them.** A rule enters when the code already follows it or the
  owner states it. General good practice stays out.
- **An organisation's standard wins.** When one applies, `docs/STANDARDS.md` points to it and
  holds only what this project adds or does differently.
- **Unknown stays a question.** A decision whose reason is unknown goes to
  `docs/OPEN-QUESTIONS.md`, never into an ADR that says "not recorded". A file that does not exist
  is also a question, never an entry in the order of sources.
- **Work records leave the set.** Propose their deletion; delete nothing before approval.
- **Write inside the repository folder only.**

## Fitting into a repository that already has documents

- Keep its paths, format and language. An existing `docs/decisions/` stays where it is, and a
  README in English stays in English. In a new repository, `README.md` and feature documents use
  the language the team works in, the rest is in English. The two skeletons for people are in
  Indonesian; translate their headings when the team works in another language.
- An `AGENTS.md` that is too long is split by moving: terms to `CONTEXT.md`, code rules to
  `docs/STANDARDS.md`, module boundaries to `docs/ARCHITECTURE.md`, feature behavior to
  `docs/<feature>/README.md`. Before moving a numbered or linked section, search the code, tests
  and documents for references to it, then update them or keep its number. Record the move in
  `docs/DECISIONS.md` with the new location.
- A decision log that is too long is not rewritten. New entries follow the short form; propose
  moving an old entry only when it is hard to reverse (to an ADR) or describes how a feature works
  now (to its README).
- An installed document belongs to its project. A later change to a skeleton does not reach it;
  ask for an audit to compare them.

## Request

Short form, where this skill is installed:

```text
Use andino-agent-document-authoring to install the project document set in this repository.
```

Full form. Its Constraints repeat the rules, so it also holds where this skill is not loaded:

```text
Skills: andino-agent-document-authoring, andino-documentation-and-adrs
Mode: brainstorm first
Task: prepare the documents agents and people read in this repository.
Always:
- AGENTS.md: rules the code does not show, gotchas, the order of sources when documents disagree, and pointers to other documents; about 120 lines at most
- CLAUDE.md containing the single line @AGENTS.md
- README.md: what the project is, how to run it and how to test it
Only when the project has real content for it, with the evidence named:
- CONTEXT.md: business terms that would be guessed wrong
- docs/ARCHITECTURE.md: modules and which may call which
- docs/STANDARDS.md: the code rules, moved out of AGENTS.md when it gets too long, each with the lint or test that enforces it; rules whose breach leaks or loses data, money or access stay in AGENTS.md only
- docs/DECISIONS.md, docs/adr/: decisions whose reason is known, small and hard to reverse
- docs/OPEN-QUESTIONS.md: what nobody has answered
- docs/<feature>/README.md: how a feature works, for people
- docs/agents/issue-tracker.md, docs/agents/triage-labels.md: how agents use the tracker
Context/evidence: read the code, README, config and existing docs first. If the repository already has documents, audit them first and separate reference from work records (plans, test logs, finished specs).
Done when: every rule points to its source, in the code or in my answers; no fact is written in two files; nothing the agent can read straight from the repository (folder trees, dependency lists) is copied; there is a list of files created, changed, skipped and proposed for deletion.
Constraints:
- do not guess the reason for a decision; ask me
- delete nothing and commit nothing until I approve
- change no existing file until I approve; show a proposal or diff first
- write an ADR only when its reason is known; otherwise record it in docs/OPEN-QUESTIONS.md
- write no plans or test notes
- never use a file that does not exist as a source of truth
- write nothing outside the repository folder
```

A whole first turn, ending on the proposal and the owner's questions:
[reference-set example](../reference-set-example.md).
