#!/usr/bin/env python3
"""news-image-20261127 entry point (standard library only).

Runs draw.py (PIL) to render entry.png, then copies it to
$OUTPUT_DIR/entry.png, or /output/entry.png when OUTPUT_DIR is unset.
No network, no randomness, no timestamps.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    draw_py = os.path.join(HERE, "draw.py")
    subprocess.run([sys.executable, draw_py], check=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    src = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    print("copied", src, "->", dst)


if __name__ == "__main__":
    main()
