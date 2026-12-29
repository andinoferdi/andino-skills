# Resolve a merge or rebase conflict

Internal Andino resource under `andino-git-skills`. Loading it changes neither tools nor
permissions.

## Purpose

Finish a stopped merge, rebase, cherry-pick or revert so that the result does what both sides
meant, proven by tests, with nothing dropped silently.

## Trigger and non-trigger

Use when the user asked to resolve conflicts, or asked for a rebase or merge "and resolve the
conflicts".

Do not use for: a merge that hits conflicts the user did not mention
([branch-integration](../branch-integration/guide.md) aborts it and reports a proposal), or a tree
without unmerged paths.

## Procedure

1. **Name the operation and the sides.** `git status` names it; `git diff --name-only
   --diff-filter=U` lists the unmerged files. Record the start point (`git rev-parse ORIG_HEAD` for a
   merge, `git rev-parse <branch>@{1}` or the SHA you noted before a rebase).

   | Operation | `ours`, stage 2, `HEAD` | `theirs`, stage 3 |
   | --- | --- | --- |
   | merge | the branch you are on | the branch coming in |
   | rebase, cherry-pick | the new base, with commits already replayed | your own commit being replayed |

   Done when: you have the operation, every unmerged file and which side is whose.
2. **Read what each side meant.** Per file: `git show :1:<file>` (before both), `:2:<file>`,
   `:3:<file>`, and the commits behind them (`git log --oneline <merge-base>..<side> -- <file>`,
   then `git show`). A test or ticket added with a side states its intent. Done when: you can write
   one line per side per file: what it changed and why.
3. **Combine the intents.** Edit the file so both hold; code neither side wrote is often needed (one
   side adds a parameter, the other changes the arithmetic). Change only what the conflict touches:
   a neighbouring function that now looks inconsistent goes in the report, not in the commit.
   Special cases:
   - Lockfiles and generated files: do not merge by hand. Resolve their source, then run the
     project's generator or package manager.
   - One side deleted or renamed what the other edited: find where the code went and carry the edit
     there, or confirm that it is obsolete.
   - Both intents cannot hold (two different values for one rule): that is a product decision. Stop,
     quote both and ask. When nobody can answer, leave the operation as it is or abort it, and say
     which.

   `git checkout --ours` or `--theirs` on a whole file drops the other side: only when step 2 shows
   that side is fully contained. Done when: each conflict has a resolution, and each line that was
   dropped has a reason.
4. **Check before you continue.** `git diff --check` and a search for `<<<<<<<` in the files find
   leftover markers. Look also at files that merged without a conflict but use what changed (a
   renamed function, a new parameter). Run the project's tests; in a rebase, for each commit you
   resolved. Stage by name. Done when: no unmerged path and no marker is left, and the tests of both
   sides pass.
5. **Finish without an editor.** An editor waits for input that never comes.

   ```bash
   git commit --no-edit                      # merge
   GIT_EDITOR=true git rebase --continue     # rebase; also cherry-pick and revert
   ```

   In PowerShell set `$env:GIT_EDITOR = 'true'` first. The next commit of a rebase can conflict again:
   back to step 1. `git rebase --skip` drops a commit, so use it only when its change is already in
   the base. Done when: `git status` shows no operation in progress, and `git range-diff
   <base> <start> HEAD` (or the merge diff) shows every original commit accounted for.
6. **Test the finished tree and report** what the Output block lists. A rebase rewrote commits: if the
   branch was pushed, updating the remote is a force push and needs the user's words
   (`--force-with-lease=<branch>:<sha>`). Done when: the tests ran on the final commit and every
   conflict is in the report.

## Shortcuts that break a resolution

| Shortcut | What happens instead |
| --- | --- |
| "Take ours, it's our branch." | In a rebase `ours` is the other side. Check the table. |
| "Keep both blocks, one after the other." | Two versions of one function: the last one wins and the first is lost. Combine them. |
| "The markers are gone, so it's resolved." | Run the tests of both sides. |
| "I'll fix the lockfile by hand." | Regenerate it from its source. |
| "This conflict is trivial, no need to mention it." | List it. The author knows which line mattered. |

## Output

```text
Operation: <merge | rebase> of <branch> onto <base>, from <start sha> to <end sha>
Conflicts: <file: what each side wanted -> how both hold, or what was dropped and why>
Regenerated: <file, command | none>
Tests: <command> -> <result> on <end sha>
Needs you: <a decision, a force push to update the remote, or nothing>
```

## Permission boundary

Resolving needs the user's words for the merge or rebase with its conflicts. This guide grants no
push, no force push and no choice between two product rules.

## Provenance

Andino's own procedure. The editor case comes from a report to Matt Pocock's skills (mattpocock/skills
978). Notices: [license](../../references/license.md).
