<!-- docs/ARCHITECTURE.md. What the folder tree does not show: ownership and allowed calls. -->
# Architecture

<The main parts and how they fit together, in two or three sentences.>

## Modules

| Module | Owns | May call | Must not call |
| --- | --- | --- | --- |
| `<path>` | <the data or behavior only it may change> | `<path>` | `<path>`, because <reason> |

Boundaries are enforced by: `<lint rule, test or build rule>`, or review.

## One request from start to end

1. <Entry point> receives <input>.
2. <Module> <does what>.
3. <Where the result is stored or returned.>

## Data and outside services

| Store or service | Used for | When it is down |
| --- | --- | --- |
| <name> | <purpose> | <what the system does> |
