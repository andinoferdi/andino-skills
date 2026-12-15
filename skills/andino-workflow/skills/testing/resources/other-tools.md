# Other tools, and no tool

For `andino-testing` when the project does not use Bruno. The procedure stays the same: case list,
running app, one command, counted checks, each check seen failing. The facts below come from each
tool's documentation, read on 2026-12-15, and were not run here; check the installed version's
`--help`.

| Tool | Run | Count from | A pass that checks nothing |
| :--- | :--- | :--- | :--- |
| Postman with Newman | `newman run <file> -e <environment> --reporters cli,json --reporter-json-export <temp file>` | The JSON summary: assertions, not requests | A request without `pm.test`; `--suppress-exit-code` |
| Hurl | `hurl --test --variable base_url=<address> --report-json <temp folder> <files>` | The asserts per entry in the report | A request without an `HTTP` line; `HTTP *`, which accepts any status |
| Playwright Test | `npx --no-install playwright test <folder> --forbid-only --fail-on-flaky-tests --reporter=json` | `stats`: expected, unexpected, flaky, skipped | `--pass-with-no-tests`; `test.skip`; an `expect` on a locator without `await`; a retry that turns red into green |
| Cypress | The project's own script | The run summary: tests, skipped | `it.skip` and `.only` left in a file |

Hurl ends with 4 for a failed assert and 3 when it cannot connect, so a stopped app does not look
like a failed case.

## A saved browser suite

- Follow the suite's existing helpers, login and selectors. Prefer roles, labels and visible text.
- Wait for the result the user would see, such as the text or the row, not for a fixed time.
- After each action check its effect, and for a refused action also check what must **not** appear.
- When the page has no control for a state, such as a returned item, set it through the API and
  reload. Counts, totals and lists need a case where that state changes.
- Reload the page and look again when the case says that something was saved.
- When the project has Playwright only as a library, write a script that counts its own checks,
  prints one line per case and ends with a non-zero code when one fails.
- A page check passes against the API stub only by accident. Prove it by changing the expected text
  in a copy of the file, and run the copy.

## No API tool

Write one script in the project's own language that uses only its standard library, next to the
other project scripts and outside the unit test folder:

- the cases as a list: number, method, path, account, body, expected status, expected value;
- the base address from an argument or an environment variable, with the local one as default;
- one printed line per case, a last line with planned, run and failed, and a non-zero exit code
  when a case fails or the count is short.

Say in the report that no API tool was found, and ask whether the team wants one. Do not add one
yourself.
