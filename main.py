#!/usr/bin/env python3
"""Sum up 4 December's world news in one image.

Writes the bundled front-page image to /output/entry.png. The image is
made ahead of time (see build_image.py) and shipped in this repository,
so the program is a plain file copy: no network, no randomness, and two
runs always write the same bytes.

Output directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise
/output. Python 3.13, standard library only.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
