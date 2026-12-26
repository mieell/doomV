---
name: doomv-threejs-cinematic
description: Direct, animate, render, and QA original bold-inked 2D-in-3D animated Shorts (9:16) and films (16:9) with TypeScript, Three.js, Remotion, custom 9-move cinema camera choreography, InkPass cel worlds, multi-voice local audio mastering (-14.5 LUFS), and 2 fps contact-sheet audits. Compatible with Google Antigravity, OpenAI Codex, Claude Code, Cursor, and Windsurf.
---

# DOOMV Three.js Cinematic Production

A reusable production skill for creating original **bold-inked 2D-in-3D** animated Shorts (`1080×1920`, `30 fps`) and widescreen sequences (`1920×1080`, `30 fps`) using **TypeScript + Three.js + Remotion**, local neural voice synthesis, and deterministic offline QA gates.

Keep each episode self-contained in its own project folder. Keep rendering and publishing completely separate — never upload automatically without explicit approval.

---

## Visual Style Showcase

| 1. 2-Sided 3D Prop Flip + Rack Focus | 2. Hitchcock Vertigo Dolly-Zoom | 3. Bold-Inked 2D-in-3D Hero + Lightning | 4. Grand Crane Pullback Scale Reveal |
| :---: | :---: | :---: | :---: |
| ![Two-sided 3D prop flip and rack focus sample](samples/01-tva-card-rack-focus.jpg) | ![Hitchcock Vertigo dolly-zoom with volumetric telemetry screens](samples/02-vertigo-dolly-zoom.jpg) | ![Bold-inked cel hero with multi-branch lightning and solar halo](samples/03-cel-hero-volumetric-lightning.jpg) | ![Grand crane pullback revealing colossal silhouette over InkPass architecture](samples/04-crane-pullback-scale.jpg) |
| Physical card spin transitions depth of field straight into macro artwork | Synchronized `34 mm → 62 mm` dolly + FOV warp framed by emissive CRT screens | `NOINK` cel rig (`>= 3.2 px` `#1c1422` ink) + `alphaTest` lightning cards + solar halo | Colossal foreground silhouette towering above cel-shaded `InkPass` stone architecture |

---

## 1. Bold-Inked 2D-in-3D Character Architecture (`Pen` + `CartoonActor`)

Build stylized illustrated characters on high-resolution Canvas2D sheets mounted inside textured 3D worlds so silhouettes read cleanly at phone scale without turning into generic blocky puppets or flat PNG stickers.

- **Proportions & Silhouette:** Use tall athletic proportions (`~2.0 m` hero scale), distinct hairstyles, layered armor/pauldrons/helmets/crowns, sculpted hands with articulated fingers, and clear left/right weapon/prop silhouettes.
- **Linework & Cel Value:** Paint bold `#1c1422` ink contours (`>= 3.2 px` stroke width on `512–768 px` character canvases) with volumetric two-tone shading, tapered expressive brows, rim highlights, and strong figure-ground contrast.
- **Articulation and acting.** Parent fingers to the wrist and solve wrist-to-prop contact before the elbow. Separate gaze, lids, asymmetric brows, cheek tension and mouth poses. Clip iris and highlights to the animated lid path using Canvas2D save/clip/restore. Include these controls in the texture cache key. Use silent expression changes under narration and lip-sync only the on-screen speaker.
- **`NOINK` Layer Isolation (Critical):** Assign 2D character sprites, sky domes, volumetric cones, billboards, and glowing particle cards to dedicated layer `NOINK` (e.g., `layer 3`) so post-process `InkPass` outlines the 3D environment sharply without double-inking or corrupting character alpha edges.
- **Production Geometry Rules:**
  - Always place a solid rear hair cap behind crowns, headbands, or open-back helmets so angled shots never reveal bald/transparent gaps.
  - Never pass `map: undefined` into `MeshStandardMaterial` — omit the `map` key completely when constructing solid-color materials.
  - Keep solid architectural props (thrones, benches, railings, ledges) physically clear of character shins so `InkPass` depth-edge detection never slices a horizontal ink line across legs.
  - Audit headroom and side margins on tight two-shots and close-ups before full renders.

---

## 2. Creative Cinema Camera Grammar & Motivated 3D Transitions

**Anti-generic staging rule:** Never default to repetitive centered medium shots, random orbiting, or flat 2D slideshow zooms. Every shot needs a motivated lens, camera path, and physical handoff into the next scene.

