---
name: storyboard-director
description: >-
  Converts locked scripts and word-level voiceover timings into shot-by-shot visual
  blueprints, prop checklists, continuous camera transitions, and sound-off tags.
---

# Storyboard Director

## Required Blueprint Before Coding Any Scene
Map every spoken beat (`(beat, "trigger phrase")`) to a concrete row:
- **Shot ID & Time / Frame Range** (derived from `timeline.json` / `voice.srt`, never hand-typed guesses)
- **Full-Bleed Environment** (no empty voids)
- **Mandatory Prop Checklist** (every concrete noun spoken in the narration)
- **Character Pose, Facing Direction & Support Surface** (floor, bench, throne, step, crate)
- **Camera Framing, Lens (mm), Move & Transition Into Next Shot** (push-through, pass-by wipe, whip, match cut, crane)
- **Acting & Expression Trigger Words** (exact word where expression/grab/impact fires)
- **Sound-Off Readability Tag** (1-3 crisp unlit words when helpful for muted scrollers)

## DOOMV illustrated shot plan

Before coding, add the following to the existing shot rows for character-led Shorts. Read the [performance and cut examples](../doomv-studio/references/illustrated-performance.md).

| Actor's decision | Physical state | Cut and sound | Proof to capture |
| --- | --- | --- | --- |
| What catches the eye, what changes in the face, where the weight moves | Which hand, bare or covered, item owner, supporting foot, first contact or nearest gap, lasting change in the set | Outgoing landmark and direction, incoming match and new information, sound arriving early or trailing away | Close-up frame range, contact frames, both sides of the cut and any paired payoff shot |

For a repeated gesture, link the two shot IDs and save the first camera transform, lens, focus, blocking and sound cue. Name the single change the viewer must notice. Keep the camera still enough to see it.

## Continuity Checks
Maintain consistent screen direction, lighting direction, wardrobe/damage state, and character positions across consecutive shots.
