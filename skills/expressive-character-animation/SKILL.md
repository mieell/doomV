---
name: expressive-character-animation
description: Use for DOOMV 3D Shorts to stage gaze, weight transfer, finger closure and emotional reactions.
---

# Expressive Character Animation

## 12 Principles Checklist (Required on Every Key Beat)
1. **Anticipation** before every jump, turn, punch, or reach (4–8 frames).
2. **Squash & Stretch** (subtle on landings/impacts; restrained on realistic humanoids).
3. **Slow In / Slow Out** — Bézier ease curves; zero robotic linear interpolation between key poses.
4. **Arcs** on head turns, hand swings, and throws.
5. **Secondary Action & Overlapping Action** — cape, hair, backpack, head, and arms lag/overshoot by 2–5 frames after torso stops.
6. **Weight Transfer & Grounding** — shift hips over the planted foot; verify sole `z` equals support surface height during contact frames (zero floating, zero sliding).
7. **Timing & Spacing** — fast hits (`2–5 f`), holds (`>= 12 f` for reading), breathing and deterministic blinks (`~1 per 3.9 s`, none inside first `0.6 s` of a cut).
8. **Staging, Appeal & Exaggeration** — silhouettes read instantly without sound; emotional intention shifts on exact spoken trigger words.

## DOOMV performance pass

For DOOMV, replace the generic blink cadence above with blinks motivated by changes of attention. Key an intention and its reversal. Let the pupils arrive before the head, the supporting hip shift before the reach, and the fingers close after contact. Stagger the brow, mouth and breath. Show two actors processing the event at different speeds. Allow a held reaction to finish.

Label support intervals as planted, airborne or skidding under force. Lock the planted sole in world space. During an intentional skid, compress the stance, move the root with the boots, align the scrape with travel and show the catch and replant. Let cloth overshoot and settle. Verify the scene muted, first with a fixed camera and effects off, then through the final camera with the effects visible.
