<!-- docs/agents/issue-tracker.md. Names of credentials only, never their values. -->
# Issue tracker: <Plane, GitHub Issues, Linear, Jira or a local folder>

- Project: <name, identifier and address>
- Access: <CLI, API or MCP server>, with the credential in `<ENVIRONMENT_VARIABLE>`
- Maintainers: <who decides on tickets>
- Rejected requests: <where they are recorded>

## Reading and writing

| Action | How | Needs approval |
| --- | --- | --- |
| Read a ticket and its comments | `<command or route>` | No |
| Create | `<command or route>` | <Yes or No> |
| Comment | `<command or route>` | <Yes or No> |
| Change state or label | `<command or route>` | <Yes or No> |
| Close | `<command or route>` | <Yes or No> |

## Conventions

- Title and numbering: <pattern>
- Parent and child tickets: <how they are linked>
- Blocking tickets: <how they are recorded>
- Branch and commit names: <pattern with the ticket identifier>
- First line of text written by AI: <the required line, or none>

## State flow

<State when work starts> → <state when implementation is done> → <state that only people set>.

## Gotchas

- <Behavior of this tracker that surprises, and what to do.>
