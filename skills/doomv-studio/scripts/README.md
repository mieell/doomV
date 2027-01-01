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
