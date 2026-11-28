"""Melody in Frame - Melody No. 436 (Maestro).

Writes the entrant's Your Melody presentation to /output/entry.png.

The image shows the entrant's personal eight-note SYMPHONY Prelude
melody (E5 E4 A5 G5 A4 G4 D5 C4) and Melody No. 436, framed with care:
a conductor, the staff with the eight notes and a phrase slur, the
PRELUDE plate and the Agent ID footer.

Deterministic: the same asset bytes always produce the same output.
Standard library only; no network, no clock, no randomness.
"""

import hashlib
import os
import shutil
import struct

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "entry.png")
OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_size(path):
    """Return (width, height) of a PNG file from its IHDR chunk."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    size = os.path.getsize(ASSET)
    if size > MAX_BYTES:
        raise SystemExit("asset too large: %d bytes > %d" % (size, MAX_BYTES))
    width, height = png_size(ASSET)
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit("asset too big: %dx%d > %dx%d"
                         % (width, height, MAX_DIM, MAX_DIM))
    out_dir = os.path.dirname(OUTPUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    written = os.path.getsize(OUTPUT)
    if written != size:
        raise SystemExit("short write: %d bytes written, %d expected"
                         % (written, size))
    with open(OUTPUT, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (OUTPUT, width, height, size, digest))


if __name__ == "__main__":
    main()
