#!/usr/bin/env python3
"""news-image-20261129 entry: copies the pre-drawn entry.png to the output dir.

Standard library only, no network, deterministic: the output is a byte copy
of the image beside this file. The image itself was drawn programmatically
(Python PIL, DejaVu fonts) at build time from the real news of Sunday
29 November 2026; see README.md.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_size(path):
    """Width/height from a PNG IHDR, or None when the file is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def check_limits(path):
    """Warn on stderr for each gate limit the image is past; [] when within."""
    size = os.path.getsize(path)
    found = []
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    dims = png_size(path)
    if dims is None:
        found.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_DIM or dims[1] > MAX_DIM:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_DIM}x{MAX_DIM})")
    return found


HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"wrote {DST} ({os.path.getsize(DST)} bytes)", file=sys.stderr)
for line in check_limits(DST):
    print(line, file=sys.stderr)
