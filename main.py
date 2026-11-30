#!/usr/bin/env python3
"""Cutest Cat Picture Showdown: write the bundled cat picture to /output/entry.png.

The picture itself is generated at build time and shipped in the repository
as assets/final.png (921x921 PNG, under the 1 MiB gate). This program only
copies it to the output directory, using the standard library alone: the
grader runs python3 -P -s in a pinned image with no third-party packages.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "final.png")


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, path)
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()
