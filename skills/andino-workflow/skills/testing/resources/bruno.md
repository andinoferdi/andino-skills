# Bruno: run the collection and read what it proves

For `andino-testing` when the project has a `bruno.json` (requests in `.bru` files) or an
`opencollection.yml` (requests in `.yml` files). The commands and results below were observed with
Bruno CLI 4.4.0 on 2026-12-15 on a `.bru` collection; check `bru --version` and `bru run --help`
when the project has another version.

## Run

From the collection root, the folder that holds `bruno.json`:

```sh
npx --no-install bru run "<folder>" -r --env <Name> --reporter-json <temp folder>/report.json
echo "exit $?"
```

- `--no-install` stops `npx` from downloading the CLI. When it is missing, ask before installing.
- `--env <Name>` reads `environments/<Name>.bru`. Look at its base address first.
- Override one value for one run with `--env-var name=value`, for example a port. Pass a secret
  through the environment the project already uses, not on the command line.
- The JSON report holds request and reply headers and bodies, tokens included. Write it outside the
  repository and delete it, or add `--reporter-skip-all-headers` and `--reporter-skip-body`.
- Do not pipe the run into `tail` or `head` when you need the exit code: you would read theirs.

| Exit code | Meaning |
| :--- | :--- |
| 0 | No check failed. It does not say that a check ran. |
| 1 | A check, a script or a request failed. |
| 4 | Started outside a collection root. |
| 6 | The environment does not exist. |

## Write a request with its checks

One file per case, in the folder of the feature. The file name starts with the case number, such
as `03 renewed due date is saved`; setup files start with `Setup`. Copy the headers and the way of
logging in from an existing request of the same project.

```bru
meta {
  name: 03 renewed due date is saved
  type: http
  seq: 3
}

get {
  url: {{base_url}}/loans/L1
  body: none
  auth: bearer
}

auth:bearer {
  token: {{manager_token}}
}

assert {
  res.status: eq 200
  res.body.due_on: eq 2030-01-08
}
```

Use a `tests` block when one line per value is not enough:

```bru
tests {
  test("the loan of another owner is not found", function () {
    expect(res.getStatus()).to.equal(404);
    expect(res.getBody().error.code).to.equal("NOT_FOUND");
  });
}
```

`seq` sets the order inside a folder. Start the folder with the project's reset or with a request
that creates the record, and keep its id with `bru.setVar("loanId", res.getBody().id)`.

## Count the checks

`report.json` is a list with one entry per iteration. In `[0].summary`:

- `totalRequests` and `skippedRequests`;
- `totalAssertions` (lines in `assert` blocks) and `totalTests` (calls to `test`).

Compare them with the case list. A row whose request has an empty `assertionResults` and an empty
`testResults` in `[0].results` was sent, not checked.

## Passes that check nothing

Each of these ended with exit code 0 and `PASS` while the app was wrong or was never asked:

| Cause | How to see it | What to do |
| :--- | :--- | :--- |
| A request with no check, even when the reply is 500 | 0 assertions, 0 tests | Add the case's values |
| A disabled line, `~res.status: eq 200` | Fewer assertions than lines | Remove the `~` |
| A check inside an `if` that was not entered | The test counts as passed | Check the condition itself, without an `if` |
| A promise that nobody waits for | The test counts as passed | `async` function and `await` |
| `bru.runner.skipRequest()` | `skippedRequests` above 0 | Run it, or report it as skipped |
| `--tests-only` that matches nothing | `totalRequests` is 0 | Run the folder without the filter |

A script that stops with an error exits with 1, but the tests after the error are never counted.
Fix the script before you read the totals.

## Prove the checks can fail

Start a stub that answers every request with `200` and `{}` on a free port, run the same folder
against it, then stop the stub by its process id. Change into the collection root with a `cd` on a
line of its own first: in `cd ... && node ... &` the saved id belongs to the shell, and the stub
keeps running.

```sh
node -e "require('node:http').createServer((q,r)=>{r.setHeader('content-type','application/json');r.end('{}')}).listen(18999,'127.0.0.1')" &
STUB=$!
npx --no-install bru run "<folder>" -r --env <Name> --env-var base_url=http://127.0.0.1:18999 --reporter-json <temp folder>/stub.json
kill $STUB
```

Check afterwards that nothing listens on that port any more.

Use the collection's own variable name in place of `base_url`. Every case must fail here. A request
that still passes is either setup, such as a data reset, or a check with no value in it. Read the
names from the report, not only the total: one empty check hides easily among many.
