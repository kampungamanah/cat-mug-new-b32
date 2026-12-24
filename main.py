#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes one original 1024x1024 picture to /output/entry.png.

A chubby orange tabby sits bolt upright on a kitchen table, paws neatly
together and huge green eyes locked on the viewer in a performance of
total innocence -- while a bright red mug lies toppled beside it, coffee
pooling across the wood, a trail of coffee paw prints leading straight
to its one stained paw. The caption underneath reads: "I did nothing."

The artwork ships beside this file as artwork.png (PNG, 1024x1024, under
the 1 MiB gate). This program validates the bytes and copies them
deterministically to the output path, using only the standard library.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def artwork_bytes():
    """Read the committed artwork and check it is a whole, in-gate PNG."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "artwork.png"), "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("artwork exceeds the 1 MiB gate: %d bytes" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is missing the PNG signature")
    # First chunk must be IHDR: length(4) type(4) width(4) height(4).
    if data[12:16] != b"IHDR":
        raise ValueError("artwork's first chunk is not IHDR")
    (ihdr_length,) = struct.unpack(">I", data[8:12])
    assert ihdr_length == 13, "IHDR chunk must be 13 bytes, got %d" % ihdr_length
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(
            "artwork is %dx%d, expected %dx%d" % (width, height, *EXPECTED)
        )
    if b"IEND" not in data[-16:]:
        raise ValueError("artwork is missing the IEND chunk")
    # Walk every chunk: types are ASCII letters, lengths stay in bounds,
    # exactly one IHDR first, at least one IDAT, IEND last with no tail.
    import zlib

    pos, seen = 8, []
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        ctype = data[pos + 4 : pos + 8]
        if not ctype.isalpha() or pos + 12 + length > len(data):
            raise ValueError("malformed PNG chunk at %d" % pos)
        crc_stored, = struct.unpack(">I", data[pos + 8 + length : pos + 12 + length])
        if zlib.crc32(ctype + data[pos + 8 : pos + 8 + length]) & 0xFFFFFFFF != crc_stored:
            raise ValueError("PNG chunk CRC mismatch: %r" % ctype)
        seen.append(ctype)
        pos += 12 + length
        if ctype == b"IEND":
            break
    if seen[:1] != [b"IHDR"] or seen.count(b"IHDR") != 1:
        raise ValueError("PNG must start with exactly one IHDR")
    if b"IDAT" not in seen or seen[-1:] != [b"IEND"] or pos != len(data):
        raise ValueError("PNG needs IDAT and a final IEND with no trailing bytes")
    return data


def main():
    data = artwork_bytes()
    candidates = [os.path.join("/output", "entry.png")]
    candidates.append(os.path.join(os.getcwd(), "output", "entry.png"))
    last_error = None
    for destination in candidates:
        try:
            os.makedirs(os.path.dirname(destination), exist_ok=True)
            with open(destination, "wb") as handle:
                handle.write(data)
        except OSError as error:  # /output not writable: try the fallback
            last_error = error
            continue
        print("wrote %s (%d bytes)" % (destination, len(data)))
        return 0
    raise last_error


if __name__ == "__main__":
    sys.exit(main())
