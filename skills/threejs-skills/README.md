# Three.js Skills

**Call any of 149 Three.js and NixieFX specialists directly, or let one router choose.**

Setup installs the guides and examples once. Each specialist has its own name
and opens just the guide for that task.

## Try it

```text
$threejs-3d-generator plan a GLB of a desk lamp without submitting a job    Codex
/threejs-floorplan-intro fold the ink plan into the live room              Claude Code
/threejs-skills make this island scene photoreal                           Claude Code, OpenCode, Antigravity
$threejs-skills optimize skeletal animation blending for character models  Codex
```

Before any visual work the agent settles the target, stylized (made in code) or photoreal (captured
assets), because code alone tops out at stylized. It then names the renderer, the methods it read in
full and the nearby ones it left out, so you can see which guides shaped the result. You can also
name a method yourself: `/threejs-skills write an underwater caustics shader with threejs-shaders`.

## What's inside

| Area | Methods (examples) | What they handle |
|---|---|---|
| Characters | `threejs-rig-modular-characters`, `threejs-simulate-character-cloth`, `threejs-animate-ashwyrm-moves` | Blender rigs, cloth collisions and motion audits |
| Scene tours | `threejs-floorplan-intro`, `threejs-scroll-3d-scene-tour`, `threejs-scroll-worlds` | Architectural reveals, chapter transitions and scroll cameras |
| Film | `threejs-direct-procedural-short-films`, `threejs-light-photorealistic-sets` | Shot blocking, transitions and set lighting |
| Realism | `threejs-realism-director`, `threejs-open-ocean`, `threejs-sky-background`, `threejs-hires-textures`, `threejs-crafted-materials` | The stylized-or-photoreal call, CC0 scanned assets, open-sea water, skies, close-up materials |
| Shaders and effects | `threejs-shaders`, `threejs-postprocessing`, `threejs-procedural-vfx`, `nixie-fx-authoring` | GLSL/WGSL shaders, post-processing chains, real-time and NixieFX particle effects |
| Light and image | `threejs-lighting`, `threejs-shadow-systems`, `threejs-exposure-color-grading`, `threejs-image-pipeline` | Light types and IBL, stable shadows, exposure, tone mapping |
| Geometry and worlds | `threejs-geometry`, `threejs-procedural-geometry`, `threejs-procedural-vegetation`, `threejs-high-poly-models` | BufferGeometry, procedural meshes, plants, detailed models and LODs |
| Animation and camera | `threejs-animation`, `threejs-procedural-animation`, `threejs-camera-direction` | Keyframe and skeletal animation, procedural motion, camera rigs |
| Games | `threejs-game-director`, `threejs-gameplay-systems`, `threejs-enemy-systems`, `threejs-character-model`, `threejs-qa-release` | Building, testing and shipping browser games, with enemies, characters and release checks |
| Combat effects | `threejs-fire-smoke-vfx`, `threejs-ice-frost-vfx`, `threejs-lightning-energy-vfx`, `threejs-combat-animation` | Elemental skill effects with working modules, combat animation standards |
| Interactive scenes | `threejs-interactive-objects`, `threejs-virtual-tour`, `threejs-four-seasons`, `threejs-relit-paintings` | Product objects, tours, seasonal states, relit paintings |

All 149 methods, with when to use each, are in the [specialist index](references/specialists.md).

## When to use it

| Use it for | Skip it for |
|---|---|
| WebGL or WebGPU scenes, models and canvases | Ordinary 2D pages, HTML and CSS |
| Custom shaders and visual effects | Routine React or Tailwind component styling |
| GLTF loading, rigging and 3D asset optimization | Full-stack architecture with no 3D surface |
| Browser games, interactive physics and cameras | Backend services or simple canvas charts |

## Install

```sh
ai-rules setup --capability threejs-skills --host <host>
```

`<host>` is `claude-code`, `codex`, `opencode`, `antigravity-cli` or `antigravity-ide`. The `threejs`
profile installs it together with Andino Workflow, Focus and Search First
(`ai-rules setup --profile threejs --host <host>`). New to the installer? Start at the
[Quick Start](https://github.com/andinoferdi/andino-skills#quick-start).

After setup, reload your host. Copying only the family folder gives you the router and all guides. Use the updated installer for individual commands.

<details>
<summary>Manual install: copy the folder for router-only use</summary>

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/andinoferdi/andino-skills.git andino-src
git -C andino-src sparse-checkout set skills/threejs-skills
cp -r andino-src/skills/threejs-skills "<skills-dir>/threejs-skills"
```

| Host | Global skills folder | Project skills folder |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.agents/skills/` |
| Antigravity CLI | `~/.gemini/antigravity-cli/skills/` | `.agents/skills/` |
| Antigravity IDE | `~/.gemini/config/skills/` | `.agents/skills/` |

On Windows, keep the clone path short or run `git config --global core.longpaths true` first: some
example files sit deep inside this folder.

</details>

## Works with

- **andino-workflow**: the workflow keeps the plan, the checkpoints and the final checks; Three.js
  Skills supplies the 3D method inside each task.
- **design-taste-frontend** and **impeccable** (installed separately): they own art direction and
  page layout around the scene.

## Files and license

<details>
<summary>What's in the folder</summary>

- [`SKILL.md`](SKILL.md): when the family applies, the target decision and how a method gets selected.
- [`references/specialists.md`](references/specialists.md): index and triggers for all 149 methods.
- `skills/<method-id>/`: the 149 method guides, each with its own `README.md` and `GUIDE.md`.
- The verification inventory with file hashes lives in the repository, not in the installed folder:
  [`threejs_inventory.json`](https://github.com/andinoferdi/andino-skills/blob/main/src/ai_rules/verification/data/threejs_inventory.json).

</details>

MIT, see [`references/license.md`](references/license.md). That file also holds every
third-party notice (MIT, CC0 and GPL) with the files each one covers; copy the matching section
along with any asset you copy. The [MengTo collection](https://github.com/MengTo/Skills/tree/0d4beb614874d973328f16e54c0aab50e0e8f55b/agent-skills)
contributes to 113 guides under MIT.
