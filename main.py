#!/usr/bin/env python3
"""Entry point for news-image-20261204.

Writes the pre-rendered front-page image (entry.png, built by compose.py)
to /output/entry.png. Pure Python standard library only: no Pillow, no
network, no randomness — the same bytes are written on every run.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def validate_png(path):
    """Refuse to ship anything that is not a whole, in-limits PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(
            "entry.png is %dx%d, over the %d pixel limit"
            % (width, height, MAX_DIM)
        )
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % size)
    return size


def main():
    if not os.path.isfile(SOURCE):
        sys.stderr.write("missing bundled image: %s\n" % SOURCE)
        raise SystemExit(1)
    size = validate_png(SOURCE)
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if os.path.getsize(DEST) != size:
        raise SystemExit("copied output does not match the source size")


if __name__ == "__main__":
    main()
