---
name: threejs-debug-profiler
description: Debug and profile Three.js browser games - blank canvases, render and runtime bugs, asset and audio loading, animation, resize, mobile input, plus performance profiling of draw calls, triangles, textures, memory, shader and post-processing cost, and bundle size. Also covers optimizing games without gameplay regressions, adaptive quality and mobile budgets.
---

# Three.js Debug Profiler

Use this method directly or through the threejs-skills router. Resolve paths
from this guide's directory. Respect host restrictions on sibling methods.
Check project versions before using examples. Get authorization for installs,
downloads, paid services, delegation and publication. Keep the existing task
plan and report observed checks separately from untested claims.

Find root causes and optimize measured bottlenecks without breaking playability.

Follow the changed behavior's scope. Reuse the lead's existing reproduction and evidence; verify the affected path after a fix. A passing focused check only needs broader testing when shared behavior changed or an unresolved risk warrants it. Return measurements and defects to the lead for the consolidated verification pass.

## Reference

`references/debug-playbook.md` — ordered triage for blank canvas, asset and audio loading, loop/animation/physics, input and mobile, the profiling sequence, and the `__THREE_GAME_DIAGNOSTICS__` shape. Read it when debugging or profiling anything non-obvious.

## Debug

Reproduce first, with the same command and URL the user had, and read the console, page, and network errors. Find the module that owns the failure (renderer, loop, camera, scene, assets, audio, input, physics, UI, or base path), fix the root cause there, and retest the exact broken path. The playbook's triage order covers the common causes, such as more than one active loop, a canvas whose display size doesn't match its drawing buffer, and wrong delta units.

## Profile

Profile the production preview when user-facing performance matters. Baseline one fixed scenario, classify the bottleneck (CPU, GPU draw, fragment, vertex, memory, or network), change one thing, and re-measure the same scenario, confirming visuals and playability held. The playbook lists the metrics to baseline and the optimizations in order of payoff.

## Report

Lead with the root cause or the measured bottleneck. Then files changed, baseline and post metrics, commands, screenshots, the broken path retested, and residual risks.

## Recipes adapted from MengTo/Skills

Read the one reference for the need in view; each keeps its source's rules, checks
and runnable example. Notices: `references/license.md` in the threejs-skills family folder.

| Need | Reference | Runnable example |
| --- | --- | --- |
| Game optimization without gameplay regressions: frame-time drops, CPU and GPU pressure, draw calls, texture and geometry budgets, adaptive quality, mobile | [references/game-optimization.md](references/game-optimization.md) | — |
