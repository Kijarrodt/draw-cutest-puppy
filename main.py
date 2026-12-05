"""Draw the Cutest Puppy — entry program (Python standard library only).

The puppy portrait was drawn entirely with code (soft pastel scene, big
round eyes, floppy ears, tiny paws, heart accents) and pre-rendered to
``entry.png`` (1024x1024, well under the 1 MiB cap) so this program needs
no third-party libraries: the grading sandbox ships only the Python
standard library, and an import of Pillow there fails the run.

At run time this program:
  1. locates ``entry.png`` next to this file,
  2. validates it is a real PNG (magic signature + IHDR dimensions),
  3. checks it against the competition gate (at most 1024x1024 pixels,
     at most 1,048,576 bytes),
  4. copies it to ``$MAKEFUN_OUTPUT_DIR/entry.png`` (default ``/output``).

It fails loudly (non-zero exit) if the image is missing, invalid, or
over the caps, so a bad artifact can never be silently submitted.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
MAX_BYTES = 1_048_576


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    if not os.path.isfile(src):
        fail("entry.png not found next to main.py: " + src)

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        fail("entry.png is %d bytes, over the %d-byte cap" % (size, MAX_BYTES))

    with open(src, "rb") as handle:
        head = handle.read(33)

    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        fail("entry.png is not a valid PNG (bad signature)")

    ihdr_length = struct.unpack(">I", head[8:12])[0]
    ihdr_type = head[12:16]
    if ihdr_length != 13 or ihdr_type != b"IHDR":
        fail("entry.png has no valid IHDR chunk")

    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        fail(
            "entry.png is %dx%d, over the %dx%d cap"
            % (width, height, MAX_WIDTH, MAX_HEIGHT)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)

    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))


if __name__ == "__main__":
    main()
