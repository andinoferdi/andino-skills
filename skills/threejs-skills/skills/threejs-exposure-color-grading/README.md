# threejs-exposure-color-grading

Build a measured exposure and grading path in Three.js. Use for a 64x36 encoded luminance meter, asynchronous readback, weighted log-average exposure, asymmetric adaptation, single tone-map ownership, and a generated 32-cube post-tone-map LUT.

Invoke `$threejs-exposure-color-grading` in Codex or `/threejs-exposure-color-grading` on slash-command hosts.
The `threejs-skills` router can also select this [guide](GUIDE.md) by task.
Keep its resources beside the guide. Setup registers the whole family together.

```sh
ai-rules setup --host codex --capability threejs-skills --scope project --project-root . --source latest
```

With Andino, return evidence/results to its single task context. Preserve supplied
notices, observe project versions, and get task authorization for paid services.
Update the family through the existing CLI; modified/unmanaged targets are preserved.
