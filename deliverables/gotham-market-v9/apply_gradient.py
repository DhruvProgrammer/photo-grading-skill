"""Separate, deterministic graduated bottom-half darkening. NOT part of the photo-grading skill.

Applied AFTER the skill render (and after optional radial vignette). A smoothstep gradient that
darkens the lower portion to pull bright foreground (e.g. shirt, cooler) toward the dark street.
Top is untouched. Deterministic.
"""
import sys

import numpy as np
from PIL import Image


def gradient(src, dst, strength=0.18, start=0.45, end=1.0):
    im = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32) / 255.0
    h, w = im.shape[:2]
    yy = np.mgrid[0:h, 0:w][0].astype(np.float32) / max(h - 1, 1)      # 0 top, 1 bottom
    t = np.clip((yy - start) / max(end - start, 1e-6), 0.0, 1.0)
    mask = 1.0 - strength * (t * t * (3.0 - 2.0 * t))                  # smoothstep, bottom darkened
    out = np.clip(im * mask[:, :, None], 0.0, 1.0)
    Image.fromarray((out * 255.0 + 0.5).astype(np.uint8)).save(dst)


if __name__ == "__main__":
    gradient(sys.argv[1], sys.argv[2],
             float(sys.argv[3]) if len(sys.argv) > 3 else 0.18,
             float(sys.argv[4]) if len(sys.argv) > 4 else 0.45,
             float(sys.argv[5]) if len(sys.argv) > 5 else 1.0)
