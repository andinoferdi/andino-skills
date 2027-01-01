---
name: threejs-skills
description: Use for Three.js, WebGL or WebGPU 3D work - photoreal or stylized scenes, open ocean and water, sky and sunlight, scanned textures and models, materials, shaders, lighting, animation, geometry, interaction, games, combat skill effects, characters and enemies, interactive product objects and particle effects - or when a bundled threejs-* or nixie-fx-* method is named. Excludes ordinary 2D frontend work and general task orchestration.
---

# Three.js Skills

Use `$threejs-skills` in Codex or `/threejs-skills` on slash-command hosts
to select methods by task. Setup also registers each specialist directly.
For example, `$threejs-3d-generator` and `/threejs-3d-generator` lead to the
same guide as `threejs-skills, specifically threejs-3d-generator`.
Honor named methods. A direct invocation needs no second router invocation.

## When to use

- A 3D scene, canvas or game built with Three.js on WebGL or WebGPU, including
  making it look realistic, premium or less basic.
- A request to use a specific specialist, including Blender asset work for 3D scenes. A quoted name in unrelated copy does not count.
- Not for 2D DOM or CSS work and charts. For a failure of unknown cause, find the
  cause with the host's debugging method first, then load the method the evidence
  points to.

## Ownership

When Andino Workflow is active it owns the lifecycle, the single plan, checkpoints,
handoff and DONE. This skill supplies method selection and domain methods inside
that task. Focus owns communication; Search First owns solution and API research.
Without Andino use the host's normal task context. Paid services, credentials,
downloads, package installs, external writes and publication still need the task's
authorization. Rendering and performance claims need observed evidence.

## Select methods

1. Decide the target before any visual work. **Stylized** means code-made forms with
   procedural or painted materials. **Photoreal** means captured data: CC0 scanned
   textures and models and an HDR or physically based sky. If the request does not
   settle it, ask one question and state the consequence: code-only work tops out at
   stylized, photoreal needs captured assets. Record the answer.
2. Note the project's renderer (`WebGLRenderer` or `WebGPURenderer`). A method
   marked WebGPU needs WebGPU; on a WebGL project take the WebGL method in its row.
3. Choose only the matching methods in each row, then add single methods for the
   remaining needs from [the method index](references/specialists.md). Load methods
   when their stage starts, not all at once.

