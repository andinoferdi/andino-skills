# threejs-high-poly-models

Create or integrate highly detailed 3D models with smooth silhouettes, shaped surfaces, believable bevels, and close-up geometry, then prepare suitable runtime LODs and loading. Use when a user requests high polygon counts, ultra-realistic models, detailed architectural assets, or removal of visibly faceted geometry.

Invoke `$threejs-high-poly-models` in Codex or `/threejs-high-poly-models` on slash-command hosts.
The `threejs-skills` router can also select this [guide](GUIDE.md) by task.
Keep its resources beside the guide. Setup registers the whole family together.

```sh
ai-rules setup --host codex --capability threejs-skills --scope project --project-root . --source latest
```

With Andino, return evidence/results to its single task context. Preserve supplied
notices, observe project versions, and get task authorization for paid services.
Update the family through the existing CLI; modified/unmanaged targets are preserved.
