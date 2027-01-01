---
name: visual-effects-director
description: Use for DOOMV 3D Shorts to time impacts and trails or fix glow obscuring the action.
---

# Visual Effects Director

## DOOMV force and reflected color

Show the cause in the set before the glow. Establish a recognizable object, the first physical disturbance, a delayed secondary collision and a human reaction. Let a narrow accent reflect off the affected surface and into the observer's eye with correct occlusion. For a clash, compare matching frames with effects disabled and enabled. Keep the core translucent or move its brightest energy to the rim so the hands, pressure, footing and recoil remain visible. Inspect rapid local pulses in context before diagnosing a full-frame fault.

## Core Rules
1. **Reinforce Acting, Never Replace It:** VFX reacts to character motion, impact contact, and lighting cues. Never dump random particles to disguise stiff poses or empty backgrounds.
2. **Restrained Bloom & Emissive Cap:** Keep emissive cores `<= 1.0-1.2` and saturated; bloom strictly on practical cores (lanterns, portal rims, runes, lightning arcs, eyes) so frames never wash into cream haze.
3. **Deterministic Simulation:** Every bolt, spark, mist drift, and portal swirl must be a pure function of `frame` / `t` (seeded pseudo-random). Zero `Math.random()` or unbaked non-deterministic sims.
For a 3 GB GPU, reuse instanced geometry, cache static sets and render one shot at a time.
