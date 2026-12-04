#!/usr/bin/env python3
"""analyze_image.py — image -> JSON report. Measure, don't eyeball. No vision required.

Phase 1 of the v2 roadmap. **NOT a grading engine**; produces a numeric source report for
correction-first + recipe reconciliation + verify. Uses ONLY Pillow + NumPy (no OpenCV/scikit-learn;
no new dependencies). Does not require `photo-grading`; can pair with it for apply + verify.

CLI: python analyze_image.py <image> [--out report.json] [--max-side 1600]

Honesty: heuristics are labeled; hue null when <5% saturated; circular-median hue; ignore sat<3;
minimum-area skin rule; scene/noise/skin/sky heuristics not guaranteed; can't verify blind; never
download frames; source unmutated. Reinhard/matching etc. NOT here. No measured-target claims.
"""
import argparse, json, math, sys
from pathlib import Path

import numpy as np

try:
    from PIL import Image
except Exception as e:  # pragma: no cover
    print("Pillow required", file=sys.stderr); raise

SCHEMA = "cinematic-reference-lookup/image_report@1"


def srgb_to_lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rgb_to_lab(rgb):
    """sRGB(0-255) -> CIE Lab D65. Returns L(0-100), a, b."""
    lin = srgb_to_lin(rgb.astype(np.float64))
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = lin @ M.T
    white = np.array([0.95047, 1.0, 1.08883])
    t = xyz / white
    f = np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16.0 / 116.0)
    L = 116.0 * f[:, 1] - 16.0
    a = 500.0 * (f[:, 0] - f[:, 1])
    b = 200.0 * (f[:, 1] - f[:, 2])
    return np.stack([L, a, b], axis=1)


def rgb_to_hsv(rgb):
    """sRGB(0-255) -> HSV hue degrees(0-360), sat(0-100), val(0-100). OpenCV hue(0-179)x2 equivalent."""
    x = rgb.astype(np.float64) / 255.0
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    mx = x.max(1); mn = x.min(1); df = mx - mn
    v = mx
    s = np.where(mx > 0, df / np.maximum(mx, 1e-9), 0.0)
    h = np.zeros_like(mx)
    m = (df > 0)
    rm = m & (mx == r); gm = m & (mx == g); bm = m & (mx == b)
    h[rm] = ((g - b)[rm] / df[rm]) % 6
    h[gm] = ((b - r)[gm] / df[gm]) + 2
    h[bm] = ((r - g)[bm] / df[bm]) + 4
    h = (h * 60.0) % 360.0
    return np.stack([h, s * 100.0, v * 100.0], axis=1)


def circular_median_hue(hues):
    """Circular-median via unit-vector averaging (roadmap); returns None if empty."""
    if len(hues) == 0:
        return None
    rad = np.radians(hues)
    ang = math.degrees(math.atan2(np.sin(rad).mean(), np.cos(rad).mean())) % 360.0
    return round(ang, 1)


