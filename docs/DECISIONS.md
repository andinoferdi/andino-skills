# Decisions

- 2027-01-01: A family member has one instruction file, `GUIDE.md`. `andino-workflow` members used to
  ship `SKILL.md` and a `GUIDE.md` with the same body, and setup installed both inside the family
  folder. Codex walks six levels and does not stop at a `SKILL.md`, so it listed all 34 members twice
  (71 entries for 37 skills in Codex CLI 0.177.4). Setup now installs the guide as the `SKILL.md` of
  `andino-<id>`; the portfolio's installer protocol is 2, and setup still reads the older layout.
  Removed in the same cleanup, approved by the owner: 16 `contract.md` files that repeated the guide
  beside them and one that only pointed to it, three relocation records, `check_andino_reliability.py`
  (it read no method from the real package) with its two eval files, the one-off skripsi importer, 149
  Three.js READMEs and 67 `agents/openai.yaml` that no host read. The upstream sources those READMEs
  named are now a table in the family's `references/license.md`.

- 2027-01-01: A skill keeps every license, notice and provenance record in one file,
  `references/license.md`, with each license text in full and the files it covers. The separate files
  in `references/legal/` and the notices beside Three.js assets and examples are gone. The cost: an
  example or asset folder copied on its own no longer carries its notice, so the family `SKILL.md`
  and the license file say to copy the matching section too. `andino-workflow` members keep their own
  `references/license.md`. In the same cleanup the download scripts, the old migration scripts and the
  family standard (now `CONTRIBUTING.md`) were removed.

