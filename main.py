#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Writes one original picture of a kitten to /output/entry.png: a fluffy
white kitten in a tiny knitted green frog hat, huge blue eyes looking
straight at the camera, a small pink tongue blep, and one paw raised
with pink toe beans showing, against a clean mint background.

The picture bytes live in this repository as cat.png (1024x1024 PNG).
The program copies them byte for byte to the output path, so two runs
always write identical bytes. Standard library only, no network.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.png"
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def main() -> None:
    picture = SOURCE.read_bytes()
    if not picture.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("cat.png is not a PNG image")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "wb") as out:
        out.write(picture)


if __name__ == "__main__":
    main()
