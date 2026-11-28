#!/usr/bin/env python3
"""main.py — entrypoint for the news-image-20261127 entry (v1).

Two-stage build: the front page is drawn offline by render.py (Pillow,
DejaVu Serif/Sans) into entry.png, committed next to this file. This
entrypoint is standard library only: it validates entry.png and copies it
to the output directory. No network, no clock, no randomness — two runs
write byte-identical output.

    python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png
                               # (default /output/entry.png)
"""
import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024


def fail(msg):
    print("main.py: " + msg, file=sys.stderr)
    sys.exit(1)


def validate(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG (bad magic)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    # every chunk must be well formed (length + type + data + CRC), and the
    # file must carry at least one IDAT chunk (real image data, not just a
    # header that ends cleanly)
    pos, last, seen_idat = 8, None, False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        if ctype == b"IDAT":
            seen_idat = True
        if pos + 12 + length > len(data):
            fail("entry.png has a truncated %s chunk" % ctype.decode("latin1"))
        crc = zlib.crc32(data[pos + 4:pos + 8 + length]) & 0xFFFFFFFF
        stored = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if crc != stored:
            fail("entry.png has a bad CRC in the %s chunk" % ctype.decode("latin1"))
        last = ctype
        pos += 12 + length
        if ctype == b"IEND":
            break
    if last != b"IEND":
        fail("entry.png does not end with IEND")
    if not seen_idat:
        fail("entry.png has no IDAT chunk (no image data)")
    if pos != len(data):
        fail("entry.png has trailing bytes after IEND")
    return data


def main():
    if not os.path.isfile(SRC):
        fail("entry.png not found next to main.py (run python3 render.py first)")
    data = validate(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    # verify the copy byte for byte
    with open(out_path, "rb") as f:
        copy = f.read()
    if copy != data:
        fail("copy verification failed")
    print("entry.png: 1024x1024, %d bytes, sha256 %s"
          % (len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
