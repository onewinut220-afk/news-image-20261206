#!/usr/bin/env python3
"""news-image-20261206: write the day's news image to /output/entry.png.

The entry image is held in this repository (assets/entry.png) and copied
byte-for-byte, so both runs of this program produce identical output.
No network access is used.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
