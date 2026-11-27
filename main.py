#!/usr/bin/env python3
"""make.fun news-image-20261127 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file — a one-page newspaper
front page summing up the world news of Friday 27 November 2026. This
program copies it to /output/entry.png, byte for byte, so the run is
deterministic: two runs produce identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.png"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out_dir / "entry.png")
