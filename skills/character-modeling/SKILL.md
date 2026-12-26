---
name: character-modeling
description: >-
  Guides creation and validation of original, consistent character models for DOOMV (2D-in-3D
  illustrated/stickman-inspired characters) and FLIPBOOK (stylized Roblox-inspired blocky 3D
  characters) using Blender 5.2 and Three.js.
---

# Character Modeling

## Standards by Channel

- **DOOMV:** Expressive illustrated 2D characters (bold clean ink contours, distinctive silhouettes, hairstyles, layered costumes, heroic proportions — never rounded egg-head kid cartoons, never blocky Roblox rigs). Keep 2D alpha cutouts free of chroma fringes, trimmed tightly, capped at `<= 1400 px` height for 3 GB VRAM.
- **FLIPBOOK:** Stylized Roblox-inspired blocky 3D characters with beveled edges (never razor-sharp default cubes), proportional head/torso/arms/legs, neck connector, articulated hands/feet, layered hair/accessories, clothing trim, and high-contrast expressive 2D-decal or sculpted facial plates stored in a reusable `.blend` library.

## DOOMV character design

Use the [illustrated performance guide](../doomv-studio/references/illustrated-performance.md) for the cast sheet. Draw a solid-black lineup at phone size before color. Give each actor a distinct skull contour, shoulder slope, center of gravity and relaxed hand pose. Vary the build under the costume. For doubles, retain one shared facial landmark and change the stance.

Turn the head under a moving key light. Keep a clean curve from cheek to jaw and one deliberate corner at the chin. Correct faceted shading at the source. Use a broad, tapered outside contour, finer broken lines on the lit side and minimal internal marks around eyes and lips. Design the eyes for both widening and squinting. Inspect the quiet expression, the strongest reaction and the transition between them from the actual close-up lens.

For hand close-ups, shape the palm as a tapered wedge with a distinct thumb pad. Stagger knuckle height, vary finger length and taper each segment into the next. Bend the cuff around the wrist and let finger pads flatten at contact. Verify the hand reads clearly against the background in an open reach, a pinch and a loaded grip.

## Mandatory Validation Checks
1. Consistent proportions (save exact height/limb measurements in the project bible; never regenerate per shot).
2. Clean topology, outward normals, applied transforms (`scale = 1,1,1`), zero orphan loose geometry.
3. Front, side, and 3/4 turnaround proof renders inspected before rigging or animating.
4. Document any third-party CC0 base asset source and license.