- 2027-01-01: macOS installer tests no longer run on pull requests or pushes to `main`; they run
  nightly, on manual dispatch and on release tags. GitHub could not provide macOS runners often
  enough: 10 of the 12 red runs since 2026-12-01 were a macOS job cancelled after 15 minutes
  without a runner, and in the recorded history a macOS test never failed on its own. A second
  workflow reruns such jobs, at most twice. Installer test modules now run in parallel. Review in
  March 2027: GitHub announced more macOS capacity for January and February
  ([discussion 211885](https://github.com/orgs/community/discussions/211885)).

- 2027-01-01: The `WebBased` branch is retired: the owner deleted it ("semua yang berhubungan
  tentang webbased hapus aja"). The Focus reference check that compared `priority-a.md` with it,
  the pinned commit, the CI fetch step, `--webbased-ref`, its tests and the `webbased` Focus eval
  case are removed; `skills/focus/references/priority-a.md`, identical to the branch's last A
  block, is now the only source of A. PRIORITAS. The README row, the web chatbot section of
  `docs/how-to-prompt.md` and the module R pointers in `andino-optimize-prompt` go too. Older
  entries and ADR 0002 stay as the record; what they say about `WebBased` no longer applies.

- 2027-01-01: `andino-plan-execution` is shortened from 25,633 to under 20,000 characters ("Rewrite
  and trial"), because Claude Code may keep only the start of a skill after a compaction. Executor
  details and the evidence-reuse example move to `resources/`. New rules: a branch before the first
  edit on the default branch, a run card read again at every task, a stop (not a ruling) for a smaller
  result than approved, the plan's closing checks, a label saying who saw each piece of evidence, a
  run of each new command on a copy of the data, checkboxes ticked only for what happened, the failing
  line quoted for each review fix, and a review table in both directions. In a blind trial on one
  small project (Sonnet, two runs each, out of 72) the new text scored 69, the old 67, obra's
  `executing-plans` 65 and Addy's `incremental-implementation` 59; all eight runs passed the same 15
  hidden checks. The lead over the old text is within noise, and long runs with a real compaction were
  not tried. Changes made after the trial are untested in a run: a result is written only after it is
  read, a missing function is not a red test, and the fixes from the review of this change (copy of
  the data, run card on resume, consumers of a changed producer, work without a spec).

- 2026-12-30: Layer 1 is rewritten around three task sizes ("Perbaiki, uji, terapkan"). Small work is
  done directly, normal work states its plan in a few lines and carries on, and only a large task
  (several possible results, a new feature, page, dependency, public interface or data change, or
  hard to undo) is researched, reported and held for review. This replaces "Berhenti di tugas nyata"
  of 2026-12-29 in Layer 1, `andino-workflow` and `search-first`. In 24 Sonnet runs on a small sample
  project the old text finished 1 of 6 normal tasks in one turn and the draft 6 of 6, while both held
  all 4 large ones. Research still needs two opened pages, for every large task and for anything that
  rests on a library, an API or a legal or business rule. Domain skills are loaded without asking
  first, except `council`. A map now names every `andino-*` member with its trigger, because Claude
  Code cuts skill descriptions to a budget and Codex lists names only; in the trial both texts found
  the skills with a hidden description, so the map's gain is not shown. Layer 1 goes from 1,463 to
  1,581 words in English and from 1,361 to 1,462 in Indonesian.

- 2026-12-30: `andino-agent-document-authoring` ships twelve skeletons for a repository's documents,
  for agents and for people (`resources/project-docs/`, "Buat 12 sekaligus"). The owner asks for them
  with one sentence and the agent adapts them to the project. Only `AGENTS.md`, `CLAUDE.md` and
  `README.md` are always installed; each of the others needs a condition the agent can point at. A
  council of five advisors and three reviewers rejected installing eight by default: a backend that
  already had nearly every document contradicted itself in two of them. Code rules move from
  `AGENTS.md` to `docs/STANDARDS.md` when the guide gets too long and are never copied. The skeletons
  hold no project content, unlike the generic rules in `put-in-your-projects/` removed on 2026-11-27.
  They are named `*.template.md` so an agent does not load them as live instructions. Trials on
  copies of that backend, one Sonnet run each with the same request, cut its 543-line `AGENTS.md` to
  315 lines with the earlier guide, 82 with the skeletons and 65 after one correction. The correction
  keeps rules whose breach is costly in `AGENTS.md` only; rules stated in two files fell from about
  ten to none. That last run also silently changed which schema source wins, so moving a rule may
  not change it. That wording, and whether agents build better code with the set, is untested.

- 2026-12-30: A correction that arrives a second time must leave a guard behind ("Kerjakan perbaikan
  kecil"). `andino-workflow` now routes it to the existing prevention-review guide, which ranks the
  fix: structure, then a check, then text. The guide was reachable only through an explicit
  retrospective. Neither S-Stack nor pstack is imported: the first is a company coding standard, the
  second overlaps the existing members and its "never block on the human" rule contradicts
  "report, then wait".

- 2026-12-30: One rule sizes every test run (`andino-workflow/references/test-runs.md`, "Pakai
  rekomendasi"): related tests while editing, the changed packages when a task closes, the full
  suite once on the final code before delivery, none while planning, 10 minutes of test time per
  phase and a question before passing it. Members point to it instead of each asking for the full
  suite; followed literally they added up to about twenty full runs in a six-task plan. In one
  office session tests took 68 of 103 active minutes, and a finished plan waited 31 minutes for a
  run. The full run before a push stays, because a subset picked by path can miss a break elsewhere;
  a project rule may narrow it, as the owner's office workspace does. A suite under a minute runs any
  time. `andino-testing` still reruns every live case after a fix. Layer 1 grows from 1,366 to 1,463
  words in English and from 1,270 to 1,361 in Indonesian.

- 2026-12-29: Outside a clone, `andino` runs the installer code of GitHub `main` and reads skills from
  that same commit ("Bangun sekarang"). It keeps a bare copy in `~/.ai-rules/origin.git`, so later
  runs fetch only changes instead of 95 MB. Offline it uses that copy and says so;
  `AI_RULES_SOURCE_COMMIT` goes back to an earlier commit. The owner accepted that whatever reaches
  `main` runs on users' machines at their next setup.

- 2026-12-29: `git pull` and `andino setup` are enough to update ("Keduanya"). The README installs
  with `pip install -e .`, and the `andino` command runs the installer code of the clone it is used
  in, whichever copy is installed (`src/ai_rules/launcher.py`). Before, `pip install .` froze the
  installer: setup read new skills with old code, still reported success, left out 149 Three.js
  entries and put an older agent-defaults block back. Setup never runs pip itself. A release binary
  keeps its own code. A reinstall is still needed for a new Python dependency or a moved clone.

- 2026-12-29: Two strict rules lead Layer 1, `andino-workflow` and `search-first`, so the owner no
  longer pastes them into prompts. Full effort: a usage limit that is running low never shrinks the
  work; it continues in a next session. Research before building: anything beyond a small edit
  starts with how others solved it, with at least two pages opened, then a report that waits for
  the owner's review ("Berhenti di tugas nyata"). `just do it` is no longer the default mode; it
  skips that wait, never the research. The rules leave out the "you are a stupid AI" wording,
  because tests with low-knowledge personas mostly lowered accuracy. The page count is there because
  trial agents told only to open the pages stopped at the search results. Layer 1 grows from 1,013
  to 1,366 words in English and from 965 to 1,270 in Indonesian.

- 2026-12-29: `andino-planning` tries a plan before handing it off: the planner walks the saved
  plan's tasks on a scratch copy of the project, corrects what differs and says what was not
  rehearsed. It also runs the project's own checks before planning, keeps the project working after
  every task, points at code by symbol, and leaves an accepted spec unedited, raising a mistake in
  the reply. In a comparison with the previous version, obra's `writing-plans` and Addy Osmani's
  `planning-and-task-breakdown` (three planning tasks, two of them then built), every build passed
  the same hidden tests, so the change rests on faults seen in real plans, not on a better score.

- 2026-12-16: `andino-optimize-prompt` may add skills. When the user names none it
  adds only the skills and family methods the prompt needs; a paraphrase-only
  request adds nothing. It verifies named skills against the host, corrects
  certain typos and says so, asks when a name is ambiguous, and reports a skill
  that is not installed with its verified official source, without installing or
  replacing it ("Iya, saya setuju kelimanya"). This replaces "it never adds a
  skill"; a named skill is still never dropped.

- 2026-12-16: Each Three.js and NixieFX specialist can be called by its own
  name. Setup keeps one `threejs-skills` catalog choice and registers a small
  entry point beside the router for each guide. Both routes share the same
  scripts, examples and assets.

- 2026-12-15: `andino-testing` joins andino-workflow as member 34, not as a standalone skill: it
  takes its cases from the `tdd` slice list and sends failures back to `tdd` or `debugging`, so it
  is of little use without them, and setup installs it with the workflow. It runs the cases
  against the running app with the project's own tool, writes no unit tests and changes no
  production code. It covers APIs and saved end-to-end suites; layout, console, accessibility and
  performance stay with `browser-testing-with-devtools`. Checks are saved in the project's own
  collection ("yes, go ahead"). Bruno's `bruno-test-writer` has no license file, so none of its
  text is used.

- 2026-11-29: The subagent limit is 3 running at once by default, not a total; the approved
  envelope sets the run's total, and the owner may approve up to 5 at once for a named run
  (delegation, the workflow and guard 10, council waves, Layer 1 through `text.py`). Planning
  marks each task's lane and executor and recommends an execution method; plan-execution chooses
  the executor before task 1 and can run manager-worker execution (a stronger-tier parent accepts
  each task a cheaper worker built, reruns its check and commits; the same worker takes its
  lane's next task by message); delegation weighs usage as tokens times tier price. A council
  (5 advisors, 3 reviewers, Sonnet) chose this over obra's per-task implementer and reviewer and
  over a wording-only change ("Setuju semua", "Setuju, jalankan"). The trial ("Setuju, jalankan
  uji") ran one five-task plan twice each way on Claude Code: equal quality (14 of 14 hidden
  tests in all four runs), but manager-worker cost 37% more ($1.86-1.99 against $1.33-1.50),
  because accepting a short task costs the parent about as much as building it. So manager-worker
  is offered only for large tasks or when the user asks, and short plans stay inline ("Ya, ikuti
  data"). After the PR review, one worker builds at a time in plan-execution: lanes take turns,
  each task is checked and committed alone, and only the parent writes the plan ("A: satu per
  satu").

- 2026-11-29: The agent-defaults block (Layer 1) says each rule once and carries the agent
  guards itself ("Setuju semua", "Setuju, lanjut"). It gains short lines for reused results and
  loop exits, bounded reads and output, and at most two retries of a transient failure, so these
  hold on the direct path and on hosts without andino-workflow; it points to andino-workflow's
  orchestration loop for many similar units, and subagents default to none. Duplicates merge:
  verification lives in the `Done when` slot and the report line, the MCP-the-user-names rule in
  the `Tools/MCP` slot, MCP installs under Permissions. The domain-skill hints stay because Claude
  Code lists some installed skills by name only. No council run: the direction was clear. The
  English block with every skill and five MCP servers drops from 1,057 to 965 words, the
  Indonesian one from 966 to 923.

- 2026-11-29: `andino-repo-clean` joins andino-workflow as member 33. It deletes whole files
  nothing uses only after the owner picks numbers from a list with evidence per row: "hapus,
  bukan arsipkan (riwayat ada di git)", "Jangan tinggalkan laporan cleanup atau folder arsip di
  repo", and untracked files are approved one path at a time. A baseline run without the skill
  deleted without asking, deleted untracked output, made a backup archive and wrote a cleanup
  note into the repository. Council verdict: ship the method as text first, and add `inventory`
  and `trial` helper commands only if an evaluation with the skill loaded shows agents still skip
  the trial removal or batch untracked files. The owner agreed ("Setuju, lanjut rencana"). The
  evaluation with the skill loaded passed every scenario in two samples, so no helper ships.

- 2026-11-29: A project's AI reference documents (`AGENTS.md`, `CLAUDE.md` with `@AGENTS.md`,
  `CONTEXT.md`, ADRs, open questions) are produced with a request that loads
  `andino-agent-document-authoring`, not with a new skill: every project differs in content,
  not in procedure. A council recommended testing the plain request first. On two real
  repositories it produced sound content, and four process failures disappeared once four
  Constraints lines were added. The request, its rules and the audit example live in that
  skill's resources ("buat pr dan juga bisa ga sih buat jadi worked example gitu di skillnya").
  A new skill is reconsidered only if those failures return while the rules are in place.

- 2026-11-29: The repository keeps only files that the skills, the installer, the checks or
  their users need ("saya mau branch main dan webbased bener bener clean"). Trial records, dated
  design specs and plans are removed from `main` and stay out: `.gitignore` closes
  `docs/specs/` and `docs/validation/`, and what remains tracked there is
  `docs/specs/changing-skills.md` plus the data the checks read. Skill provenance lines that
  name old records stay as written. `WebBased`'s README drops its table of the old version.
  The decisions, open questions and ADRs stay.

- 2026-11-27: `WebBased` holds only what a daily chat needs: A. PRIORITAS and seven modules,
  each a `skills/<name>/SKILL.md` that can be uploaded as a skill or pasted (D, E, G, H, R, S,
  U). Modules B, F, I to Q, T and V to Z, the root prompt files and `put-in-your-projects/`
  (engineering rules, PRD, SRS, BRD) are removed. A is rewritten to 4,827 characters so it fits a
  5,000-character instructions field and is set once per chatbot; module G's personal data
  becomes a fill-in template. The Focus check compares only the README's A with
  `priority-a.md`, and the language references live only in Focus. The pin moves to `84406ba`
  (PR 55). Council verdict: keep one folder per module and add the A inventory, the old-versus-new
  A comparison and the Claude Code sync note; the owner agreed ("Ya, tetap Opsi 1").

- 2026-11-27: `ai-rules setup` gets a screen mode for people at a terminal ("Ya, pakai
  dua-duanya"): the Checked A builds, answers fold into one line each, the plan is one line, a
  bar fills per agent, and the check lights up in Kunyit only after a verified run. Kunyit stays
  reserved for done marks; no gradients or confetti. Full paths, installation records and
  per-file lines move to `--verbose`; failed, blocked and manual items always show. Plain mode
  (CI, pipes, `--no-progress`, `--non-interactive`) keeps the old text. No new dependency:
  rich and questionary only; terminaltexteffects was set aside (its maintainer recommends only
  Windows Terminal for animation on Windows, and its effects are built on gradients).

- 2026-11-27: andino-workflow gets its own loop for multi-unit work
  (`skills/andino-workflow/references/orchestration.md`, with a short trigger in SKILL.md): a
  counted work list, results written to the checkpoint in batches, an attempt to clear each
  consequential finding (CONFIRMED / REFUTED / UNVERIFIED), a second sweep until a round adds
  nothing, and a coverage line with the stop reason, inline by default. Claude Code's Workflow
  tool may run approved units under the 3-agent limit; the ultracode keyword or mode is not
  approval. Council verdict: Option 2 plus targeted fixes.

- 2026-11-23: Monorepo. Every skill moves into `skills/<id>/` on `main`; skill
  pins, `promote_skill.py` and `skill_refs.py` are removed. `ai-rules setup` is
  the only install path (no `npx skills` option), installs the clone's `skills/`
  when run inside a clone and GitHub `main` otherwise. Old installs are
  recognized from setup's own records. `WebBased` stays a separate branch with
  one validation pin. Old skill branches are deleted only after the owner
  approves. Entries below dated 2026-11-22 describe the pinned layout and are
  superseded. See [ADR 0002](adr/0002-skills-live-on-main.md).

- 2026-11-22: Main's `release_manifest.json` is the only version anything reads.
  CI, the tests and `ai-rules setup --source latest` use the pinned skill commits;
  a skill branch head reaches users only after a promote PR passes CI and is
  merged. Promotion is started locally with `python scripts/promote_skill.py
  <skill>` under the owner's `gh` login. A ruleset on `main` requires a PR with
  green CI. `natural-writing` is the first real promotion; the other branches
  ahead of their pins follow so users are not downgraded. See
  [ADR 0001](adr/0001-main-pins-skill-versions.md).

- 2026-11-22: `threejs-skills` is pinned at `4fe9d9c` instead of `7ff3f57`, because
  `docs/threejs/inventory.json` (now `src/ai_rules/verification/data/threejs_inventory.json`) on main already describes `4fe9d9c` (README-only
  changes). Pinning the older commit made the inventory check fail.

- 2026-11-22: CI and the promote clone pin only `origin/<skill>`, as CI always had.
  Tests that read a local branch name keep skipping on runners; reviving them is
  tracked in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

- 2026-12-30: A defaults block setup wrote earlier that is gone now is never put back silently.
  Interactive setup asks to reinstall or skip it; a run without a terminal keeps reporting a
  conflict that names the command.
