---
name: cinematic-camera-director
description: >-
  Designs story-motivated 3D cameras, 24-70mm lens grammar, first-person POV rigs,
  continuous Shorts beat moves, smooth transitions, and spatial continuity in Blender and Three.js.
---

# Cinematic Camera Director

## Two Distinct Camera Grammars
- **Vertical Shorts (`9:16`):** Continuous beat-driven moves (~50-60 beats/min), symmetric ease (~19 frames starting ~6 frames before keyword), gentle `3%/s` drift between beats so energy stays alive, faces placed in upper 30-45% height so captions at 70% never overlap. Transitions via dolly/pass-by/whip/portal push-through rather than dead hard cuts.
- **Long-Form (`16:9`):** Calm cinema holds (`3-6 s` per framing, inserts `>= 2 s`), classic coverage (establishing wide -> medium -> close-up -> reverse), locked 180-deg line, subtle eased push on ~1 in 3 holds (`6-14%`), zero gratuitous orbits or handheld wobble.

## DOOMV illustrated transitions

For character stories, use the [illustrated cut examples](../doomv-studio/references/illustrated-performance.md) in place of a fixed beat rate, continuous drift or a required rotation of angles. Follow the actor's attention. Let a quiet camera reveal a tremor, eye movement or interrupted gesture.

- **Identity.** Save the outgoing pupil position, eye width and lid angle in screen space. Cut to the matching eye and change only the reflection first. Hold long enough to recognize the resemblance, then reveal the new context.
- **Movement.** Cut mid-arc to the next phase from a closer angle. Preserve hand ownership, gaze, axis and apparent direction. Keep the moment of impact visible once.
- **Graphic transition.** Let a real hard shadow, coat seam or doorway edge divide the composition like a panel border. Track its angle and speed into a different physical edge in the new scene. Cut at the alignment. Let the incoming edge uncover the reaction. Avoid a pasted border or decorative flash.
- **Memory.** Save the camera and focus with the original contact pose. Revisit that same frame with the final motion interrupted. Leave air in the frame where contact was expected. A sound that once crossed the cut can disappear here.

Review the last and first frames as a pair and the moving lead-in and exit together. If the framing jumps, compare projected landmarks, motion phase, lens and focus before adding a transition effect.

## Lens Reference (35 mm eq.)
- `20-24 mm`: Monumental scale, cosmic horror, tight FPS POV (`1.65-1.75 m` eye height).
- `28-35 mm`: Street tracking, wide inhabited establishing shots.
- `40-50 mm`: Natural conversations and medium acting beats.
- `70-85 mm`: Emotional close-ups, prop grips, gentle `f/2.8` shallow DoF.
- `100+ mm`: Compressed skyline scale comparisons.

## Anti-Flat-Staging Rule (Mandatory for Every Sequence)
Never stage two consecutive straight-on, eye-level, dead-center medium shots. Rotate intentionally through:
1. **Low-Angle Hero (`20-26 mm`)** — lens near ground looking steeply upward past a foreground prop to convey dominance and scale.
2. **Over-the-Shoulder + Rack Focus (`45-55 mm`)** — foreground silhouette soft out of focus, shifting sharp focus onto the threat/subject behind.
3. **Foreground Pass-By Wipe / Parallax Sweep (`28-35 mm`)** — glide closely behind a pillar, doorway, lantern, or shoulder to hide transitions naturally.
4. **Dynamic Orbit + Subtle Dutch Roll (`30-35 mm`, `±2-4°`)** — circle power activations, standoffs, or reveals while background architecture visibly parallaxes.
5. **High Crane / Bird's-Eye Reveal (`24-28 mm`)** — rise smoothly to expose full geography, crowd scale, or isolation.
6. **Extreme Close-Up Push (`70-85 mm`)** — tight on glowing eyes, trembling fingers, or a decisive prop contact.

## Hard Bans
- Never clip camera through geometry, ceilings, or set edges (check mid-move frames, not just keyframes).
- Never use random zooms, constant orbiting around frozen characters, or decorative camera shake.
