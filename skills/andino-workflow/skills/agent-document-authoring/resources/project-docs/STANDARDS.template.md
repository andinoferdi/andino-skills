<!-- docs/STANDARDS.md. The code rules moved out of AGENTS.md. Keep only topics this project has
rules for; a rule for one feature belongs in docs/<feature>/README.md. -->
# Code standards

The rules that must never break are in `AGENTS.md`. This file says how to apply them and holds the
other code rules; it does not repeat them.

<!-- Only when the organisation has its own standard. -->
<Organisation standard>: `<path or link>`. This file adds to it and lists the exceptions.

## What checks these rules

| Check | Command | Rules it covers |
| --- | --- | --- |
| <Lint rule, test or build step that exists today> | `<command>` | <topics or rules> |

A rule that no check above covers is caught only in review, which makes it a candidate for a lint
or a test.

## <Topic>

<!-- Topics to look for: structure and naming, errors, data access, money, time and units,
repeated or simultaneous requests, input and permissions, secrets, compatibility with existing
callers and data, interface and accessibility, tests. -->

- <The target behavior, specific enough to say yes or no about a diff>, because <what went or would
  go wrong>.

<!-- Only for a rule people misread. -->
Example: <good version> instead of <bad version>.

## Exceptions

- `<path>`: <which rule it breaks>, because <reason>. Ends when <event>.
