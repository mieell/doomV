---
name: character-modeling
description: Choose, adapt, build and screen-test character models for DOOMV animation in Blender, ModernGL or another available renderer.
---

# DOOMV character design

## Choose the model

Start with the user's references and the last approved render. Identify three defining features visible in the actual shot, such as the profile of a mask, the shape of the hair and the seams on a metal arm. Keep the same costume era throughout the sequence.

- **Reuse.** Check the project library first. For an outside asset, verify permission for the intended release, record the source, creator, license and credit, and keep the original untouched. Test its scale, skeleton, material maps and facial controls in the target renderer. Repair local problems on a working copy.
- **Build.** If no suitable asset is available or repairs would take longer than rebuilding, sculpt from the references. Block in the skull, rib cage, pelvis and limb lengths before adding clothes. Model separate fingers and a working thumb, eyelids, hair masses and costume layers where visible. Leave clearance at bending joints. Use simple shapes only for blocking.

## Screen test and handoff

Render the same test for either route. Frame a three-quarter dialogue close-up under the actual scene light. Have the actor glance at an object, reach, close the fingers around it, lift its weight and release. Check contact and release frame by frame. Inspect the face at phone size and the grip at full size. Then review a full-body turn and two steps with planted feet. Offset stride and reactions between actors. Fix sliding, intersections, frozen palms or collapsing joints before batch rendering.

Save a portable cast sheet beside the project. Include relative model and texture paths, version, rights, height, rig controls, camera lens and distance, light direction, color transform, render settings and the approved stills and test clip. A new assistant should reproduce one still and compare the silhouette, expression and material highlights before rendering new shots. If a test cannot run, report it as unverified.

Use the [DOOMV cel animation guide](../doomv-studio/references/cel-cinema.md) for the cast sheet. Draw a solid-black lineup at phone size before color. Give each actor a distinct skull contour, shoulder slope, center of gravity and relaxed hand pose. Vary the build under the costume. For doubles, retain one shared facial landmark and change the stance.

Turn the head under a moving key light. Keep a clean curve from cheek to jaw and one deliberate corner at the chin. Correct faceted shading at the source. Use a broad, tapered outside contour, finer broken lines on the lit side and minimal internal marks around eyes and lips. Design the eyes for both widening and squinting. Inspect the quiet expression, the strongest reaction and the transition between them from the actual close-up lens.

For hand close-ups, shape the palm as a tapered wedge with a distinct thumb pad. Stagger knuckle height, vary finger length and taper each segment into the next. Bend the cuff around the wrist and let finger pads flatten at contact. Verify the hand reads clearly against the background in an open reach, a pinch and a loaded grip.

## Mandatory Validation Checks
1. Consistent proportions (save exact height/limb measurements in the project bible; never regenerate per shot).
2. Clean topology, outward normals, applied transforms (`scale = 1,1,1`), zero orphan loose geometry.
3. Front, side, and 3/4 turnaround proof renders inspected before rigging or animating.
4. Include required third-party credits in the release package.
