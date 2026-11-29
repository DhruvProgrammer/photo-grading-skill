# Teal + Orange — Autumn Lakeside v2

Source: `photo.png` (500 x 889, PNG rgb24). Final: `teal_orange_autumn_lake_2.png` / `.jpg`.
Built from the 6.5/10 v1 feedback: pull the chalky highlights down, deepen the teal shadows,
and make the golden-orange richer.

## What changed from v1

- Highlights -12 → -16, blacks -5 → -6, contrast 4 → 6.
- Tone curve: 0.14 / 0.50 / 0.87 → 0.12 / 0.485 / 0.83, whites 0.995 → 0.99.
  This pulls the pale shoreline trees and the sand strip down and restores separation.
- LUT: stronger teal (a −0.045, b −0.020, k 0.62) and stronger orange
  (a +0.033, b +0.049, k 0.56), chroma cap 0.125.
- HSL trim: orange -12 / +8 / +5, yellow -16 / +6 / +4, green +16.

## Measured (OBSERVED)

| region | v1 | v2 |
|---|---|---|
| water hue / sat | 167.4° / 53.5% | **173.2° / 64.3%** |
| dark forest hue / sat | 143.5° / 52.3% | **140.0° / 55.7%** |
| bright foliage hue / sat | 37.5° / 48.5% | **35.2° / 54.7%** |
| bank hue / sat | 33.3° / 46.1% | **32.3° / 52.1%** |

Bright areas (the washed-out complaint):

| patch | source L / sat | v1 L / sat | v2 L / sat |
|---|---|---|---|
| bright trees | 130.9 / 32.0% | 122.2 / 46.9% | **115.3 / 53.3%** |
| sand strip | 160.3 / 38.4% | 150.7 / 47.6% | **142.4 / 54.0%** |

Whole image: MAE 18.31/255 vs source (v1: 12.01), mean ΔE_OK 0.057 (v1: 0.0371),
v2 vs v1 MAE 6.63 — the change is visible, not a nudge.

| metric | source | v1 | v2 |
|---|---|---|---|
| mean luma | 110.97 | 102.85 | 96.52 |
| luma p05 / p95 | 52.68 / 194.94 | 39.79 / 190.15 | 34.15 / 179.17 |
| highlight clip | 0.668% | 0.382% | 0.067% |
| shadow clip | 0.000% | 0.012% | 0.015% |
| mean saturation | 25.90 | 46.27 | 53.69 |
| neon | 0.004% | 0.325% | 0.362% |

Highlight clipping is essentially gone; the 0.36% neon is scattered dark-forest texture.

## Files

- `teal_orange_autumn_lake_2.png` — final, 8-bit sRGB
- `teal_orange_autumn_lake_2.jpg` — same grade, JPEG
- `before_after_1.png` — source vs v2
- `v1_vs_v2.png` — 6.5-rated v1 vs v2
- `request_teal_orange_autumn_lake_2.json` — exact request
- `split_teal_orange_oklab.cube` — 33³ split-tone LUT
- `make_split_lut_oklab.py` — LUT generator
- `photo.png` — source copy (original untouched)

## Reproduce

```
cd deliverables/teal-orange-autumn-lake-v2
photo-grading run request_teal_orange_autumn_lake_2.json --workspace . --json
```

Verified: a clean rerun reproduces the final PNG byte-for-byte.

## Hashes (SHA-256)

- source `photo.png`: `D16D21AD496B9A5FA2043319BC6C8CAF335623A9B74A2236EB580997BF9D80EF`
- final PNG: `52CBC47156C3763700005C4F59AC7EBD1750CFD149ADFFA9008C073E758F3C8D`
- final JPG: `23C002A91E5194BA3E726679FD84AD8FD92CB0861F46D067BDC3C39F268C7912`
- LUT: `9ED4FF1BE9E69B568D4E804450455682EB3EA70896BB279716D3550965F5F29A`