### Dual Clock & Lens Math
- Sample everything from an **integer frame index**. Derive editorial seconds as `frame / fps`.
- Integrate physical seconds by multiplying each elapsed interval by its time rate (for one rate switch at `a`, `min(t, a) + max(0, t - a) * rate`). Reset only on intentional cuts. Compute camera splines, counters, dialogue, and captions strictly on editorial seconds.
- Convert a vertical sensor gate and focal length (`mm`) into vertical FOV degrees with:
  `fovDeg = 2 * atan(gate / (2 * lensMm)) * (180 / PI)`

### Reusable 9-Move Cinema Vocabulary
Choose moves for the information they reveal. For illustrated Shorts, follow the [performance and transition examples](../doomv-studio/references/illustrated-performance.md). Project the outgoing landmark through the actual camera into normalized screen coordinates. Compare position, apparent scale, travel direction and focus with the incoming shot. Keep an intentional change visible. Use a direct cut or an unmoving reaction when the action already carries the moment.

1. **Macro Eye Reverse-Pull:** Start at `70 mm` on an eye/detail reflection and reverse-pull rapidly to `28 mm` establishing scale.
2. **Two-Sided 3D Prop Flip + Rack Focus:** Spin a textured 3D prop (card, badge, tablet) `180°` in foreground while racking focus from holder to reverse artwork.
3. **Physical Portal / Timedoor Push-Through:** Fly the camera continuously through a luminous doorway/frame whose interior hosts the destination scene.
4. **Architectural Foreground Pass-By Wipe:** Track laterally behind a pillar, arch, or wall edge to motivate an invisible scene cut.
5. **Hitchcock Vertigo Dolly-Zoom:** Pair a synchronized dolly push/pull with opposing `34 mm ↔ 62 mm` lens zoom so the hero holds frame height while the background stretches or compresses ominously.
6. **Geometric Match-Cut:** Lock circular relic, moon, eye, or energy-orb screen coordinates across hard cuts to link timelines causally.
7. **3D Cloak / Foreground Occlusion Wipe:** Sweep a dark cape, shoulder, or debris plane across the lens (`100%` momentary fill) to transition cleanly between acts.
8. **Grand Crane Pullback Scale Reveal:** Pull upward and back from an intimate hero gesture to reveal a colossal towering silhouette, monolith, or world-scale threat.
9. **`70 mm` Emotional ECU + Restrained Speedlines:** Frame decisive dialogue or realization tightly with shallow focus and **at most 4 subtle radial speedlines** — never clutter the screen with heavy particle soup.

Check the entire swept camera curve for near-plane collisions before rendering, especially when threading doorways, crowds, pillars, or emissive screens.

---

## 3. Painterly Two-Tone 3D Worlds, Anti-Flicker & Post-Processing

- **Stylized PBR + Cel Harmony:** Pair procedural hand-painted `CanvasTexture` generators (cached by material key separately from texture repeats) with `twoTone()` cel ramps, painted sky domes, translucent volumetric light cones, live CRT/hologram screen textures, and `alphaTest` multi-branch lightning cards.
- **Anti-Flicker Lighting & Shadows:**
  - Keep `shadowLight` decoupled from the moving camera with fixed, texel-snapped PCF shadow frustums.
  - Instance opaque repeated geometry by material and mesh (`THREE.InstancedMesh`); exclude animated children from static batches.
  - Attenuate high-frequency brick, window-grid, and metal patterns using `1.0 - smoothstep(..., length(fwidth(uv)))` so slow camera dollies never shimmer.
  - Cache deterministic seeded particle parameters and solve projectile trajectories analytically so sequential and random-access frames render identically.
- **Multi-Pass `postprocessing` Compositor:**
  - Run `EffectComposer.render()` inside `useFrame(..., 1)` (never solely inside `useEffect`, or R3F overwrites post-FX) with `preserveDrawingBuffer: true` and strict `.dispose()` on unmount.
  - Keep convolution effects in **separate** `EffectPass` instances:
    `RenderPass` → `InkPass` → `EffectPass(LensBlur.pre)` → `EffectPass(LensBlur.main)` → `EffectPass(Bloom, ToneMapping, Grade)`.
  - Resolve captions and graphic overlays **after** depth-of-field filtering so typography stays razor-sharp.

---

## 4. Multi-Voice Local Audio, Synced Captions & TV-Range Encoding

