"""Create 2 fps pages and consecutive frame proofs from a constant-rate DOOMV cut."""
import argparse
import json
from pathlib import Path
import re

import cv2
import numpy as np


def brief_cues(path, limit_ms):
    blocks = re.split(r"\n[ \t]*\n+", path.read_text(encoding="utf-8-sig").strip())
    flagged = []
    for block in blocks:
        lines = block.splitlines()
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError(f"Invalid SRT cue: {block[:80]}")
        times = re.findall(r"(\d+):(\d\d):(\d\d)[,.](\d{3})", lines[1])
        start, end = [((int(h)*60 + int(m))*60 + int(s))*1000 + int(ms)
                      for h, m, s, ms in times]
        if end <= start:
            raise ValueError(f"Nonpositive duration at cue {lines[0]}")
        if end - start < limit_ms:
            flagged.append(dict(cue=lines[0], start_ms=start, duration_ms=end-start,
                                text=" ".join(lines[2:])))
    return dict(count=len(blocks), review_below_ms=limit_ms, review=flagged)


def write_image(path, image):
    if not cv2.imwrite(str(path), image):
        raise OSError(f"Could not write {path}")


def write_page(out, page, tiles):
    columns = 5
    while len(tiles) % columns:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i+columns]) for i in range(0, len(tiles), columns)]
    write_image(out / f"review_{page:03}.jpg", np.vstack(rows))
    tiles.clear()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="New review folder")
    parser.add_argument("--at", type=int, nargs="+", default=[], help="Zero-based frame numbers")
    parser.add_argument("--radius", type=int, default=4, help="Extra frames on each side")
    parser.add_argument("--srt", type=Path)
    parser.add_argument("--brief-ms", type=int, default=800, help="Review prompt only")
    args = parser.parse_args()
    if args.radius < 0 or args.brief_ms <= 0:
        parser.error("Use a nonnegative radius and positive caption threshold")
    report = {"video": str(args.video.resolve()), "samples": [], "detail_frames": []}
    if args.srt:
        report["captions"] = brief_cues(args.srt, args.brief_ms)
    cap = cv2.VideoCapture(str(args.video))
    try:
        measured_fps = cap.get(cv2.CAP_PROP_FPS)
        fps = round(measured_fps)
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if fps not in (30, 60) or abs(measured_fps - fps) > 0.01 or total <= 0:
            parser.error("Expected a readable 30 or 60 fps constant-rate studio export")
        if any(f < 0 or f >= total for f in args.at):
            parser.error(f"Select frames in 0..{total-1}")
        detail = {i for f in args.at
                  for i in range(max(0, f-args.radius), min(total, f+args.radius+1))}
        args.out.mkdir(parents=True, exist_ok=False)
        report.update(fps=fps, frame_count=total)
        tiles, page = [], 1
        for i in range(total):
            if not cap.grab():
                raise RuntimeError(f"Decode stopped at frame {i}")
            sample = i % int(fps/2) == 0
            if not sample and i not in detail:
                continue
            ok, frame = cap.retrieve()
            if not ok:
                raise RuntimeError(f"Cannot read frame {i}")
            if i in detail:
                write_image(args.out / f"frame_{i:06}.png", frame)
                report["detail_frames"].append(i)
            if sample:
                h, w = frame.shape[:2]
                tile = cv2.resize(frame, (240, round(240*h/w)), interpolation=cv2.INTER_AREA)
                tile = cv2.copyMakeBorder(tile, 0, 24, 0, 0, cv2.BORDER_CONSTANT)
                cv2.putText(tile, f"f{i}   {i/fps:.2f}s", (5, len(tile)-6),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                tiles.append(tile)
                report["samples"].append(i)
                if len(tiles) == 20:
                    write_page(args.out, page, tiles)
                    page += 1
        if tiles:
            write_page(args.out, page, tiles)
    finally:
        cap.release()
    (args.out / "review.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Prepared {len(report['samples'])} samples and {len(detail)} native frames for review.")


if __name__ == "__main__":
    main()
