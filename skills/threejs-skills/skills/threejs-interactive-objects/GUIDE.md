---
name: threejs-interactive-objects
description: Build interactive 3D objects for product pages and interfaces in Three.js - lit feature-grid objects that turn on hover, a hover lean with a click-to-inspect view you can turn and dolly, surfaces that break into grains around the pointer and reassemble, and detailed miniature control icons in a reusable atlas. Use for product instruments, hero sculptures, specimen viewers, feature cards and small interface controls.
---

# Three.js Interactive Objects

Use this method directly or through the threejs-skills router. Resolve paths
from this guide's directory. Respect host restrictions on sibling methods.
Check project versions before using examples. Get authorization for installs,
downloads, paid services, delegation and publication. Keep the existing task
plan and report observed checks separately from untested claims.

## Pick the recipe

Each interaction has one reference with the mechanism, the constants that shipped and
the review steps, plus a runnable page that implements it. Read the one reference for
the interaction in view, then open its page before writing code.

| Need | Reference | Runnable example |
| --- | --- | --- |
| Feature grid: a lit 3D object per HTML card that turns on hover and eases back to its composed pose | [references/feature-objects.md](references/feature-objects.md) | `examples/feature-objects/index.html` |
| Orbit and inspect: hover leans the camera around one object, click lifts it into the hand to turn, coast and dolly, Esc puts it back | [references/orbit-inspect.md](references/orbit-inspect.md) | `examples/orbit-inspect/demo.html` |
| Hover dissolve: the surface breaks into grains around the actual pointer hit and reassembles when the pointer leaves | [references/hover-dissolve.md](references/hover-dissolve.md) | `examples/hover-dissolve/index.html` |
| Control icons: detailed miniature objects with physically based materials, lit for small interface controls, delivered as a high-density atlas | [references/control-icons.md](references/control-icons.md) | `examples/control-icons/index.html` |

## Shared rules

Each example opens from disk: it loads the classic Three.js build stored beside it in
`assets/` (keep its license file next to it). When the project pins another Three.js
version or bundles `three` as a module, import the project's own copy and keep the
technique code. Judge the result at the size and camera distance it will ship at,
with reduced motion on and off.

## Related methods

- Raycasting, pointer and touch input, camera controls: `threejs-interaction`.
- Camera rigs and handoffs for a whole scene: `threejs-camera-direction`.
- Close-up wood, metal, cloth and paper: `threejs-crafted-materials`.
