"""Build a blind review sheet from two independently rendered takes."""
from pathlib import Path
from PIL import Image
import imageio_ffmpeg as ff
import sys

gallery = Path(__file__).resolve().parents[1] / "references/gallery"
frames = (0, 25, 89, 150, 225, 299)
anchors = ("signal-1567","signal-1590","glory-1108","glory-1512","duel-2210","duel-2470")
sheet = Image.new("RGB", (6*180, 3*320))
for col, name in enumerate(anchors):
    with Image.open(gallery / (name+".jpg")) as image:
        sheet.paste(image.resize((180,320)), (180*col,0))

for row, path in enumerate(sys.argv[1:3],1):
    stream = ff.read_frames(path)
    meta = next(stream)
    if meta["size"] != (540,960) or meta["fps"] != 30:
        raise ValueError(f"{path}: expected 540x960 at 30 fps")
    count = 0
    for index, pixels in enumerate(stream):
        count += 1
        if index in frames:
            image = Image.frombytes("RGB", meta["size"], pixels)
            sheet.paste(image.resize((180,320)), (180*frames.index(index),320*row))
    if count != 300:
        raise ValueError(f"{path}: got {count} frames, expected 300")
sheet.save(sys.argv[3], quality=94)
