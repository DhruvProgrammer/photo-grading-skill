"""OKLab split-tone LUT: additive teal chroma in shadows, orange in highlights,
plus a targeted pale-warm rolloff (bright silver-gold canopies and sand gain body
without dimming the midtone water reflection).

Hue rotation cannot add chroma to the muted lake water; this LUT adds a/b offsets in OKLab
at constant lightness, so shadows gain real teal without crushing or shifting luma. Written
in the skill's cube convention and applied through PHOTO_LUT_APPLY.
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
# OKLab additive targets (a, b). Teal h~203 C~0.057, orange h~57 C~0.055.
TEAL = np.array([-0.045, -0.020])
ORANGE = np.array([0.033, 0.049])
K_SHADOW = 0.62
K_HIGHLIGHT = 0.56
CHROMA_MAX = 0.125

# Bright pale-warm rolloff: hue 55-105 deg, L 0.70-0.84. Pulls the chalky canopies/sand
# down ~19/255, adds chroma, and rotates them ~10 deg toward orange; the water reflection
# (L <= 0.74, top 1%) stays.
PALE_L = 0.075
PALE_C = 0.018
PALE_WINDOW = (0.70, 0.84)
PALE_HUE = (45.0, 60.0, 95.0, 115.0)   # fade in 45-60, fade out 95-115
PALE_HUE_SHIFT = 10.0                   # degrees toward orange for the pale-warm band


def main(out_dir: str) -> None:
    n = SIZE
    idx = np.arange(n ** 3)
    grid = np.stack([idx % n, (idx // n) % n, idx // (n * n)], axis=1) / (n - 1)
    lab = rgb_to_oklab(grid)
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]

    ws = (1.0 - smoothstep(0.36, 0.58, L)) * smoothstep(0.02, 0.10, L)
    wh = smoothstep(0.50, 0.66, L) * (1.0 - smoothstep(0.84, 0.94, L))

    a2 = a + TEAL[0] * K_SHADOW * ws + ORANGE[0] * K_HIGHLIGHT * wh
    b2 = b + TEAL[1] * K_SHADOW * ws + ORANGE[1] * K_HIGHLIGHT * wh
    C = np.hypot(a2, b2)
    scale = np.minimum(1.0, CHROMA_MAX / np.maximum(C, 1e-9))
    a2 *= scale
    b2 *= scale

    # targeted bright pale-warm rolloff
    hue = np.degrees(np.arctan2(b2, a2)) % 360.0
    win = smoothstep(PALE_HUE[0], PALE_HUE[1], hue) * (1.0 - smoothstep(PALE_HUE[2], PALE_HUE[3], hue))
    w_pale = smoothstep(*PALE_WINDOW, L) * win * smoothstep(0.015, 0.04, np.hypot(a2, b2))
    L2 = L - PALE_L * w_pale
    C2 = np.hypot(a2, b2) + PALE_C * w_pale
    hue2 = np.radians(hue - PALE_HUE_SHIFT * w_pale)
    a3 = C2 * np.cos(hue2)
    b3 = C2 * np.sin(hue2)

    out = oklab_to_rgb(np.stack([L2, a3, b3], axis=1))
    lines = [f"{r:.6f} {g:.6f} {bb:.6f}" for r, g, bb in out]
    path = write_cube("split_teal_orange_oklab", SIZE, "PHOTO_SPLIT_TEAL_ORANGE_OKLAB", lines, out_dir)
    print(path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
