"""Gotham split LUT: cool steel-teal across the neutral image, muted amber reserved for the
warm signage, heavy desaturation elsewhere. Additive OKLab offsets at constant lightness;
no hue rotation, so reds never cross through magenta.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from photo_grading.buildlut import write_cube
from photo_grading.analysis.colorspace import rgb_to_oklab, oklab_to_rgb


def smoothstep(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


SIZE = 33
K_COOL = 0.20          # chroma retained outside the warm band
K_WARM = 0.66          # chroma retained on amber/red signage
WARM_HUE = (8.0, 30.0, 88.0, 118.0)
# steel blue-teal (hue ~240), muted sodium amber (hue ~51)
A_COOL, B_COOL = -0.006, -0.011
A_WARM, B_WARM = 0.009, 0.012
A_DEEP, B_DEEP = -0.006, -0.008     # extra teal in the deep shadows
C_MAX = 0.090


def main(out_dir: str) -> None:
    n = SIZE
    idx = np.arange(n ** 3)
    grid = np.stack([idx % n, (idx // n) % n, idx // (n * n)], axis=1) / (n - 1)
    lab = rgb_to_oklab(grid)
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]
    C = np.hypot(a, b)
    hue = np.degrees(np.arctan2(b, a)) % 360.0

    warm = smoothstep(WARM_HUE[0], WARM_HUE[1], hue) * (1.0 - smoothstep(WARM_HUE[2], WARM_HUE[3], hue))
    cool = 1.0 - warm
    k = K_COOL + (K_WARM - K_COOL) * warm

    w_s = 1.0 - smoothstep(0.30, 0.58, L)
    w_h = smoothstep(0.58, 0.86, L)

    cool_w = cool * (0.60 + 0.40 * w_s)
    warm_w = warm * (0.55 + 0.45 * w_h)

    a2 = a * k + A_COOL * cool_w + A_WARM * warm_w + A_DEEP * w_s
    b2 = b * k + B_COOL * cool_w + B_WARM * warm_w + B_DEEP * w_s
    C2 = np.hypot(a2, b2)
    scale = np.minimum(1.0, C_MAX / np.maximum(C2, 1e-9))
    out = oklab_to_rgb(np.stack([L, a2 * scale, b2 * scale], axis=1))

    lines = [f"{r:.6f} {g:.6f} {bb:.6f}" for r, g, bb in out]
    path = write_cube("gotham_split", SIZE, "PHOTO_GOTHAM_SPLIT", lines, out_dir)
    print(path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
