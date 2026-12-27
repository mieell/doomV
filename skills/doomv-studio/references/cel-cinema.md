# Sculpted cel animation for DOOMV

Use the Sentry duel for expressive faces and opposing forces, Thor vs. Glory for costume movement and impact, and The Last Signal for scale, lighting and musical callbacks. These are art references. The instructions below work without access to any prior render.

## Board the spoken action

Lock natural-speed narration and word timings. For each phrase write the frame range, actor, object, verb, contact frame, visible consequence, camera path, sound cue and caption location. At 30 fps, convert seconds to the nearest frame. Keep shot ranges end-exclusive.

If the line says a hero holds two planets apart, open wide enough to see both curved horizons, the hero between them and which way each planet moves. Cut close as the elbows buckle. Plant both palms against the surfaces, let the shoulders take the load and slow the planets on contact. Return wide to show the gap holding. A glow alone cannot communicate the feat.

Audit every named participant, physical action and prop against its line. If a visual is unavailable, rewrite the line around what the shot can establish. Mark predictions, screen evidence and comic events distinctly.

## Build the performance

- Sketch the silhouette before adding detail. Use a slightly enlarged head, readable jaw, separated hair locks, tapered dark contours and two or three broad planes of color. Check the face at phone size. Model armor seams, raised trim, clasps and engraved hero props where the lens gets close. Avoid noisy surface textures.
- Animate the eyes toward the target before turning the head. Lead with a breath or weight shift, then move the torso and limbs. Give eyes, brows, lids and mouth independent controls. Check a complete blink and an expression change in close-up.
- Solve elbows and knees with two-bone IK and stable bend directions. Anchor the wrist to the prop in world space through contact. Curl fingers around the grip, hold planted feet and shift the hips over the support leg. Pin cape shoulders and delay the hem, hair and ribbons through acceleration and recovery.
- Give the location a recognizable landmark. Stage foreground occluders, action in the middle distance and a skyline with atmospheric depth. Move water, flocks, cloth or drifting dust at different speeds. Seed variation once and evaluate motion from absolute time so re-rendered frames match.

## Direct the camera and light

Choose a reveal for each move. Track beside a charge, rise over a shoulder to reveal the threat, or pull back past a familiar landmark to establish scale. Ease acceleration and preserve the action axis. Let a reaction settle. Check the full camera path for collisions, especially with foreground debris.

Cut on matching motion, a passing cape, a shared silhouette or a sound lead. For a fast transition, try 5-9 frames on either side of the cut with a tapered directional blur aligned to the movement. A 31-tap pass can smooth a fast bank. Keep the contact frame legible and composite captions afterward.

Motivate the palette with a visible source. Use a shaped key, hemisphere fill, restrained rim and grounded contact shadows. Let lightning or a beacon light nearby faces, metal and walls. Layer a bright core, colored falloff and two bloom scales before filmic tone mapping. Compare with glow disabled. Keep eyes, fingers, signal bars and silhouettes separate at peak brightness.

## Render and review

1. Start portrait tests in Python and ModernGL. For final 1080 x 1920 at 30 fps, try 2160 x 3840 internal resolution, four spatial samples per output pixel. Start shadows at 2048 square with filtered PCF. Try 3072 square and a Gaussian 5 x 5 filter for hero close-ups if memory permits. Keep the shadow projection stable. Use short-range ambient occlusion sparingly around contacts.
2. Downsample and apply directional edge anti-aliasing before text. Inspect thin gold bands, ink edges and window grids in motion. Widen subpixel details and fix overlapping geometry first. For fast motion average samples near frame f at offsets -0.16, 0 and +0.16 frames. Clamp within the shot. Preserve crisp holds and impacts.
3. Test a lit turn, hand contact, the fastest camera pass and the ending before the full render. Inspect start, middle and end of every shot plus both sides of each cut. Play the action muted. Record any mismatched verb, sliding hand, blocked face, shimmer or camera collision by frame and recheck after correction.
4. Place stereo Foley on contact and pan it with travel. Duck the score beneath speech. Leave space before the payoff. For a signal and reply, drive instrument motion, light and sound from the same note times. Deliver a 48 kHz mix near -15 LUFS integrated with true peak at or below -1.5 dBTP.
5. Use Barlow Condensed ExtraBold for complete phrases, gold or cyan on key words and brief source tags. Move captions above a hand or instrument when needed. Check readability on the encoded phone-size frame.
6. Export captioned and clean masters, timed SRT and a dedicated portrait cover with a clear focal point and short two-line title. Check the cover at thumbnail size. Verify frame count, duration, audio sync, loudness and decoded frames. Review a contact sheet and play high-motion sections at speed. Save editable scenes and audio stems locally. Keep project media out of the public skill.
