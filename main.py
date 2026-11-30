#!/usr/bin/env python3
"""Cutest Cat Picture Showdown: crop the bundled cat photo square and write /output/entry.png."""
import os
from PIL import Image

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "cat.png")
MAX_SIDE = 1024
MAX_BYTES = 1024 * 1024


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    img = img.crop((left, top, left + side, top + side))
    if side > MAX_SIDE:
        img = img.resize((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    path = os.path.join(out_dir, "entry.png")
    while True:
        img.save(path, format="PNG", optimize=True)
        if os.path.getsize(path) <= MAX_BYTES:
            break
        new_side = max(1, int(img.size[0] * 0.9))
        img = img.resize((new_side, new_side), Image.LANCZOS)
    print(f"wrote {path} ({img.size[0]}x{img.size[1]}, {os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()
