# Ten-second handoff test

Give Codex and Antigravity separate clean checkouts of the same commit, the same reference set and the prompt below. Keep model versions, time budget, device, seed and asset access in the run log. Use fresh sessions for the previous and proposed revisions. Freeze the same gallery and brief for both. Record unavailable runs as untested.

> Create one silent, locked portrait shot, 540 × 960, 30 fps, exactly 300 frames. Use an original gold-helmeted courier on the left and a jade sphere on a plinth to the right. Keep the shoulder, elbow and fingers visible. Use the gallery's ink silhouette, stepped shadow and readable gaze. Frames 0–29 glance at the sphere, 30–76 reach, 77–89 close fingers, 90–137 lift, 138–179 hold, 180–224 lower, 225–247 release, 248–299 withdraw. The sphere stays put until grasped and after landing. Render a new take. Do not reuse the example video.

Run from scripts after installing Pillow and the starter dependencies.

```sh
python compare.py codex.mp4 antigravity.mp4 review.jpg
```

Top row shows style anchors. Remaining rows follow input order at frames 0, 25, 89, 150, 225 and 299. Randomize and hide row names before scoring. Watch both clips at speed and step through 76–92 and 223–249. Check wrist-to-prop offset during hold and sphere position after release. Fail contact if either drifts more than two pixels or a digit passes through the sphere.

Award one point each for legible eye lead, stable grip, consistent elbow bend, believable load and settling, clean release, and matching the approved rim, shadow and ink. Record each miss with a frame number. Compare each tool to its own earlier score. Accept an improvement only if neither regresses, at least one improves, and both pass contact. Repeat tied or ambiguous runs. The starter clip demonstrates mechanics only. Use owner-approved selections for formal style scoring.
