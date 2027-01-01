"""Write locally transcribed captions in SubRip format."""

import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def timestamp(milliseconds: int) -> str:
    whole_seconds, milliseconds = divmod(milliseconds, 1000)
    minutes, seconds = divmod(whole_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Video or audio file")
    parser.add_argument("output", type=Path, help="Path for a new .srt file")
    parser.add_argument("--language", help="Spoken language code, auto-detected by default")
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input file does not exist: {args.input}")
    if args.output.suffix.lower() != ".srt":
        parser.error("Output must have an .srt extension.")
    if not args.output.parent.is_dir():
        parser.error(f"Output directory does not exist: {args.output.parent}")
    if args.output.exists():
        parser.error(f"Output already exists: {args.output}")

    model_dir = Path(__file__).resolve().parent / ".cache" / "models"
    model = WhisperModel("base", device="cpu", compute_type="int8", download_root=str(model_dir))
    segments, info = model.transcribe(
        str(args.input), language=args.language, vad_filter=True, word_timestamps=True
    )
    duration = round(info.duration * 1000)
    cues = []
    for segment in segments:
        words = segment.words or []
        first = 0
        for index, word in enumerate(words, start=1):
            gap = words[index].start - word.end if index < len(words) else float("inf")
            sentence_end = word.word.rstrip().endswith((".", "!", "?", "。", "！", "？"))
            if index - first < 8 and gap < 0.35 and not sentence_end:
                continue

            start = max(0, round(words[first].start * 1000))
            end = min(duration, round(word.end * 1000))
            caption = "".join(part.word for part in words[first:index]).strip()
            first = index
            if caption and end > start:
                timings = f"{timestamp(start)} --> {timestamp(end)}"
                cues.append(f"{len(cues) + 1}\n{timings}\n{caption}\n\n")

    if not cues:
        parser.exit(1, "No speech detected.\n")
    with args.output.open("x", encoding="utf-8") as output:
        output.writelines(cues)
    print(f"Wrote {len(cues)} captions ({info.language}) to {args.output}")


if __name__ == "__main__":
    main()
