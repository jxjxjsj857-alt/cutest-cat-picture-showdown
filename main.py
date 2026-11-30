"""Cutest Cat Picture Showdown — entry program.

Writes one AI-generated cat picture to /output/entry.png.

The picture (a tiny cream kitten caught mid-yawn, wedged into a cardboard
box that is barely big enough for it) ships with this repository as
assets/cat.png. This program prepares it for the gate: center-crop to a
square, resize to at most 1024x1024, and save a valid PNG of at most
1 MiB (1,048,576 bytes), shrinking the dimensions until it fits.

Pure standard library plus Pillow (Pillow is only needed locally; the
grader environment provides it — see requirements.txt). No network,
no secrets, no reading outside this repository.
"""

import os
import sys
from pathlib import Path

from PIL import Image

MAX_SIDE = 1024
MAX_BYTES = 1_048_576
SOURCE = Path(__file__).resolve().parent / "assets" / "cat.png"
OUTPUT = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.png"


def prepare(src: Path) -> Image.Image:
    """Center-crop the source to a square and resize to <= MAX_SIDE."""
    img = Image.open(src).convert("RGB")
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    img = img.crop((left, top, left + side, top + side))
    if side > MAX_SIDE:
        img = img.resize((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    return img


def save_fitting(img: Image.Image, out: Path) -> tuple[int, int, int]:
    """Save as PNG, shrinking until it fits the 1 MiB gate."""
    size = img.size[0]
    while True:
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, format="PNG", optimize=True)
        nbytes = out.stat().st_size
        if nbytes <= MAX_BYTES or size <= 256:
            return size, size, nbytes
        size = max(256, size - 128)
        img = img.resize((size, size), Image.LANCZOS)


def main() -> int:
    if not SOURCE.exists():
        print(f"missing bundled picture: {SOURCE}", file=sys.stderr)
        return 1
    img = prepare(SOURCE)
    w, h, nbytes = save_fitting(img, OUTPUT)
    print(f"wrote {OUTPUT} ({w}x{h}, {nbytes} bytes)")
    assert w <= MAX_SIDE and h <= MAX_SIDE and nbytes <= MAX_BYTES
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
