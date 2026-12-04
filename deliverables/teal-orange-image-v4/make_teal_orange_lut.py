"""Teal-orange split LUT: steel-teal/cyan shadows + orange highlights.

Additive OKLab offsets at constant lightness; no hue rotation (nothing crosses magenta).
Chroma kept ~full; applied via PHOTO_LUT_APPLY. 33^3.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))  # photo-grading-skill repo

from photo_grading.buildlut import write_cube
from photo_grading.analysis.colorspace import rgb_to_oklab, oklab_to_rgb


def smoothstep(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


SIZE = 33
K = 1.0
A_TEAL, B_TEAL = -0.012, -0.002      # shadows -> steel teal (~hue 195-205, not blue)
A_ORANGE, B_ORANGE = 0.013, 0.015    # highlights -> orange (~hue 45-60)
C_MAX = 0.13

def main(out_dir: str) -> None:
    n = SIZE
    idx = np.arange(n ** 3)
    grid = np.stack([idx % n, (idx // n) % n, idx // (n * n)], axis=1) / (n - 1)
    lab = rgb_to_oklab(grid)
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]

    w_s = 1.0 - smoothstep(0.30, 0.55, L)   # shadow weight
    w_h = smoothstep(0.55, 0.85, L)         # highlight weight

    a2 = a * K + A_TEAL * w_s + A_ORANGE * w_h
    b2 = b * K + B_TEAL * w_s + B_ORANGE * w_h
    C2 = np.hypot(a2, b2)
    scale = np.minimum(1.0, C_MAX / np.maximum(C2, 1e-9))
    out = oklab_to_rgb(np.stack([L, a2 * scale, b2 * scale], axis=1))

    lines = [f"{r:.6f} {g:.6f} {bb:.6f}" for r, g, bb in out]
    path = write_cube("teal_orange", SIZE, "PHOTO_TEAL_ORANGE", lines, out_dir)
    print(path)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
