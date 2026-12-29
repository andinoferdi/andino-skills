# Land an open pull request

Internal Andino resource under `andino-git-skills`. Loading it changes neither tools nor
permissions.

## Purpose

Take a pull request (a merge request on GitLab) from open to merged: the commit that was reviewed
and tested is the commit that lands, only on finished green checks, and the cleanup afterwards
loses no commit and no file.

## Trigger and non-trigger

Use when the user asks to merge an open PR, to merge it once CI is green, or to clean up after a PR
was merged.

Do not use for: opening the PR ([branch-integration](../branch-integration/guide.md)), its text
([pr-draft](../pr-draft/guide.md)), answering review comments (`code-review`), or a merge that stays
local.

## Procedure

The commands are for GitHub's `gh`; GitLab has `glab mr view`, `glab ci status` and `glab mr merge
--sha <sha>`. On another forge read the same facts from its page or API.

1. **Read the PR as it is now.** `gh pr view <n> --json
   state,isDraft,headRefName,headRefOid,baseRefName,mergeable,reviewDecision,statusCheckRollup,commits`,
   plus its comments and open review threads. Compare `headRefOid` with the commit you verified and
   with the local branch: `git log --oneline <headRefOid>..<branch>` lists local commits the PR does
   not have. Local commits that were never pushed: ask whether they belong in this PR, and until
   the answer land only what the PR holds. Done when: you have the head SHA, the base, the review
   state, every open thread and every local commit the PR lacks.
2. **Wait for the checks, with an end.** `gh pr checks <n> --watch --fail-fast`, in the background
   when the host can, or a poll every 30 seconds or slower. Stop after about twice the time the last
   run took and report what is still pending. Pending is not green. A PR that reports no checks is
   not green either: say so, run the project's own check on the head SHA and ask. Done when: every
   check on the head SHA has finished, and you have its name and result.
3. **On red, find out why.** Read the failing log (`gh run view <run-id> --log-failed`). A cause in
   this change gets a fix, a new commit and a push, when the user's words cover fixing it; the new
   head SHA starts step 1 again. A cause outside the change (runner, network) gets one rerun, and the
   report says so. Never merge past red, and never switch a check off to get to green. Done when:
   the checks are green on the current head SHA, or the failure and its cause are reported and you
   stop.
4. **Merge the commit you checked.** Use the method the project uses (its rules,
   `gh repo view --json mergeCommitAllowed,squashMergeAllowed,rebaseMergeAllowed`, the last merges
   in `git log`):

   ```bash
   gh pr merge <n> --merge --match-head-commit <sha>     # or --squash, --rebase
   ```

   `--match-head-commit` refuses when someone pushed after your check; go back to step 1. `--admin`
   (skips the requirements) and `--auto` need the user's words. Leave `--delete-branch` to step 6: it
   also deletes the local branch. Done when: the command succeeded, or its refusal is quoted.
5. **Prove that it landed.** `gh pr view <n> --json state,mergeCommit` says `MERGED`; then
   `git fetch <remote>` and `git merge-base --is-ancestor <merge commit> <remote>/<base>` exits 0. When
   the merge is also a release, check the run on the base too. The local base branch stays behind:
   say so, and move it (`git merge --ff-only`) only when the user asked. Done when: the merge commit
   is on the remote base.
6. **Clean up what the user named.** The worktree goes through
   [Cleanup](../branch-integration/guide.md#cleanup), ignored files included. For the branch try
   `git branch -d <branch>` first. After a squash or rebase merge Git always refuses, because the
   commits on the base are new ones. `git branch -D` is allowed in that case only when all three hold:

   | Check | How |
   | --- | --- |
   | The user asked to delete or clean up this branch | their words |
   | The forge says the PR is merged | `state` is `MERGED` |
   | The branch holds nothing the PR did not | `git rev-parse <branch>` equals the PR's `headRefOid` |

   When the last check fails, the extra commits exist only there: keep the branch, list them and
   ask. Delete the remote branch only when the user named it or the project does that on merge.
   Done when: `git worktree list` and `git branch --list <branch>` show what is gone and what stayed,
   each with its reason.

## Shortcuts that break landing

| Shortcut | What happens instead |
| --- | --- |
| "The checks are pending, but they always pass." | Wait for the result on this SHA. |
| "No checks reported, so nothing failed." | Nothing ran. Say so and ask. |
| "The PR was green an hour ago." | Green belongs to a SHA. Compare the head and pin it. |
| "`-d` refused after the merge, so `-D`." | Only when the branch tip equals the PR head. Otherwise a commit is lost. |
| "Review is done, but one more pass can't hurt." | Threads resolved and checks green: put the merge decision to the user, and move new ideas to a later PR. |
| "`--admin` gets it through." | It skips the rules the team set. The user decides that. |

## Output

```text
PR: <number, url>, head <sha>, base <branch>
Checks: <name -> result> on <sha>
Merged: <method> as <merge commit>, authorized by "<user words>"; on <remote>/<base>: yes
Cleanup: worktree <removed | kept: reason>; branch <deleted: evidence | kept: commits only there>
Needs you: <unpushed commits, files, open threads, or nothing>
```

## Permission boundary

Merging a PR, deleting a branch and deleting a remote branch each need the user's words. "Merge once
CI is green" covers one merge of this PR, not a fix that changes its behaviour, `--admin` or the next
PR.

## Provenance

Andino's own procedure. Its cases come from problems reported to the reference skills: no way back
from review to merge (obra/superpowers 2316) and `branch -d` refusing after the history was rewritten
(mattpocock/skills 1251). Notices: [license](../../references/license.md).
