---
name: expressive-character-animation
description: Use for DOOMV 3D Shorts to stage gaze, weight transfer, finger closure and emotional reactions.
---

# Expressive Character Animation

## Before adding in-betweens

Use a phone take of the same movement when available. For a new take, frame the whole body, floor and prop in profile or three-quarter view. Use a safe stand-in. Mark the first weight shift, plant, contact, peak load and settle. Convert source frame differences to 30 fps with round(delta * 30 / source_fps). Keep the timing and push the silhouette. If no footage is available, label the timing provisional.

Block anticipation, contact, extreme and recovery with stepped keys. Inspect stills with flat fills at phone size. Check negative space between limbs, the line of action from support through the spine to the working hand, and the direction of force. Record accepted frame numbers or revise weak poses before smoothing. Lead a loaded move with hips, then chest, shoulder and hand about two frames apart. Let the free arm counterbalance. Avoid mirrored limbs and synchronized walkers.

## Exposure and weight

At 30 fps evaluate the camera every frame. Sample the character on twos and attach the prop to that same sampled hand transform. For fast travel that strobes, use ones only through that arc. Preserve exact contact keys. For a heavy impact, hold the contact pose and prop for 2–4 frames including the strike, then release into recoil. On the fastest swings draw a separate 1–2 frame directional smear immediately before contact. Keep the actual grip and collision shape unchanged. Skip smears on quiet lifts. Keep audio on the original clock.

## Pose review
1. **Anticipation** follows the reference. Start with 3–4 frames for a jab or 8–12 for a huge lift or hammer swing. Give heavier loads a slower recovery.
2. **Squash & Stretch** (subtle on landings/impacts; restrained on realistic humanoids).
3. **Spacing** follows the accepted poses. Ease a loaded start and settle. Preserve sharp impacts.
4. **Arcs** on head turns, hand swings, and throws.
5. **Secondary Action & Overlapping Action** — cape, hair, backpack, head, and arms lag/overshoot by 2–5 frames after torso stops.
6. **Weight Transfer & Grounding** — shift hips over the planted foot; verify sole `z` equals support surface height during contact frames (zero floating, zero sliding).
7. **Timing & Spacing** — fast hits (`2–5 f`), holds (`>= 12 f` for reading), breathing and deterministic blinks (`~1 per 3.9 s`, none inside first `0.6 s` of a cut).
8. **Staging, Appeal & Exaggeration** — silhouettes read instantly without sound; emotional intention shifts on exact spoken trigger words.

## DOOMV performance pass

For DOOMV, replace the generic blink cadence above with blinks motivated by changes of attention. Key an intention and its reversal. Let the pupils arrive before the head, the supporting hip shift before the reach, and the fingers close after contact. Stagger the brow, mouth and breath. Show two actors processing the event at different speeds. Allow a held reaction to finish.

Label support intervals as planted, airborne or skidding under force. Lock the planted sole in world space. During an intentional skid, compress the stance, move the root with the boots, align the scrape with travel and show the catch and replant. Let cloth overshoot and settle. Verify the scene muted, first with a fixed camera and effects off, then through the final camera with the effects visible.
