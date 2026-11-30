"""Entrypoint for news-image-20261129 (FINAL full-day edition).

Copies the pre-rendered entry.png (drawn by compose_image.py) into the
make.fun output directory. Falls back to the current directory when
/output cannot be created, and fails loudly if the image is missing.
"""
import os
import shutil
import sys


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.exists(src):
        sys.exit(f"entry.png not found next to main.py: {src}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.getcwd()
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print(f"copied entry.png -> {out_dir}")


if __name__ == "__main__":
    main()