- **Free Local Speech & Dialogue:** Generate clean narration lines with local neural TTS (`edge-tts` or CPU INT8 `kokoro-onnx`) plus distinct character voices for quoted lines. Cache synthesized clips per line with retries, trim excess silence with safe padding, and plot actual spoken durations **before** locking shot boundaries.
- **Mix & Mastering (`48 kHz` Stereo):**
  - Layer room tone, weather, prop Foley, transitions, risers, and score on separate buses.
  - Apply a reusable vocal chain (high-pass, gentle compression, presence EQ via `pedalboard` or FFmpeg) and sidechain-duck music/ambience under every spoken line while preserving quiet discovery pauses.
  - Master with 2-pass FFmpeg EBU R128 `loudnorm` targeting **`-14.5 LUFS` integrated** and **`<= -1.5 dBTP` true peak**.
- **Word-Synced Captions:** Build `.srt` and burned-in bold sentence/phrase captions from actual speech timing inside mobile-safe margins, keeping faces, hands, and focal props uncovered.
- **Broadcast-Safe TV-Range `bt709` Mux (No Audio Truncation):** Always normalize full-range WebGL/browser captures (`yuvj420p`) into TV-range `yuv420p` `bt709` and omit `-shortest` so trailing audio tails are never clipped:

```powershell
ffmpeg -y -i raw_video.mp4 -i master_mix.wav `
  -map 0:v:0 -map 1:a:0 `
  -vf "scale=in_range=pc:out_range=tv,format=yuv420p" `
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p `
  -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 `
  -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart `
  final_short_v1.mp4
```

Verify `av_delta_sec <= 0.05s` between decoded video and audio durations.

---

## 5. Mandatory 3-Stage QA & Visual Proof Gates

Never declare a render complete just because an MP4 file exists:

1. **Stage 1 — Stills and motion.** Inspect silhouettes, headroom, rear hair caps, ink intersections, hand contact and caption clearance. Play the hardest interaction with effects off and on. Frame-step the tightest blink, each contact and both sides of the cuts. Check motion at normal speed. Fix defects before the full encode.
2. **Stage 2 — Automated Decoded Export Audit:** Inspect the actual final MP4 with:
   - `ffprobe`: exact resolution, `30/1 fps`, `h264`, `yuv420p`, `bt709` TV range, exact frame count (independent of container duration), and `av_delta_sec`.
   - `ebur128=peak=true`: integrated LUFS (`-14` to `-16 LUFS`) and true peak (`<= -1.0 dBTP`).
   - Adjacent-frame luma flicker / stride-pattern check (flagging any pixel/region that flips and returns within 3 frames) and pacing check (cuts, still-frame fraction, beats/min).
3. **Stage 3 — Full `2 fps` Contact-Sheet Watch-Through:** Generate and visually inspect a `2 fps` contact sheet extracted from the final encoded MP4 covering every beat and transition. Report any remaining defects honestly before delivery or upload approval.

---

## 6. Hardware-Tier Scaling & Multi-Agent Quick Start

| Hardware Tier | Recommended Settings |
| :--- | :--- |
| **Entry / Low-VRAM (`<= 4 GB` VRAM, 4-core CPU, 16 GB RAM)** | Decouple `bundle()` from `renderMedia()`, set `concurrency: 1`, `chromiumOptions: { gl: "angle" }`, cap Canvas2D character textures at `512–768 px`, keep repeated props instanced, use CPU INT8 TTS, and pin `TEMP`/`TMP`/`REMOTION_TMP` to your largest scratch drive. |
| **Mid-Range (`6–12 GB` VRAM, 6–8 cores, 32 GB RAM)** | `concurrency: 2–3`, `768–1024 px` character sheets, denser volumetric lighting, faster turnaround across multi-beat revisions. |
| **High-VRAM (`16+ GB` VRAM)** | Parallel multi-scene renders, higher MSAA/shadow resolution, optional richer post-processing stacks. |

### Compatible Agents & Starter Prompt
Works out of the box with **Google Antigravity**, **OpenAI Codex**, **Claude Code**, **Cursor**, **Windsurf**, and any `SKILL.md`-compatible agent.

> *"Use `doomv-threejs-cinematic` to storyboard, build, render, and QA a 75–90s vertical (`1080×1920`, `30 fps`) bold-inked 2D-in-3D animated Short. Use the 9-move cinema camera vocabulary (no generic centered holds), isolate characters on `NOINK` layer 3, master local narration + quoted dialogue to `-14.5 LUFS`, mux TV-range `yuv420p bt709`, and pass preview stills + automated audit + `2 fps` contact-sheet inspection before finishing."*
