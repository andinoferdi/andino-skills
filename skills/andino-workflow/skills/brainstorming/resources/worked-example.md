# Worked example: Customer export

The user asks for a customer export. The current job already writes a tenant-scoped
CSV in the background. Audit users cannot read customer emails.

## Find the purpose

> The existing job can produce the CSV. My guess is finance needs to compare
> records across systems. What will the person downloading the file do with it?
> That determines what belongs in it and who needs access.

The user says account owners reconcile records quarterly. They want to settle two
questions today, who may request the file and how long to keep it.

## Keep a partial answer

> 1. Should only account owners be able to request the file? I recommend yes.
>    The CSV contains email addresses that audit users cannot read.
> 2. Should we use the existing seven-day retention period? I recommend yes to
>    limit exposure, provided reconciliation finishes within the week.

The user replies, “1 yes. What if I need the original on day ten?”

> After seven days you'd have to export again. If a customer record changed,
> the new file could differ. Keeping it longer preserves the original but also
> keeps those addresses available longer. Only question 2 is still open.

The user answers, “Seven days is enough. Only the person who requested it
should get it, and no public links.”

## Confirm once

> Owners can request a CSV for quarterly reconciliation. Only the requesting
> owner can download it for seven days. No public links. I suggest rechecking
> ownership at download so a former owner loses access immediately.
>
> Try the same URL as the requester, another owner, an auditor and a user from
> a different tenant. Only the requester should get the file, and nobody should
> get it after expiry. Do you approve this design?

A plain yes confirms the design. If the user adds “and auditors need a copy,”
resolve the conflict with email access first. Keep the lifetime settled. Start
planning only if authorized.

## Anti-pattern

Asking about file formats, delivery schedules and link expiry in the first reply
misses the existing CSV job and presumes a sharing feature the user ruled out.
