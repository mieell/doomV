---
name: doomv-production
description: >-
  Channel profile and production pipeline for DOOMV (@doomv12): expressive 2D stickman
  and illustrated graphic-novel characters integrated inside detailed cinematic 3D worlds
  for superhero/anime hypotheticals, lore breakdowns, and cosmic storytelling.
---

# DOOMV Channel Profile (`@doomv12`)

## Current direction for illustrated Shorts

Read [DOOMV illustrated performance](../doomv-studio/references/illustrated-performance.md) before designing the cast or boarding the cuts. Apply it across ModernGL, Three.js and Blender. These choices take precedence over older channel defaults for this format.

Lead with tapered aubergine ink, clean expressive faces, shadow-side hatching and a small reflected story color. Show what changes through a physical gesture. Return to a familiar composition with one detail changed when the ending calls for it. Check the sequence without labels, narration or glow. Spend the art budget on silhouette, hands, eyes, weight and the reaction before extra effects or resolution.

## Visual Identity (Strict Separation from FLIPBOOK)
- **Characters:** Bold-inked, expressive 2D stickman-inspired & illustrated graphic-novel characters (thick crisp dark ink contours, cel-shaded vibrant armor/clothing, glowing eyes, articulated limbs & capes, dynamic expressive faces). **Do NOT turn DOOMV into Roblox/blocky 3D characters.**
- **Worlds:** Rich, stylized, detailed 3D Three.js/Remotion environments (or Blender 5.2 Eevee hybrid) with volumetric light beams, practical glowing props, grounded contact shadows, occlusion, foreground framing elements, and rim lighting so 2D characters feel physically *inside* the 3D world.
- **Camera and cuts.** Compose around the gaze and action axis. Use a 70–85 mm close-up to catch a choice, a 50 mm over-the-shoulder view to reveal its object, or a wider tracking shot to show consequences. Match the eye, movement or foreground occlusion across the cut. Hold still when a small change carries the scene.
- **POV & Tone:** Immersive 1st-person (`1.65-1.75 m` eye height) and cinematic 3rd-person superhero/anime/cosmic storytelling (e.g., Doctor Doom, Flash perception, Ghost Rider Penance Stare, Galactus arrival, Avengers: Doomsday theories).

## Pipeline Defaults (GTX 1060 3 GB)
- **Engine:** Remotion 4 + `@remotion/three` (`gl: "angle"`, `concurrency: 1`) with InkBeat `shadows.ts` PCF patch + `rig.ts` continuous camera + `grade.ts` + bloom; or Blender 5.2 Eevee hybrid for monumental 16:9 plates.
- **Shorts (9:16).** Keep 1080×1920 at 30 fps. Aim for 70–80 seconds on the next character story. Use the established VoiceStudio narration workflow and actual word timings. Hold complete phrases in the safe lower third and highlight selected keywords. Reserve silence for the payoff.
- **Proof.** Before full render, inspect a lit turn, a complete close-up blink, a muted interaction with effects off and on, and both sides of every cinematic cut. Log observations for the exact frames reviewed.
- **Long-Form (`16:9`):** `1920x1080 @ 30 fps`, calm cinema holds, chapter timestamps per question, separate `.srt`, clean + captioned masters.
- **QA:** Follow [video quality assurance](../video-quality-assurance/SKILL.md) and visually inspect the contact sheets before delivery. Never auto-publish without explicit approval.
