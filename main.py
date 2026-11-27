"""News-image entry: sum up 26 November 2026 world news in one image.

The image is the entry.png beside this file, drawn for this competition
(front page: date banner plus six panels, one per story).
The program copies it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Standard library only, no network. Both runs write the same bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
IMAGE = HERE / "entry.png"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, OUT / "entry.png")


if __name__ == "__main__":
    main()
