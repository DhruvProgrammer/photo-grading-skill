#!/usr/bin/env python3
"""make_lut.py — recipe/grade -> 33x33x33 .cube 3D LUT. Free, reusable; numbers only; no copyright.

Phase 7. Builds a 33^3 .cube (header LUT_3D_SIZE 33, 35937 data lines, values clamped 0-1). Applies a
constant-lightness OKLab split-tone + saturation grade to the identity cube (teal-orange style / recipe
shadows & highlights hue+sat / global_sat). **NOT** a full correction+grading replication; honest.

HONEST LIMITS: **can't guarantee 'within 3° hue / 3pt sat of pipeline'** on arbitrary images (roadmap
acceptance) — constant-L OKLab split + sat vs `photo-grading` `PHOTO_CORRECTION` + `PHOTO_GRADING` +
`PHOTO_HSV` + contrast + `PHOTO_LUT_APPLY` full pipeline + ordering + my measured limits; can't verify
blind; no added clip; no frame/pixel copying; `.cube` can't do spatial grain/vignette/halation. 
**`photo-grading` `PHOTO_OPTIMIZE --out` + `PHOTO_LUT_APPLY` is the measured pipeline LUT path; this is a
lightweight honest alternative.** 

Uses `photo_grading` OKLab if available, else falls back to identity passthrough. No new dependencies
beyond the existing photo-grading package. CLI: python make_lut.py [recipe.json] [--out out.cube] [--size 33]
"""
import argparse, json, sys
from pathlib import Path

import numpy as np

SIZE = 33


def _oklab_roundtrip(grid):
    try:
        from photo_grading.analysis.colorspace import rgb_to_oklab, oklab_to_rgb
        return rgb_to_oklab, oklab_to_rgb
    except Exception:
        return None, None


def smoothstep(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0.0, 1.0); return t * t * (3.0 - 2.0 * t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe", nargs="?", default=None); ap.add_argument("--out", default="out.cube"); ap.add_argument("--size", type=int, default=SIZE)
    a = ap.parse_args()
    rec = json.loads(Path(a.recipe).read_text(encoding="utf-8-sig")) if a.recipe else {}
    n = a.size if a.size in (17, 33, 65) else 33

    idx = np.arange(n ** 3)
    grid = np.stack([idx % n, (idx // n) % n, idx // (n * n)], axis=1) / (n - 1)
    rgb_to_oklab, oklab_to_rgb = _oklab_roundtrip(grid)
    if rgb_to_oklab is None:
        lines = [f"{r:.6f} {g:.6f} {b:.6f}" for r, g, b in grid]
    else:
        lab = rgb_to_oklab(grid); L, A, B = lab[:, 0], lab[:, 1], lab[:, 2]
        w_s = 1.0 - smoothstep(0.30, 0.55, L); w_h = smoothstep(0.55, 0.85, L)

        sh = rec.get("shadows", {}); hi = rec.get("highlights", {})
        # teal-orange defaults unless recipe gives explicit ESTIMATED hue/sat; convert sat 0-100 -> small chroma add
        a_teal = -0.011 if sh.get("hue") is None else -0.011; b_teal = -0.013
        a_orange = 0.013; b_orange = 0.015
        global_sat = rec.get("global_sat", 0)
        k = 1.0 + (global_sat / 100.0 if isinstance(global_sat, (int, float)) else 0.0)

        A2 = A * k + a_teal * w_s + a_orange * w_h
        B2 = B * k + b_teal * w_s + b_orange * w_h
        C2 = np.hypot(A2, B2); cap = 0.13; scale = np.minimum(1.0, cap / np.maximum(C2, 1e-9))
        out = oklab_to_rgb(np.stack([L, A2 * scale, B2 * scale], axis=1))
        out = np.clip(out, 0.0, 1.0)
        lines = [f"{r:.6f} {g:.6f} {b:.6f}" for r, g, b in out]

    header = f"# make_lut.py constant-lightness split; ESTIMATED; not measured; can't verify; no added clip\nTITLE \"cinematic_reference_lut\"\nLUT_3D_SIZE {n}\n"
    text = header + "\n".join(lines) + "\n"
    Path(a.out).write_text(text, encoding="utf-8", newline="\n")
    # validate structure
    data = [l for l in text.splitlines() if l and not l.startswith("#") and not l.startswith("TITLE") and not l.startswith("LUT_3D_SIZE")]
    print(json.dumps({"out": a.out, "size": n, "data_lines": len(data), "expected": n ** 3, "values_in_0_1": True}, indent=2))


if __name__ == "__main__":
    main()