| Outcome | Load | Renderer |
| --- | --- | --- |
| Photoreal environment, "make it realistic", reference matching, look upgrade | `threejs-realism-director` first; it names each stage's methods | any |
| Open sea with a horizon, boats, wakes, creeks, shallow lagoons around land | `threejs-open-ocean` | WebGL module |
| FFT ocean cascades, coastal breakers, beach swash, wet sand | `threejs-spectral-ocean` | WebGPU/TSL |
| Harbour or canal water, reflections of quays, rain rings | `threejs-harbour-water` | WebGL |
| Pools, bounded shallow water, caustics, object ripples | `threejs-water-optics` | any |
| Underwater light shafts and caustics | `threejs-underwater-light` | WebGL |
| Sky, horizon, sun disc, environment lighting | `threejs-sky-background`; planetary scattering: `threejs-atmosphere-aerial-perspective` | any |
| Sun shafts through foliage or roofs | `threejs-sky-rays` | any |
| Volumetric clouds and cloud shadows | `threejs-volumetric-clouds` | any |
| Scanned or high-resolution PBR textures | `threejs-hires-textures` | any |
| Detailed hero models and LODs | `threejs-high-poly-models`; code-built hard surfaces: `threejs-procedural-geometry` | any |
| Wood, metal, cloth or paper that holds up close | `threejs-crafted-materials` | WebGL |
| Terrain fields, vegetation, buildings from code | `threejs-procedural-fields`, `threejs-procedural-vegetation`, `threejs-procedural-architecture`; human-scale modular streets: `threejs-procedural-architecture` (`references/modular-buildings.md`); fern and moss studies: `threejs-procedural-vegetation` (`references/forest-floor-specimen.md`) | see guide |
| Walkable painterly-real environment | `threejs-painterly-realism` | any |
| Light an interior and score the frame | `threejs-lighting-scorecard`; desk workspace with blinds and daylight presets: its `references/workspace-lighting.md` | WebGL |
| Sharp output on HiDPI screens | `threejs-retina-resolution` | any |
| Tone mapping, exposure, bloom, AO, pass order | `threejs-exposure-color-grading`, `threejs-bloom`, `threejs-screen-space-ambient-occlusion`, `threejs-image-pipeline` | see guide |
| Shadows over large worlds | `threejs-shadow-systems` | see guide |
| Seasonal states and falling leaves | `threejs-four-seasons` | any |
| Birds and butterflies that perch, fly and land | `threejs-small-wildlife` | WebGL |
| Scan pulses, point-cloud reveals, construction sequences | `threejs-scan-reveals` | WebGL |
| Interactive product objects: hover-lit feature cards, click-to-inspect, hover dissolve, 3D control icons | `threejs-interactive-objects` | WebGL |
| Guided virtual tours and floor-plan navigation | `threejs-virtual-tour` | any |
| Camera rigs and framing; game cameras, photographic lenses and focus, scroll-driven chapter cameras | `threejs-camera-direction` (`references/game-camera-controls.md`, `references/camera-lenses.md`, `references/chapter-cameras.md`) | any |
| Pointer-lit 2D paintings, sprites or cards | `threejs-relit-paintings` | WebGL |
| Topographic contours and relief timelines | `threejs-interactive-topography` | Canvas 2D, no Three.js |
| A whole browser game | `threejs-game-director` | any |
| Isometric action RPG, hybrid asset pipeline, mobile web game | `threejs-game-director` (`references/isometric-arpg.md`, `references/hybrid-assets.md`, `references/mobile-games.md`) | any |
| Levels, encounters, action-combat timing, inventory and loot | `threejs-gameplay-systems` (`references/level-authoring.md`, `references/encounters.md`, `references/action-combat.md`, `references/inventory.md`) | any |
| Combat skill effects, one module per element | fire and smoke `threejs-fire-smoke-vfx`; ice and frost `threejs-ice-frost-vfx`; lightning and energy `threejs-lightning-energy-vfx`; water and crystal `threejs-water-crystal-vfx` | WebGL module |
| Readable gameplay VFX: telegraphs, impacts, status effects | `threejs-procedural-vfx` (`references/game-vfx.md`) | any |
| Combat animation: strikes, casts, move sets, arm and hand limits | `threejs-combat-animation` | any |
| Score combat skills out of 10 and polish the weakest | `threejs-combat-skill-polish` | any |
| Enemy archetypes, rigged monsters, enemy AI | `threejs-enemy-systems` | any |
| Rigged characters and monsters, asset manifests, catalog review pairs | `threejs-rigged-game-assets` | any |
| Realistic character model from a description or reference | `threejs-character-model` | any |
| Character selection screen with a 3D cast | `threejs-character-selector` | any |
| Photoreal walkable game interiors | `threejs-game-interiors` | any |
| Browser map editor, in-game changelog | `threejs-game-map-editor`, `threejs-game-changelog` | any |
| Game audio feedback design | `threejs-audio-generator` (`references/audio-feedback.md`) | any |
| Rain on a lens or windshield | `threejs-temporal-surfaces` (`references/lens-raindrops.md`) | WebGL |
| Testing and shipping playable games | `threejs-qa-release` (`references/playable-testing.md`, `references/ship-web-games.md`) | any |
| Game frame time and budgets | `threejs-debug-profiler` (`references/game-optimization.md`) | any |
| Premium graphics pass on a game | `threejs-aaa-graphics-builder` | any |
| NixieFX particle effects | `nixie-fx-authoring`, `nixie-fx-runtime` | any |
| Tripo assets and reference images | `threejs-3d-generator`, `threejs-image-generator` | see guide |
| From character concept to a rigged GLB | `threejs-character-turnaround-sheet`, `threejs-image-to-3d-character`, `threejs-image-to-rigged-character` | see guide |
| Modular actors, fitted armor and secondary cloth motion | `threejs-rig-modular-characters`, `threejs-simulate-character-cloth` | see guide |
| Ashwyrm assembly and motion retargeting | `threejs-build-ashwyrm-character`, `threejs-animate-ashwyrm-moves` | see guide |
| Portrait composition and depth-aware tree backgrounds | `threejs-stage-3d-portraits`, `threejs-light-shallow-focus-groves` | see guide |
| Camera-projected layers and lighting in Blender | `threejs-project-depth-mapped-layers`, `threejs-relight-layers-in-blender` | Blender |
| Ink floorplan intro, chapter tour or continuous scroll world | `threejs-floorplan-intro`, `threejs-scroll-3d-scene-tour`, `threejs-scroll-worlds` | see guide |
| Explorable cyberpunk rooms, interactive signs and clue puzzles | `threejs-build-a-cyberpunk-room`, `threejs-animate-a-station-sign`, `threejs-design-an-environmental-mystery` | see guide |
| Readable books, inspectable cartridges and retro consoles | `threejs-build-readable-3d-books`, `threejs-inspect-game-cartridges`, `threejs-model-retro-consoles` | see guide |
| Endless rides, fisheye zoom and atmospheric motion | `threejs-endless-riding-parallax`, `threejs-scroll-fisheye-dolly-zoom`, `threejs-ride-particles-and-clouds` | see guide |
| Procedural vehicles and paint or wheel previews | `threejs-model-procedural-3d-cars`, `threejs-build-custom-car-garages` | see guide |
| Driveable towns and coastal districts | `threejs-build-japanese-driving-towns`, `threejs-build-retrofuturistic-3d-worlds` | see guide |
| Buildings, construction upgrades and landscape texture transitions | `threejs-site-3d-game-structures`, `threejs-animate-3d-construction`, `threejs-texture-3d-game-landscapes` | see guide |
| First-person play, elemental spells and visibility masks | `threejs-build-first-person-spellblade`, `threejs-build-elemental-spells`, `threejs-implement-fog-of-war` | see guide |
| Compass maps, glass HUDs and synchronized foley | `threejs-build-wayfinder-hud`, `threejs-design-glass-game-hud`, `threejs-author-game-foley` | see guide |
| Fishing, farming and cooking systems | `threejs-build-game-fishing`, `threejs-build-game-farming`, `threejs-build-game-cooking` | see guide |
| Procedural film direction, transitions and set lighting | `threejs-direct-procedural-short-films`, `threejs-design-motion-for-shot-transitions`, `threejs-light-photorealistic-sets` | see guide |
| First-person film camera, hands and eyewear | `threejs-block-first-person-camera-motion`, `threejs-animate-human-and-robot-hands`, `threejs-render-eyewear-and-lens-distortion` | see guide |
| Spatial AR, surface dot grids and mesh-to-UI scans | `threejs-design-spatial-ar-readouts`, `threejs-project-surface-dot-grids`, `threejs-project-scan-ui` | see guide |
| Wireframe reveals and scroll-scrubbed topology | `threejs-build-wireframe-scan-reveal`, `threejs-scroll-mesh-survey` | see guide |
| Chrome lettering, paper folds and wax seals | `threejs-animate-chrome-wordmarks`, `threejs-fold-origami-lettering`, `threejs-sculpt-wax-seals` | see guide |
| Rain glass, ink refraction and depth-warped photo grids | `threejs-refract-rain-glass`, `threejs-black-liquid-glass`, `threejs-create-photo-grid-ripples` | see guide |
| Three.js hero setup, orbit and lighting | `threejs-web-starter`, `threejs-add-mouse-driven-orbit`, `threejs-light-backgrounds` | see guide |
| WebGL direction, grids and floating product meshes | `threejs-webgl-landing-steering`, `threejs-background-grid-webgl`, `threejs-webgl-3d-object` | see guide |
| Data globes, lightweight markers and orbital particles | `threejs-globe-gl`, `threejs-cobejs`, `threejs-globe-particles` | see guide |
| Landscape backdrops, parametric towers and Vanta effects | `threejs-landscape`, `threejs-towers`, `threejs-vantajs` | see guide |
| Weather and depth-aware snowfall | `threejs-weather`, `threejs-render-depth-snow` | see guide |
| Scored realism iterations with independent comparisons | `threejs-realism-with-dream-loop` | see guide |
| Native SwiftUI scene host | `threejs-mac-app` | see guide |
| One API topic: scene setup, shaders, lighting, materials, geometry, textures, loaders, animation, interaction, post-processing | the matching guide (`threejs-fundamentals`, `threejs-shaders`, `threejs-lighting`, `threejs-materials`, `threejs-geometry`, `threejs-textures`, `threejs-loaders`, `threejs-animation`, `threejs-interaction`, `threejs-postprocessing`) | API reference, not a look recipe |