def kmeans_lab(sample_lab, k=5, iters=25, seed=0):
    """Small deterministic k-means in Lab (no scikit-learn)."""
    rng = np.random.default_rng(seed)
    n = len(sample_lab)
    if n == 0:
        return []
    k = min(k, n)
    centers = sample_lab[rng.choice(n, size=k, replace=False)].copy()
    for _ in range(iters):
        d = ((sample_lab[:, None, :] - centers[None, :, :]) ** 2).sum(2)
        idx = d.argmin(1)
        newc = np.array([sample_lab[idx == j].mean(0) if (idx == j).any() else centers[j] for j in range(k)])
        if np.allclose(newc, centers):
            centers = newc; break
        centers = newc
    d = ((sample_lab[:, None, :] - centers[None, :, :]) ** 2).sum(2)
    idx = d.argmin(1)
    out = []
    total = len(sample_lab)
    for j in range(k):
        pts = sample_lab[idx == j]
        if len(pts) == 0:
            continue
        L = pts[:, 0].mean()
        a = pts[:, 1].mean(); b = pts[:, 2].mean()
        hue = math.degrees(math.atan2(b, a)) % 360.0
        chroma = math.hypot(a, b)
        # HSV-style sat approx from Lab chroma; report Lab hue; saturation 0-100 heuristic
        sat = min(100.0, chroma / max(L, 1.0) * 100.0) if L > 1 else min(100.0, chroma * 100.0)
        out.append({"hue": round(hue, 1), "sat": round(sat, 1), "pct": round(100.0 * len(pts) / total, 1), "L": round(L, 1)})
    out.sort(key=lambda d: -d["pct"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image"); ap.add_argument("--out", default=None); ap.add_argument("--max-side", type=int, default=1600)
    a = ap.parse_args()

    im = Image.open(a.image)
    exif = {}
    try:
        raw = im.getexif()
        for tag, key in ((271, "make"), (272, "model"), (34855, "iso"), (41986, "wb_mode")):
            if tag in raw:
                exif[key] = str(raw.get(tag))
    except Exception:
        exif = {}
    src_mode = im.mode
    W0, H0 = im.size
    im = im.convert("RGB")
    if max(im.size) > a.max_side:
        s = a.max_side / max(im.size); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))))
    arr = np.asarray(im, dtype=np.float64)
    h, w = arr.shape[:2]
    flat = arr.reshape(-1, 3)
    N = len(flat)

    lab = rgb_to_lab(flat); hsv = rgb_to_hsv(flat)
    L = lab[:, 0]; ach = lab[:, 1]; bch = lab[:, 2]
    hue = hsv[:, 0]; sat = hsv[:, 1]

    p1, p5, p50, p95, p99 = (float(np.percentile(L, q)) for q in (1, 5, 50, 95, 99))
    clip_black = float((L < 1.0).mean() * 100.0); clip_white = float((L > 99.0).mean() * 100.0)
    contrast_ratio = (p95 - p5) / 100.0
    mean_sat = float(sat.mean()); sat_spread = float(sat.std())

    # zones: darkest 25% shadows, brightest 25% highlights, rest midtones
    order = np.argsort(L); n = len(L); q = n // 4
    sh_idx = order[:q]; mid_idx = order[q: n - q]; hi_idx = order[n - q:]

    def zone(idx, name):
        sub_sat = sat[idx]; sub_h = hue[idx]; sub_L = L[idx]
        qual = sub_sat >= 3.0
        if qual.sum() < 0.05 * len(idx) or len(idx) == 0:
            hue_val = None
        else:
            hue_val = circular_median_hue(sub_h[qual])
        return {"hue": hue_val, "sat": round(float(np.median(sub_sat)), 1), "luma_mean": round(float(sub_L.mean()), 1), "n": int(len(idx)), "_zone": name}

    shadows = zone(sh_idx, "shadows"); midtones = zone(mid_idx, "midtones"); highlights = zone(hi_idx, "highlights")
    for z in (shadows, midtones, highlights):
        z.pop("_zone", None)

    # cast: mean RGB in midtone zone; R/B vs gray; est kelvin shift + label
    mid_rgb = flat[mid_idx].mean(0)
    mid_r, mid_g, mid_b = (float(mid_rgb[0]), float(mid_rgb[1]), float(mid_rgb[2]))
    gray = (mid_r + mid_g + mid_b) / 3.0 + 1e-9
    r_over_b = (mid_r + 1e-9) / (mid_b + 1e-9)
    # rough: warm if R>B; kelvin shift estimate heuristic
    kelvin_shift = round(6500.0 * (1.0 - r_over_b), 1)
    green_tilt = (mid_g - (mid_r + mid_b) / 2.0) / gray
    if r_over_b > 1.08:
        label = "warm"
    elif r_over_b < 0.92:
        label = "cool"
    elif green_tilt > 0.04:
        label = "green"
    elif green_tilt < -0.04:
        label = "magenta"
    else:
        label = "neutral"
    cast = {"mid_r": round(mid_r, 1), "mid_g": round(mid_g, 1), "mid_b": round(mid_b, 1),
            "kelvin_shift_est": kelvin_shift, "label": label}

    # dominant colors: k-means k=5 in Lab on 200x200 sample
    small = np.asarray(im.resize((min(200, im.width), min(200, im.height))), dtype=np.float64).reshape(-1, 3)
    small_lab = rgb_to_lab(small)
    dominant = kmeans_lab(small_lab, k=5)

    # 36-bin hue histogram (chromatic only)
    chrom = sat >= 3.0
    hist = np.zeros(36)
    if chrom.any():
        bins = np.clip((hue[chrom] / 10.0).astype(int), 0, 35)
        for b in bins:
            hist[b] += 1
        hist = hist / hist.sum()
    hue_hist_36 = [round(float(x), 4) for x in hist]

    # skin: YCrCb range + hue heuristic; require >1.5%
    x = flat / 255.0
    R, G, B = x[:, 0], x[:, 1], x[:, 2]
    Y = 0.299 * R + 0.587 * G + 0.114 * B
    Cr = (R - Y) * 0.713 + 0.5; Cb = (B - Y) * 0.564 + 0.5
    ycrcb = (Cr >= 133 / 255) & (Cr <= 173 / 255) & (Cb >= 77 / 255) & (Cb <= 127 / 255)
    hue_ok = (hue <= 50) & (sat >= 3.0)
    skin_mask = ycrcb & hue_ok
    skin_pct = float(skin_mask.mean() * 100.0)
    skin_present = skin_pct > 1.5
    skin_hue_median = circular_median_hue(hue[skin_mask]) if skin_present else None

    # scene guess heuristic
    mid_luma = p50
    night = mid_luma < 25 and p99 > 70
    # sky: blue, bright, upper third
    third = max(1, h // 3); upper = flat.reshape(h, w, 3)[:third].reshape(-1, 3)
    uh = rgb_to_hsv(upper)
    sky = ((uh[:, 0] >= 180) & (uh[:, 0] <= 250) & (uh[:, 1] >= 20) & (uh[:, 2] >= 50)).mean() * 100.0
    if night:
        scene = "night"
    elif sky > 10:
        scene = "day_outdoor"
    else:
        scene = "interior"

    # texture: Laplacian variance sharpness; noise in flat regions; grain_ok
    gray_img = np.asarray(im.convert("L"), dtype=np.float64)
    lap = (-4 * gray_img + np.roll(gray_img, 1, 0) + np.roll(gray_img, -1, 0) + np.roll(gray_img, 1, 1) + np.roll(gray_img, -1, 1))
    sharpness = float(lap.var())
    hp = gray_img - (np.roll(gray_img, 1, 0) + np.roll(gray_img, -1, 0) + np.roll(gray_img, 1, 1) + np.roll(gray_img, -1, 1)) / 4.0
    noise_est = float(hp.std())
    is_bw = mean_sat < 3.0

    report = {
        "schema": SCHEMA,
        "meta": {"width": W0, "height": H0, "mode": src_mode, "max_side": a.max_side, "exif": exif},
        "tone": {"p1": round(p1, 1), "p5": round(p5, 1), "p50": round(p50, 1), "p95": round(p95, 1), "p99": round(p99, 1),
                 "contrast_ratio": round(contrast_ratio, 3), "clip_black_pct": round(clip_black, 3), "clip_white_pct": round(clip_white, 3)},
        "cast": cast,
        "shadows": shadows, "midtones": midtones, "highlights": highlights,
        "global": {"mean_sat": round(mean_sat, 1), "sat_spread": round(sat_spread, 1)},
        "dominant_colors": dominant,
        "hue_hist_36": hue_hist_36,
        "content": {"skin_pct": round(skin_pct, 2), "skin_present": skin_present, "skin_hue_median": skin_hue_median,
                    "sky_pct": round(sky, 2), "scene": scene, "is_bw": is_bw},
        "texture": {"noise_est": round(noise_est, 3), "sharpness": round(sharpness, 1), "grain_ok": noise_est < 2.0},
        "confidence": "measured",
        "notes": "NumPy+Pillow only; hue degrees 0-360; sat/luma 0-100; hue null if <5% sat>=3; "
                 "circular-median hue; ignore sat<3 for hue; skin/sky/scene/noise/grain heuristics "
                 "(min-area skin>1.5%); not a grade recommendation; can't verify blind; source unmutated.",
    }
    text = json.dumps(report, indent=2)
    if a.out:
        Path(a.out).write_text(text + "\n", encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
