---
name: broadcast-audio-mastering
description: Use when narration changes timbre, dialogue gets buried, or encoded audio misses loudness or peak targets.
---

# Master a DOOMV mix

Use the [studio settings](../doomv-studio/settings.json) and [portable scripts](../doomv-studio/scripts/README.md). Keep approved takes. For new narration, audition the configured Edge voice on a quiet line and an urgent line. Edge sends text online. On failure, stop and retain the same cast. Change voices only for an explicitly revised cast. Keep one voice per role across the ending.

Listen to the dry recording before EQ. Remove rumble, ease harsh sibilants and compress peaks gently. Compare at matched volume. Automate Foley and music against the speech before normalizing the complete stereo mix. Use two-pass loudnorm, then encode 48 kHz AAC and measure the decoded export again. Allow half a LU of integrated measurement tolerance. If the encoded peak overshoots, reduce input level or add limiter headroom and recheck.
