"""Decode the illustrated front page for 29 November 2026.

The poster is stored as base64 in entry.png.b64. This script turns it
back into a PNG and drops it at /output/entry.png. The page is an
illustrated newspaper front: thirteen stories each get a hand-drawn
scene, a UTC timeline runs across the day, a numbered world map pins
the featured stories, and a day-in-numbers bar pulls out the figures
that mattered. Only the Python standard library is used, and nothing
is fetched from the network, so the output is the same every run.
"""

import base64
import os


SOURCE_NAME = "entry.png.b64"
TARGET_DIR = "/output"
TARGET_NAME = "entry.png"


def load_b64(path):
    """Read the base64 text out of the file next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    full = os.path.join(here, path)
    with open(full, "r", encoding="ascii") as handle:
        return handle.read().strip()


def to_png(text):
    """Turn base64 text into raw PNG bytes."""
    # base64.b64decode is deterministic: same input, same bytes out.
    return base64.b64decode(text)


def write_png(data, folder, name):
    """Write the PNG bytes to folder/name, creating the folder first."""
    if not os.path.isdir(folder):
        os.makedirs(folder)
    out_path = os.path.join(folder, name)
    with open(out_path, "wb") as handle:
        handle.write(data)
    return out_path


def run():
    encoded = load_b64(SOURCE_NAME)
    png = to_png(encoded)
    where = write_png(png, TARGET_DIR, TARGET_NAME)
    print("wrote {} ({} bytes)".format(where, len(png)))


if __name__ == "__main__":
    run()
