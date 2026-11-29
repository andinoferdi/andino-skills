# Three.js Skills

**77 Three.js methods behind one skill, loaded only when the scene needs them.**

Left alone, an agent often ships flat lighting, plastic-looking materials and a camera that jitters.
Three.js Skills gives it the method for the job at hand, from open-ocean water and scanned textures to combat
effects and game release checks, without adding 77 skills to its prompt.

## Try it

```text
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
| Realism | `threejs-realism-director`, `threejs-open-ocean`, `threejs-sky-background`, `threejs-hires-textures`, `threejs-crafted-materials` | The stylized-or-photoreal call, CC0 scanned assets, open-sea water, skies, close-up materials |
| Shaders and effects | `threejs-shaders`, `threejs-postprocessing`, `threejs-procedural-vfx`, `nixie-fx-authoring` | GLSL/WGSL shaders, post-processing chains, real-time and NixieFX particle effects |
| Light and image | `threejs-lighting`, `threejs-shadow-systems`, `threejs-exposure-color-grading`, `threejs-image-pipeline` | Light types and IBL, stable shadows, exposure, tone mapping |
| Geometry and worlds | `threejs-geometry`, `threejs-procedural-geometry`, `threejs-procedural-vegetation`, `threejs-high-poly-models` | BufferGeometry, procedural meshes, plants, detailed models and LODs |
| Animation and camera | `threejs-animation`, `threejs-procedural-animation`, `threejs-camera-direction` | Keyframe and skeletal animation, procedural motion, camera rigs |
| Games | `threejs-game-director`, `threejs-gameplay-systems`, `threejs-enemy-systems`, `threejs-character-model`, `threejs-qa-release` | Building, testing and shipping browser games, with enemies, characters and release checks |
| Combat effects | `threejs-fire-smoke-vfx`, `threejs-ice-frost-vfx`, `threejs-lightning-energy-vfx`, `threejs-combat-animation` | Elemental skill effects with working modules, combat animation standards |
| Interactive scenes | `threejs-interactive-objects`, `threejs-virtual-tour`, `threejs-four-seasons`, `threejs-relit-paintings` | Product objects, tours, seasonal states, relit paintings |

All 77 methods, with when to use each, are in the [specialist index](references/specialists.md).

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

<details>
<summary>Manual install: copy the folder</summary>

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
- [`references/specialists.md`](references/specialists.md): index and triggers for all 77 methods.
- `skills/<method-id>/`: the 77 method guides, each with its own `README.md` and `GUIDE.md`.
- The verification inventory with file hashes lives in the repository, not in the installed folder:
  [`threejs_inventory.json`](https://github.com/andinoferdi/andino-skills/blob/main/src/ai_rules/verification/data/threejs_inventory.json).

</details>

MIT, see [`references/legal/license.md`](references/legal/license.md). Third-party material keeps its
own license (MIT, CC0 or GPL) in a notice beside each bundled resource. Thirty-one methods are adapted
from [MengTo/Skills](https://github.com/MengTo/Skills) under MIT and ten more carry MengTo recipes as
references; each keeps its notice in its own `references/legal/mengto-skills-license.md`.
