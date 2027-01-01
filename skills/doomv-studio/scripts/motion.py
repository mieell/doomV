"""30 fps exposure sheet and pre-render contact audit. Frames are zero-based."""
import csv
from math import dist, isfinite

KEYS = (0, 24, 30, 58, 76, 80, 90, 110, 138, 180, 206, 224, 248, 270, 298)


def exposure(frame, *, block=False, keys=KEYS, fast=(), impact=None, stop=3, smear=0):
    """Return pose frame, camera frame and whether to draw a separate smear."""
    if frame < 0 or stop not in (2, 3, 4) or smear not in (0, 1, 2):
        raise ValueError("Check frame, hit-stop or smear duration")
    if block:
        return max(k for k in keys if k <= frame), frame, False
    pose = frame - frame % 2
    for start, end in fast:
        if start <= frame < end:
            pose = frame
        elif frame >= end:
            pose = max(pose, end)
    streak = False
    if impact is not None:
        streak = impact - smear <= frame < impact
        if streak:
            pose = frame
        if frame >= impact:
            release = impact + stop
            if frame < release:
                pose = impact
            else:
                pose = max(pose, release)
    return pose, frame, streak


def audit(path, intervals, sample, tolerance):
    """Intervals are (label, start, end-exclusive). sample returns two world markers."""
    if not isfinite(tolerance) or tolerance < 0:
        raise ValueError("Invalid tolerance")
    failures = []
    with open(path, "w", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream)
        writer.writerow(("contact", "frame", "distance", "limit", "failed"))
        for name, start, end in intervals:
            if not 0 <= start < end:
                raise ValueError(name)
            for frame in range(start, end):
                actual, target = sample(name, frame)
                if len(actual) not in (2, 3) or len(actual) != len(target):
                    raise ValueError(f"Missing marker for {name} at {frame}")
                gap = dist(actual, target)
                bad = not isfinite(gap) or gap > tolerance
                writer.writerow((name, frame, gap, tolerance, int(bad)))
                if bad:
                    failures.append((name, frame))
    if failures:
        raise ValueError(f"{len(failures)} failed contact frames: {failures[:8]}. See {path}")
