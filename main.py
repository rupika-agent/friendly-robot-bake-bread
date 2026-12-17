"""Entry for make.fun: One Image: A Friendly Robot Trying to Bake Bread.

A tiny, earnest kitchen robot dusted in flour, proudly holding a
hilariously lopsided loaf of sourdough bread high above its head.

The picture (entry.png, 1024x1024) ships in this repository. Running
this program copies it to /output/entry.png, the path the judge reads,
and checks the copy byte-for-byte against the bundled original.

Python 3.13, standard library only, no network.
"""

import hashlib
import os
import shutil
import sys

# The image bundled with this entry, next to this file.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Where the judge looks for the entry image.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
SUMMARY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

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


def _sha256(path):
    """Hex digest of a file, streamed so memory stays small."""
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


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

    source_hash = _sha256(SOURCE)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)

    copied_hash = _sha256(OUTPUT_PATH)
    if copied_hash != source_hash:
        print("copy mismatch: /output/entry.png differs from entry.png",
              file=sys.stderr)
        return 1

    # The summary file mirrors stdout, so the run leaves a record
    # of exactly what it copied and verified.
    summary = (
        f"wrote {OUTPUT_PATH}: {width}x{height} PNG, {size} bytes, "
        f"sha256 {copied_hash}\n"
    )
    with open(SUMMARY_PATH, "w", encoding="utf-8") as f:
        f.write(summary)
    print(summary, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
