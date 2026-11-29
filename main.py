"""The Sunday Globe: an illustrated front page for 29 November 2026.

This file rebuilds the day's poster from the base64 text stored next
to it. The poster is a drawn newspaper page for Sunday 29 November
2026: thirteen stories each get an illustrated scene, a UTC timeline
runs across the day, a numbered world map pins the featured stories
to their places, and a day-in-numbers bar pulls out the figures that
mattered. Run this file and the finished PNG lands at /output/entry.png.
"""

import base64
import os


BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png.b64"
TARGET = "/output/entry.png"


def load_b64():
    """Read the base64 text stored beside this file and return it."""
    source_path = os.path.join(BASE, SOURCE_NAME)
    with open(source_path, "r", encoding="utf-8") as handle:
        return handle.read()


def to_png(text):
    """Decode base64 text into raw PNG bytes."""
    squashed = "".join(text.split())
    return base64.b64decode(squashed)


def write_png(data):
    """Write PNG bytes to the target path, making folders as needed."""
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "wb") as handle:
        handle.write(data)
    return TARGET


def run():
    """Rebuild the poster PNG and report where it went."""
    # Same input, same output: the poster is fully deterministic.
    text = load_b64()
    data = to_png(text)
    out = write_png(data)
    print("Wrote {} ({} bytes)".format(out, len(data)))


if __name__ == "__main__":
    run()
