# threejs-image-generator

Generate and edit 2D image assets for Three.js games with Google's Gemini image API - concept sheets, image-to-3D inputs, texture and material references, sky and background plates, decals, logos, icons, GUI art, title and menu art, and marketing stills. Also use for direct image editing when the user supplies an image path.

Invoke `$threejs-image-generator` in Codex or `/threejs-image-generator` on slash-command hosts.
The `threejs-skills` router can also select this [guide](GUIDE.md) by task.
Keep its resources beside the guide. Setup registers the whole family together.

```sh
ai-rules setup --host codex --capability threejs-skills --scope project --project-root . --source latest
```

With Andino, return evidence/results to its single task context. Preserve supplied
notices, observe project versions, and get task authorization for paid services.
Update the family through the existing CLI; modified/unmanaged targets are preserved.
