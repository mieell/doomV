---
name: character-rigging
description: Use for DOOMV 3D Shorts to fix sliding feet, flipping elbows, weak facial controls or slipping grips.
---

# Character Rigging

## Required Controls
- **Spine & Pelvis:** Root motion bone + hip/COG bone + chest tilt so weight shifts naturally during walks, leaps, and punches.
- **Limbs (IK/FK):** Upper arm, elbow hinge, forearm, wrist/hand pivot; thigh, knee hinge, shin, ankle/foot pivot. **No detached floating hands or feet.**

- **Facial Controls:** Independent eyes (look-at / direction), eyelids (blink), brows (neutral, angry, worried, raised), and mouth shapes (quoted dialogue lip-sync only — never flap under narration).

## DOOMV face and hand controls

- Build the eye from matching upper and lower arcs with fixed corners. For closure fraction `b`, interpolate both sets of control points from their open position to one curved seam. Clip the eye fill, iris and glint inside the resulting aperture. At `b=1` leave only the ink seam. Use this same path in the face texture and the lid pass. Never cover the eye with a scaled rectangle.
- Drive gaze, upper and lower lid tension, left/right inner and outer brow, cheek raise, jaw and each mouth corner separately. Carry these controls through the actual draw call and texture cache. Verify a moving gaze and asymmetric expression while the head remains still, then repeat on a turn. Inspect open, closing, closed and reopening frames at native size.
- Track each hand, removable layer, held item and contacted surface separately. At a handoff, preserve the item's world transform while changing its parent. Check the visible fingertip surface against the target through approach, contact and release. For a near miss, verify the gap in world space and in the final camera.

## Pre-Animation Rig Test (6 Checks)
1. Neutral A/T-pose turnaround (front/side/3-4)
2. Full squat / knee bend (check feet stay planted on `z = 0` / ground)
3. Walk stride contact & passing poses
4. Overhead reach & forward grip around a prop
5. Head turn & torso follow-through (no neck detachment)
6. Expression sweep (6 emotions readable at mobile thumbnail size)
Lock prop grips in world space. Solve elbows from a stable bend direction and check the finger wrap during weight transfer.

## Before a full render

Review [stepped poses and weight timing](../expressive-character-animation/SKILL.md), then run the [contact audit](../doomv-studio/scripts/README.md#motion-checks). Inspect the rendered contact and release too. A correct rig can still draw the prop at the wrong position.
