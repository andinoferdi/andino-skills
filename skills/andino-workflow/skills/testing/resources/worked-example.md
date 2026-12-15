# Worked example: from the slice list to the rerun

An invented meeting-room service. `tdd` has just added "a booking can be extended once, by 30
minutes". `npm test` is green. The project has a Bruno collection in `api/bruno`.

## The slice list that `tdd` left

| # | Behavior | Seam | Example |
| :--- | :--- | :--- | :--- |
| 1 | A booking is extended by 30 minutes | `extend(booking)` | ends 10:00 -> 10:30 |
| 2 | A second extension is refused | `extend(booking)` | extensions 1 -> `EXTEND_LIMIT` |

## Gates 1 and 2: target and cases

`environments/Local.bru` points at `http://127.0.0.1:4100`, so no question is needed. Rows 1 and 2
keep their numbers and values. Cases 3 to 6 are what only the running app can show.

| # | Behavior | Request | Expected |
| :--- | :--- | :--- | :--- |
| 1 | extended by 30 minutes | `POST /bookings/B1/extend` as owner | 200, `ends_at` 10:30 |
| 2 | a second extension is refused | the same `POST` again | 409, `EXTEND_LIMIT` |
| 3 | the new end is saved | `GET /bookings/B1` after case 1 | 200, `ends_at` 10:30 |
| 4 | no login | `POST` without a token | 401, `UNAUTHENTICATED` |
| 5 | a guest may not extend | `POST` as guest | 403, `FORBIDDEN` |
| 6 | a booking of another company | `POST /bookings/B7/extend` | 404, `NOT_FOUND` |

## Gates 3 to 5: start, write, run

Port 4100 is free. The app starts as process 5120 and `/health` answers. The folder
`api/bruno/Extend booking` gets one reset request and six cases.

```text
$ npx --no-install bru run "Extend booking" -r --env Local --reporter-json <temp>/report.json
exit 1    requests 7, skipped 0, assertions 13, failed 2
2   status expected 409, got 200
3   ends_at expected 10:30, got 10:00
```

Planned 6, run 6. The unit tests never saw this: `extend` is right, but nothing reads the stored
booking.

## Gate 6: can every check fail?

Against the stub, all six cases fail and only the reset passes. No check is empty.

## Gate 7: hand it over

`GET /bookings/B1` by hand shows 10:00 after a successful extension. `routes/bookings.js:48` sends
the result back without calling `save`. That line explains both failures, so the cause is known:

```text
To tdd: cases 2 and 3
  request:  POST /bookings/B1/extend as owner, then GET /bookings/B1
  expected: ends_at 10:30, second POST 409 EXTEND_LIMIT
  actual:   ends_at 10:00, second POST 200
  cause:    routes/bookings.js:48 returns the extended booking and never saves it
```

`tdd` writes a failing test at the route, adds the `save` and goes green. Had the stored value been
right and the reply still old, with no line to point at, the same note without a cause would go to
`debugging`.

The app is restarted and the whole unchanged list runs again: exit 0, 13 assertions, 6 of 6 cases.

## Gate 8: the record

```text
Verdict: ready
Tool and target: Bruno, api/bruno, Local, http://127.0.0.1:4100, app started from the working tree
Rerun: from api/bruno: npx --no-install bru run "Extend booking" -r --env Local
Cases: 1 and 2 are the slices from tdd, 3 to 6 were added here
  6 planned, 6 run, 6 passed, 0 failed, 0 skipped (first run: 2 and 3 failed)
Can fail: stub run, 6 of 6 failed; setup requests: reset
Failures: 2 and 3 -> tdd (cause: routes/bookings.js:48), fixed, whole list rerun
Questions: none
Not covered: the reminder mail after an extension, because the project does not stub the mailer
Cleanup: process 5120 stopped, port 4100 free, 7 files added in api/bruno/Extend booking
```

## The same change, done badly

The existing collection runs and shows `7 (7 Passed)` with `Tests 0/0` and `Assertions 0/0`. The
report says "API tested, all green". The extension was never saved, and nobody asked.
