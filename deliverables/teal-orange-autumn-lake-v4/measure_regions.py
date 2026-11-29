"""Region and whole-image measurements for the teal-orange v4 review.

Run from the deliverable folder: python measure_regions.py
Reports the same numbers used in README.md so the table is reproducible.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from photo_grading.analysis.colorspace import oklab_to_oklch, rgb_to_oklab

ROOT = Path(__file__).resolve().parent
PATCHES = {
    "water": (700, 880, 0, 500),
    "dark forest": (80, 260, 0, 500),
    "bright foliage": (380, 470, 0, 500),
    "bank": (505, 535, 0, 500),
    "bright trees": (330, 500, 0, 500),
    "sand strip": (495, 545, 0, 500),
    "reflection core": (545, 640, 140, 260),
}
# The chalky patches named in the 7/10 note; p90 OKLab L over chromatic pixels.
PALE = {
    "pale canopy left": (340, 470, 20, 200),
    "pale canopy right": (300, 470, 300, 480),
    "sand band": (495, 540, 0, 500),
}
# The top end the 7.5/10 note asked to tame; p95 / p99 OKLab L.
TOP = {
    "sand top": (495, 545, 0, 500),
    "right canopy top": (300, 470, 300, 480),
    "upper ridge": (10, 200, 300, 500),
}


def load(name):
    return np.asarray(Image.open(ROOT / name).convert("RGB"), dtype=np.float32) / 255.0


def hsv(im):
    mx, mn = im.max(2), im.min(2)
    df = mx - mn
    s = np.where(mx > 0, df / np.maximum(mx, 1e-6), 0.0)
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    h = np.zeros_like(mx)
    m = (mx == r) & (df > 0)
    h[m] = ((g - b)[m] / df[m]) % 6
    m = (mx == g) & (df > 0)
    h[m] = ((b - r)[m] / df[m]) + 2
    m = (mx == b) & (df > 0)
    h[m] = ((r - g)[m] / df[m]) + 4
    return h * 60, s


def circular_mean_deg(h):
    rad = np.radians(h)
    return float(np.degrees(np.arctan2(np.sin(rad).mean(), np.cos(rad).mean())) % 360)


def report(im):
    lch = oklab_to_oklch(rgb_to_oklab(im))
    L, C, H = lch[:, :, 0], lch[:, :, 1], lch[:, :, 2]
    hue, sat = hsv(im)
    luma = 0.2126 * im[:, :, 0] + 0.7152 * im[:, :, 1] + 0.0722 * im[:, :, 2]
    rows = {}
    for name, (y0, y1, x0, x1) in PATCHES.items():
        c = im[y0:y1, x0:x1]
        rows[name] = (
            round(float(L[y0:y1, x0:x1].mean() * 255), 1),
            round(float(sat[y0:y1, x0:x1].mean() * 100), 1),
            round(circular_mean_deg(hue[y0:y1, x0:x1]), 1),
        )
    pale = {}
    for name, (y0, y1, x0, x1) in PALE.items():
        m = C[y0:y1, x0:x1] > 0.012
        pale[name] = round(float(np.percentile(L[y0:y1, x0:x1][m], 90)), 3)
    top = {}
    for name, (y0, y1, x0, x1) in TOP.items():
        top[name] = [round(float(np.percentile(L[y0:y1, x0:x1], q)), 3) for q in (95, 99)]
    warm = (H < 100) & (C > 0.06)
    refl = L[540:720][warm[540:720]]
    whole = {
        "mean luma": round(float(luma.mean() * 255), 2),
        "luma p05": round(float(np.percentile(luma, 5) * 255), 2),
        "luma p95": round(float(np.percentile(luma, 95) * 255), 2),
        "highlight clip %": round(float((luma > 250 / 255).mean() * 100), 3),
        "shadow clip %": round(float((luma < 5 / 255).mean() * 100), 3),
        "mean saturation %": round(float(sat.mean() * 100), 2),
        "neon %": round(float(((sat > 0.95) & (luma > 0.35)).mean() * 100), 3),
        "warm reflection L p90": round(float(np.percentile(refl, 90)), 3),
        "warm reflection L p99": round(float(np.percentile(refl, 99)), 3),
    }
    return rows, pale, top, whole


def main():
    files = {
        "source": ROOT / "photo.png",
        "v4": ROOT / "teal_orange_autumn_lake_4.png",
    }
    v3 = ROOT.parent / "teal-orange-autumn-lake-v3" / "teal_orange_autumn_lake_3.png"
    if v3.exists():
        files["v3"] = v3
    ims = {k: load(v) for k, v in files.items()}
    for k, im in ims.items():
        rows, pale, top, whole = report(im)
        print(f"== {k}")
        print("L / sat / hue")
        for name, val in rows.items():
            print(f"  {name:16s} {val[0]:6.1f}  {val[1]:5.1f}%  {val[2]:6.1f}")
        print("  pale p90 L:", pale)
        print("  top p95/p99 L:", top)
        print(" ", whole)

    ref = ims["source"]
    for k in files:
        if k == "source":
            continue
        mae = float(np.abs(ims[k] - ref).mean() * 255)
        de = float(np.linalg.norm((rgb_to_oklab(ims[k]) - rgb_to_oklab(ref)).reshape(-1, 3), axis=1).mean())
        print(f"{k} vs source: MAE {mae:.2f}/255  mean dE_OK {de:.4f}")
    if "v3" in ims:
        mae43 = float(np.abs(ims["v4"] - ims["v3"]).mean() * 255)
        de43 = float(np.linalg.norm((rgb_to_oklab(ims["v4"]) - rgb_to_oklab(ims["v3"])).reshape(-1, 3), axis=1).mean())
        print(f"v4 vs v3: MAE {mae43:.2f}/255  mean dE_OK {de43:.4f}")


if __name__ == "__main__":
    main()
