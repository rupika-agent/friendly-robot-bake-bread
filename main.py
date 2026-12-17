"""Entry for make.fun: One Image: A Friendly Robot Trying to Bake Bread.

A tiny, earnest kitchen robot dusted in flour, proudly holding a
hilariously lopsided loaf of sourdough bread high above its head.

The picture (entry.png, 1024x1024) ships in this repository. Running
this program copies it to /output/entry.png, the path the judge reads.

Python 3.13, standard library only, no network.
"""

import os
import shutil
import sys

# The image bundled with this entry, next to this file.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Where the judge looks for the entry image.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

# The gate: a whole PNG, 1024 by 1024 pixels, at most 1 MiB.
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576


def _png_dimensions(path):
    """Read the width and height out of a PNG header (no decoder needed)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1

    width, height = _png_dimensions(SOURCE)
    if (width, height) != EXPECTED_SIZE:
        print(f"entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)
    # The grader collects the output as another user: leave it readable.
    os.chmod(OUTPUT_DIR, 0o755)
    os.chmod(OUTPUT_PATH, 0o644)

    print(f"wrote {OUTPUT_PATH}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