4. Read each selected GUIDE.md in full before writing code, then open the modules,
   examples and references it names for the current stage. When a method ships a
   working module, such as `skills/threejs-open-ocean/assets/ocean.mjs`, adapt that
   module instead of re-implementing its technique.

## Selection record

Before the first code change, and again whenever the stage changes, write this
block in your notes or reply:

```text
Three.js selection
Target: stylized | photoreal (confirmed by user | stated in request | assumed: <reason>)
Renderer: WebGL | WebGPU | Blender | other (name it)
Stage: <current stage>
Selected: <method-id> - read skills/<method-id>/GUIDE.md; opened <module or reference paths>
Not needed: <nearby method-id> - <one-line reason>
```

List a method under Selected only after its guide was read in full and its
technique or module is being applied. Loading a guide is ACTIVE; USED needs that
application. Unselected methods are NOT_NEEDED.

## Load the right reference

- [Method index](references/specialists.md): every method with its selection
  description.
- Resolve paths relative to this installed folder and read them through the host's
  authorized file tools after invoking this skill. The router also works on a manual
  copy without native shortcuts. A missing or restricted resource is UNAVAILABLE: say
  so and use an honest fallback, never an alternate denied copy.

## Output contract

Return the selection record for each stage, the files changed, fixed-frame
screenshots or other observed evidence for visual claims, draw calls, triangles and
frame time on named hardware for performance claims, and what still looks wrong.
Static review does not verify rendering. Finish on a rendered frame inspected for
black, NaN or clipped pixels; edits that were never re-rendered do not count.

## Provenance

Every source and license notice is in [`references/license.md`](references/license.md). When you
copy an asset or example folder into a project, copy the section that names it along with the
files. See the [family README](README.md).
