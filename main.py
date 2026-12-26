#!/usr/bin/env python3
"""The Wheel Tracks Stop. The Sock Doesn't.

One wordless picture: a round robot vacuum rears back on a living-room
rug like a gunslinger who has just spotted trouble, its side brush
splayed toward the center like a hand hovering over a holster, sensor
slit narrowed. Across a hard shaft of midday sun stands one lone
cream sock with two red stripes, upright by itself, toe planted, heel
jutting like a defiant jaw, refusing to move. Between them a lint
tumbleweed rolls through the duelling ground; behind the vacuum,
curved clean wheel tracks in the dusty rug pile show it circled
around and stopped dead. No words anywhere; the tracks, the brush-hand
and the sock's planted toe carry the joke.

The picture ships beside this program as entry.jpg (1024x1024 JPEG).
This program validates it against the gate -- whole JPEG, exactly
1024x1024, at most 512 KiB, pinned by sha256 -- and writes it
unchanged to /output/entry.png. Standard library only, no network,
fully deterministic: two runs write byte-identical files.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 512 * 1024
WIDTH = 1024
HEIGHT = 1024
# The gate caps the picture at 1024x1024 and 1 MiB; this entry holds
# itself to the stricter house limits used for every picture entry:
# long side at most 1440, short side at least 800, at most 512 KiB.
MAX_LONG_SIDE = 1440
MIN_SHORT_SIDE = 800
EXPECTED_SHA256 = "d67a04743d9dbe7e3d9d7b7ff57b0f93b66bbf4936e8688f57b8135f649c9d6a"
SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing start-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no start-of-frame segment found")


def validate(data):
    """Check the pinned picture against every gate limit; return (w, h)."""
    if not data:
        raise ValueError("entry.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"expected {WIDTH}x{HEIGHT}, got {width}x{height}")
    if max(width, height) > MAX_LONG_SIDE or min(width, height) < MIN_SHORT_SIDE:
        raise ValueError(
            f"{width}x{height} breaks long<={MAX_LONG_SIDE} / short>={MIN_SHORT_SIDE}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.jpg sha256 {digest} does not match the pinned picture")
    return width, height


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    width, height = validate(data)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
