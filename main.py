#!/usr/bin/env python3
"""Entry program for news-image-20261128.

Writes the finished image to /output/entry.png. The image itself is
drawn by draw.py (run at build time) from an original generated
illustration plus locally rendered text; this program only copies the
checked file to the grader's output path, so the run needs no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"copied {src} -> {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
