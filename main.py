#!/usr/bin/env python3
"""Turn the bundled front page back into a PNG image.

The 29 November 2026 newspaper poster is stored in this repository as
plain base64 text (entry.png.b64). This script reads that text, decodes
it, and writes the resulting image to /output/entry.png.

Illustrated edition: 13 drawn scenes, a UTC timeline, a numbered
world map and a day-in-numbers bar.

Only the Python standard library is used. No network access is needed.
"""

import base64
import hashlib
import os
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
ENCODED_FILE = os.path.join(HERE, "entry.png.b64")
OUTPUT_FILE = "/output/entry.png"


def load_text(path):
    with open(path, "r", encoding="ascii") as handle:
        return handle.read().strip()


def decode_image(text):
    return base64.b64decode(text)


def write_image(data, path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)


def run():
    # Exit 1 when the encoded poster is absent, so a failed run is loud.
    # The decoded bytes are the whole poster; nothing else is generated.
    if not os.path.isfile(ENCODED_FILE):
        print("missing input file: " + ENCODED_FILE, file=sys.stderr)
        return 1
    image = decode_image(load_text(ENCODED_FILE))
    write_image(image, OUTPUT_FILE)
    digest = hashlib.sha256(image).hexdigest()
    print("wrote {} ({} bytes, sha256 {})".format(OUTPUT_FILE, len(image), digest))
    return 0


if __name__ == "__main__":
    sys.exit(run())
