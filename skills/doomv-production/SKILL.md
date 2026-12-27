---
name: doomv-production
description: >-
  Direct DOOMV superhero, anime and cosmic Shorts. Use for sculpted cel-shaded
  characters, cinematic 3D worlds, animated fights, narration sync and final review.
---

# DOOMV Channel Profile (@doomv12)

## Default for new Shorts

Use the sculpted, bold-ink 3D look of the Sentry duel and Thor vs. Glory. Follow the [cinematic animation guide](../doomv-studio/references/cel-cinema.md) from the first storyboard through export. Use the illustrated branch below when the brief calls for drawn actors in 3D sets. Preserve the chosen look across shots.

## Illustrated Shorts by request

Read [DOOMV illustrated performance](../doomv-studio/references/illustrated-performance.md) before designing the cast or boarding the cuts. Apply it across ModernGL, Three.js and Blender.

Lead with tapered aubergine ink, clean expressive faces, shadow-side hatching and a small reflected story color. Show what changes through a physical gesture. Return to a familiar composition with one detail changed when the ending calls for it. Check the sequence without labels, narration or glow. Spend the art budget on silhouette, hands, eyes, weight and the reaction before extra effects or resolution.

## Visual Identity (Strict Separation from FLIPBOOK)
- **Characters:** Sculpted characters with expressive faces and an illustrated finish (thick crisp dark ink contours, cel-shaded vibrant armor/clothing, glowing eyes, articulated limbs & capes, dynamic expressive faces). **Do NOT turn DOOMV into Roblox/blocky 3D characters.**
- **Worlds:** Rich, stylized, detailed 3D environments with volumetric light beams, practical glowing props, grounded contact shadows, occlusion, foreground framing elements, and rim lighting that links the actors to the set.
- **Camera and cuts.** Compose around the gaze and action axis. Use a 70–85 mm close-up to catch a choice, a 50 mm over-the-shoulder view to reveal its object, or a wider tracking shot to show consequences. Match the eye, movement or foreground occlusion across the cut. Hold still when a small change carries the scene.
- **POV & Tone:** Immersive 1st-person (`1.65-1.75 m` eye height) and cinematic 3rd-person superhero/anime/cosmic storytelling (e.g., Doctor Doom, Flash perception, Ghost Rider Penance Stare, Galactus arrival, Avengers: Doomsday theories).

## Pipeline Defaults (GTX 1060 3 GB)
- **Engine.** Start with Python and ModernGL for portrait cel animation. For existing web projects use Remotion 4 + `@remotion/three` (`gl: "angle"`, `concurrency: 1`) with InkBeat `shadows.ts` PCF patch + `rig.ts` continuous camera + `grade.ts` + bloom; or Blender 5.2 Eevee hybrid for monumental 16:9 plates.
- **Shorts (9:16).** Keep 1080×1920 at 30 fps. Time the cut to the approved voice track. Use the established VoiceStudio narration workflow and actual word timings. Hold complete phrases in the safe lower third and highlight selected keywords. Reserve silence for the payoff.
- **Proof.** Before full render, inspect a lit turn, a complete close-up blink, a muted interaction with effects off and on, and both sides of every cinematic cut. Log observations for the exact frames reviewed.
- **Long-Form (`16:9`):** `1920x1080 @ 30 fps`, calm cinema holds, chapter timestamps per question, separate `.srt`, clean + captioned masters.
- **QA:** Follow [video quality assurance](../video-quality-assurance/SKILL.md) and visually inspect the contact sheets before delivery. Never auto-publish without explicit approval.
