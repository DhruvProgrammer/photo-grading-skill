# Teal + Orange — Autumn Lakeside

Source: `photo.png` (500 x 889, PNG rgb24). Final: `teal_orange_autumn_lake_1.png` / `.jpg`.
Look: teal water and blue-green forest against a warm orange bank and golden foliage.

## Grade chain (3 ops)

1. `PHOTO_CORRECTION` — neutral WB 6500, exposure 0.0, contrast 4, highlights -12,
   shadows +2, blacks -5, whites -2, vibrance 8, clarity 6, sharpness 10,
   tone curve 0 / 0.14 / 0.50 / 0.87 / 0.995.
2. `PHOTO_LUT_APPLY` — `split_teal_orange_oklab.cube`, strength 1.0.
3. `PHOTO_HSV` — orange hue -10 / sat +6, yellow hue -14 / sat +4, green hue +14.

## Why the LUT

The skill's per-family HSL shift is gated to saturation 0.30–0.50, and this lake sits at
s ≈ 0.28, so HSL-only passes (v1–v7) left the water green. The LUT does the split in OKLab:
it adds teal chroma (a −0.041, b −0.018) below L 0.36 and orange chroma (a +0.026, b +0.040)
above L 0.50, at constant lightness. The muted water gains real teal without crushing the
shadows, and the pale sky stays neutral. `make_split_lut_oklab.py` regenerates the cube.

## Measured (OBSERVED)

| region | before hue / sat | after hue / sat |
|---|---|---|
| water | 148.7° / 27.9% | **167.4° / 53.5%** |
| dark forest | 151.6° / 36.0% | **143.5° / 52.3%** |
| bright foliage | 40.0° / 35.3% | **37.5° / 48.5%** |
| bank | 35.6° / 38.9% | **33.3° / 46.1%** |

Whole image: MAE 12.01/255, mean ΔE_OK 0.0371.

| metric | before | after |
|---|---|---|
| mean luma | 110.97 | 102.85 |
| luma p05 / p95 | 52.68 / 194.94 | 39.79 / 190.15 |
| highlight clip | 0.668% | 0.382% |
| shadow clip | 0.000% | 0.012% |
| mean saturation | 25.90 | 46.27 |
| neon | 0.004% | 0.325% |

Highlight clipping is lower than the source. The 0.325% neon is scattered dark-forest
texture, not flat blocks (0.18% at s > 0.95 and value > 0.35).

## Files

- `teal_orange_autumn_lake_1.png` — final, 8-bit sRGB
- `teal_orange_autumn_lake_1.jpg` — same grade, JPEG
- `before_after_1.png` — labeled side-by-side
- `request_teal_orange_autumn_lake_1.json` — exact request
- `split_teal_orange_oklab.cube` — 33³ split-tone LUT
- `make_split_lut_oklab.py` — LUT generator
- `photo.png` — source copy (original untouched)

## Reproduce

```
cd deliverables/teal-orange-autumn-lake-v1
photo-grading run request_teal_orange_autumn_lake_1.json --workspace . --json
```

Verified: a clean rerun reproduces the final PNG byte-for-byte.

## Hashes (SHA-256)

- source `photo.png`: `D16D21AD496B9A5FA2043319BC6C8CAF335623A9B74A2236EB580997BF9D80EF`
- final PNG: `B9CBE0C2EC8C5661DF421C817E0E85AC89CCEC3FBE66D07108FE3F4E6454A7CD`
- final JPG: `EF85513E090A653527200D1B0A15A87B42B402FE4D337C4A2A26B9F7EF8852D0`
- LUT: `96A4354C68447AC33AE0E318EE2323D0CEC61FF6117F2F41B6C2AF14ED929882`
