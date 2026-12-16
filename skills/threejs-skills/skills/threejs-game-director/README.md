# threejs-game-director

Entrypoint for building, upgrading, and finishing Three.js browser games. Routes work across the sibling threejs-* skills for gameplay, graphics, UI, 3D/image/audio asset generation, debugging, and release. Use for any request to build, upgrade, polish, or ship a Three.js game as a whole, at any scope from a small arcade prototype to a finished release. Also carries playbooks for isometric action RPGs, hybrid asset pipelines and mobile web games.

Invoke `$threejs-game-director` in Codex or `/threejs-game-director` on slash-command hosts.
The `threejs-skills` router can also select this [guide](GUIDE.md) by task.
Keep its resources beside the guide. Setup registers the whole family together.

```sh
ai-rules setup --host codex --capability threejs-skills --scope project --project-root . --source latest
```

With Andino, return evidence/results to its single task context. Preserve supplied
notices, observe project versions, and get task authorization for paid services.
Update the family through the existing CLI; modified/unmanaged targets are preserved.
