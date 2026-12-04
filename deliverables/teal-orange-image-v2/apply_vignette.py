"""Separate, deterministic edge-vignette post-pass. NOT part of the photo-grading skill chain.

The photo-grading skill has no spatial/vignette operation; this applies a subtle radial edge
darkening AFTER the skill render. Center is untouched; only edges are slightly darkened.
"""
import sys

import numpy as np
from PIL import Image


def vignette(src, dst, strength=0.35, inner=0.45, outer=1.45):
    im = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32) / 255.0
    h, w = im.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = (w - 1) / 2.0, (h - 1) / 2.0
    r = np.sqrt(((xx - cx) / (w / 2.0)) ** 2 + ((yy - cy) / (h / 2.0)) ** 2)  # 0 center, ~1 edge
    t = np.clip((r - inner) / (outer - inner), 0.0, 1.0)
    mask = 1.0 - strength * (t * t * (3.0 - 2.0 * t))                          # smoothstep falloff
    out = np.clip(im * mask[:, :, None], 0.0, 1.0)
    Image.fromarray((out * 255.0 + 0.5).astype(np.uint8)).save(dst)


if __name__ == "__main__":
    vignette(sys.argv[1], sys.argv[2],
             float(sys.argv[3]) if len(sys.argv) > 3 else 0.35,
             float(sys.argv[4]) if len(sys.argv) > 4 else 0.45,
             float(sys.argv[5]) if len(sys.argv) > 5 else 1.45)
