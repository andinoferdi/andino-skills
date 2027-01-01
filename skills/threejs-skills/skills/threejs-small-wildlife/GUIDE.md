---
name: threejs-small-wildlife
description: Build and animate small 3D wildlife in Three.js - a bird with a recognizable species silhouette, folding wings, independent head and tail and grounded toes, and a butterfly that banks in flight, settles on a real plant surface with hinged wings and takes off when disturbed. Use for perching, takeoff, flight and landing in wildlife or garden scenes.
---

# Three.js Small Wildlife

Use this method directly or through the threejs-skills router. Resolve paths
from this guide's directory. Respect host restrictions on sibling methods.
Check project versions before using examples. Get authorization for installs,
downloads, paid services, delegation and publication. Keep the existing task
plan and report observed checks separately from untested claims.

## Pick the recipe

Each animal has one reference with the rig, the motion states and the review steps,
plus a runnable study that implements it. Read the one reference for the animal in
view, then open its study before writing code.

| Need | Reference | Runnable example |
| --- | --- | --- |
| Bird: species silhouette, two-tract folding wings, independent head and tail, toes planted on a perch, hop, takeoff, flight and landing, a close-up contact shadow | [references/birds.md](references/birds.md) | `examples/birds/index.html`; reusable rig `examples/birds/assets/wagtail.js`; check `node references/birds/check-perch.cjs` |
| Butterfly: hinged wings mirrored at the thorax, cruise, approach, settle on a real plant surface, take off when disturbed, banking from turn rate | [references/butterfly.md](references/butterfly.md) | `examples/butterfly/index.html` |

## Shared rules

Each example opens from disk: it loads the classic Three.js build stored beside it in
`assets/` (keep its license file next to it). When the project pins another Three.js
version or bundles `three` as a module, import the project's own copy and keep the
technique code. Judge the result at the size and camera distance it will ship at,
with reduced motion on and off.

## Related methods

- Spring-follow motion, analytic timelines and quaternion control:
  `threejs-procedural-animation`.
- The plants they perch on: `threejs-procedural-vegetation`.
