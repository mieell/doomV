---
name: video-quality-assurance
description: >-
  Guides FFprobe, EBU R128 loudness, flicker, pacing, and 2 fps
  visual contact-sheet inspection on rendered videos. Use before delivering any MP4.
---

# Video Quality Assurance

## Technical checks

Run the project's QA suite on every draft and final MP4. Use FFprobe for decoded frame count, format and stream durations, FFmpeg for integrated loudness and true peak, and the project's flicker and pacing checks where available. Record unavailable checks as unverified. See [video finishing](../video-finishing/SKILL.md).

## DOOMV acting and cut review

From the repository root, use [review_acting.py](scripts/review_acting.py) for 2 fps pages and full-resolution frames around blinks, contact and cuts. Use the project Python environment with OpenCV and NumPy. Supply a new folder and replace the example frame indices with the actual zero-based proof frames from the 30 or 60 fps timeline. Omit `--srt` for silent tests.

```powershell
python skills/video-quality-assurance/scripts/review_acting.py "cut.mp4" --out "qa/acting-v1" --at 14 96 187 --radius 4 --srt "cut.srt"
```

Inspect every page, the native frames and normal-speed playback. Use a wider radius when needed to cover a whole action. Check lid contour at maximum closure, gaze on both sides of a cut, grip and wardrobe continuity, motivated skids with a clear replant, and visibility through effects. Compare repeated gestures. Listen for the expected cue or its deliberate absence. The JSON flags short SRT holds below a configurable 800 ms for review. Treat this as an editorial prompt, never a pass/fail score. Confirm actual burned-in holds on screen.

## Mandatory Visual Watch-Through Gate
Never rely on code inspection alone. Inspect the generated `review_*.jpg` pages, native frames and encoded playback. Verify the following.
- Character quality, facial readability, hand/prop grip, foot contact (zero floating/sliding)
- Zero clipping, z-fighting, magenta fringes, black/dark dropped frames, or shimmer
- Continuity (facing directions, screen axis, lighting consistency)
- Inhabited background detail (no empty voids/default cubes)
- Caption legibility & face clearance (also test reading the sheet muted!)
- Audio sync delta `<= 0.05 s`, encoded mix checked against [studio settings](../doomv-studio/settings.json)

If any check fails, fix the root cause, re-render, and repeat the checks. Never fabricate scores.

## Before a full render

Review [stepped poses and weight timing](../expressive-character-animation/SKILL.md), then run the [contact audit](../doomv-studio/scripts/README.md#motion-checks). Inspect the rendered contact and release too. A correct rig can still draw the prop at the wrong position.
