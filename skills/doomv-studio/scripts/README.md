# Portable studio

Run from this directory with Python 3.11 and OpenGL 3.3. Use a virtual environment.

```sh
python -m pip install moderngl numpy imageio-ffmpeg
python starter.py test.mp4
python audio_studio.py master mix.wav master.wav
python audio_studio.py check encoded.mp4
```

Optional speech and captions

```sh
python -m pip install edge-tts faster-whisper
python audio_studio.py speak "Look at the signal." take.mp3
python transcribe.py take.mp3 take.srt --language en
```

Edge sends the text to its speech service. Whisper downloads base weights on first use. Save generated takes outside the checkout. Use voice_registry.resolve(role, cast) with an approved mapping of roles to voice, rate and pitch strings. Unknown speakers fail explicitly.

## Motion checks

Run `python starter.py poses.mp4 --block` first. Review silhouettes, then run `python starter.py final.mp4`. Both write a sibling contacts.csv before starting OpenGL. The waist-up study checks the sphere grip from frame 90 through landing at 224. The camera is locked. Run `python test_motion.py` to exercise the separate camera clock, impact holds, smear flags, foot drift and grip failures.

Use the sampling function before evaluating the rig. Supply a shot-specific list of keys in blocking mode. For example, `exposure(frame, fast=[(36, 42)], impact=42, stop=3, smear=2)` returns the actor frame, camera frame and a smear flag. Author contact at 42 and the first recoil at 45. Draw the optional smear along the incoming arc on frames 40 and 41.

For full-body shots, provide evaluated markers after IK and constraints, in one coordinate system. Use meters for the example below. Record the sole position at plant once. On moving platforms transform the stored anchor with the platform each frame. Split intervals at skids, rolls and replants. Compare a palm socket with a separately evaluated prop socket, including the intended grip offset.

```python
from motion import audit

def markers(name, frame):
    rig = evaluated_frames[frame]
    if name == "left sole":
        return rig.left_sole, evaluated_frames[18].left_sole
    return rig.palm_socket, rig.weapon_socket

audit("shot.csv", [("left sole", 18, 58), ("grip", 24, 61)], markers, .002)
```

The example uses a 2 mm tolerance. Adjust to the shot scale. End frames are exclusive. Review every failed row and rerun before export.
