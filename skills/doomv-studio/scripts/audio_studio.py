"""Online speech or offline two-pass mastering. Never switch voices on failure."""
import argparse
import asyncio
import json
import subprocess
from pathlib import Path
from imageio_ffmpeg import get_ffmpeg_exe
from voice_registry import SETTINGS, resolve

def render(*args):
    return subprocess.run([get_ffmpeg_exe(), "-hide_banner", "-nostats", "-n", *args],
                          check=True, capture_output=True, text=True).stderr

TARGET = f"aformat=channel_layouts=stereo,loudnorm=I={SETTINGS['integrated_lufs']}:TP={SETTINGS['true_peak_max_dbtp']}:LRA=8"

def measure(path):
    log = render("-i", path, "-af", TARGET + ":print_format=json", "-f", "null", "-")
    stats = json.JSONDecoder().raw_decode(log[log.rindex("{"):])[0]
    if stats["input_i"] == "-inf":
        raise ValueError("No measurable audio")
    return stats

def two_pass_loudnorm(source, output):
    m = measure(source)
    filt = TARGET + (":measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}"
                     ":measured_thresh={input_thresh}:offset={target_offset}:linear=true").format(**m)
    render("-i", source, "-vn", "-af", filt, "-ar", "48000", "-ac", "2", output)
    return measure(output)

def synthesize_narrator(text, output):
    import edge_tts
    if Path(output).exists():
        raise FileExistsError(output)
    asyncio.run(edge_tts.Communicate(text, **resolve()).save(str(output)))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["speak", "master", "check"])
    parser.add_argument("source")
    parser.add_argument("output", nargs="?")
    a = parser.parse_args()
    if a.action != "check" and not a.output:
        parser.error("Supply an output filename")
    if a.action == "speak":
        synthesize_narrator(a.source, a.output)
    else:
        m = measure(a.source) if a.action == "check" else two_pass_loudnorm(a.source, a.output)
        print(m["input_i"], "LUFS", m["input_tp"], "dBTP")
        if abs(float(m["input_i"]) - SETTINGS["integrated_lufs"]) > .5 or float(m["input_tp"]) > SETTINGS["true_peak_max_dbtp"]:
            raise SystemExit("Mix outside target")
