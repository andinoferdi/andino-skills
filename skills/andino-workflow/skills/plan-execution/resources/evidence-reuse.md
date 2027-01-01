# Evidence reuse: resuming a plan with finished tasks

Read this at step 2, before you trust or redo a task marked DONE.

## Procedure

1. List every DONE task with the result, check and commit its entry records.
2. Compare three identities with now: **source** (`git log <task commit>..HEAD -- <its files>` and
   `git status --short -- <its files>` show nothing), **check** (the same command and tests) and
   **environment** (the same runtime and dependencies). Missing fields never match.
3. When all three match and the result was PASS, mark the task `reused` with that match. When one
   differs or is missing, rerun the task's check on the current files: a pass is new evidence. When a
   task's source changed, also rerun the check of every task that consumes it, even when its own check
   passes: a task is `reused` only while every task it depends on is still valid.
4. A check that fails reopens the task and every task that consumes what it produces. Find the commit
   that changed it, fix it against the spec, keep what else that commit did, and say in the record who
   changed what. When the later change looks deliberate and disagrees with the spec, it is a stop: the
   decision belongs to whoever made it.
5. Partial work is attributed, kept and finished. Unrelated verified work stays closed.

Done when every DONE task reads `reused` or `reopened`, each with its reason.

## Operational example (offline)

A toy plan: evidence is reused only while source, check and environment match; a changed producer
reopens its consumers and unrelated evidence stays reusable. It measures the rule, not a model.

```python evolution-example
import json

def reusable_tasks(tasks, prior, current):
    def evidence_matches(task_id):
        old = prior.get(task_id)
        now = current.get(task_id)
        return bool(old and now
                    and old.get("result") == "PASS"
                    and all(isinstance(record.get(key), str) and record[key].strip()
                            for record in (old, now)
                            for key in ("source", "check", "environment"))
                    and old.get("source") == now.get("source")
                    and old.get("check") == now.get("check")
                    and old.get("environment") == now.get("environment"))

    invalid = {
        task["id"] for task in tasks if not evidence_matches(task["id"])
    }
    changed = True
    while changed:
        changed = False
        for task in tasks:
            if task["id"] not in invalid and any(dep in invalid for dep in task["deps"]):
                invalid.add(task["id"])
                changed = True
    return {
        "reusable": sorted(task["id"] for task in tasks if task["id"] not in invalid),
        "rerun": sorted(invalid),
    }

tasks = [
    {"id": "base", "deps": []},
    {"id": "ui", "deps": ["base"]},
    {"id": "docs", "deps": ["base"]},
]
prior = {
    name: {"source": name + "-source", "check": name + "-check",
           "environment": "same", "result": "PASS"}
    for name in ("base", "ui", "docs")
}
current = {
    "base": {"source": "base-source", "check": "base-check", "environment": "same"},
    "ui": {"source": "ui-source", "check": "new-ui-check", "environment": "same"},
    "docs": {"source": "docs-source", "check": "docs-check", "environment": "same"},
}
producer_drift = dict(current)
producer_drift["base"] = {"source": "changed-base", "check": "base-check", "environment": "same"}
result = {
    "local_drift": reusable_tasks(tasks, prior, current),
    "producer_drift": reusable_tasks(tasks, prior, producer_drift),
}
print(json.dumps(result, sort_keys=True))
```

Expected output:

```json
{"local_drift": {"rerun": ["ui"], "reusable": ["base", "docs"]}, "producer_drift": {"rerun": ["base", "docs", "ui"], "reusable": []}}
```
