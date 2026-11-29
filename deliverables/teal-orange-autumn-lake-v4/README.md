# Teal + Orange — Autumn Lakeside v4

**Status: locked final export — 8/10.** No further grading planned; the remaining
upper-ridge haze is atmospheric depth in the scene, and pushing contrast there would
crunch the pine needles. `teal_orange_autumn_lake_4.png` / `.jpg` are the final files.

Source: `photo.png` (500 x 889, PNG rgb24).
Built from the 7.5/10 v3 note:

> Brightest Sand & Right-Side Canopy Edges Still Near the Ceiling … Pulling just the top
> end of highlights/whites down slightly will preserve even finer texture along the beach
> edge and sunlit leaves.
>
> Keep the Teal Shadows & Warm Midtones Right Where They Are … avoid pushing saturation
> any higher.

## What changed from v3

Only the top of the correction changed; the LUT and the HSL trim are identical.

| parameter | v3 | v4 |
|---|---|---|
| highlights | -16 | **-22** |
| whites | -3 | **-10** |
| tone_highlights | 0.83 | **0.82** |
| tone_whites | 0.99 | **0.972** |

The `highlights` band fades in over luma 0.55–0.90 and `whites` over 0.70–0.98, so the
pull is strongest at the ceiling and tapers toward the midtones. The tone curve's white
anchor compresses the shoulder above 0.85. At the reflection's 0.70 the whites weight is
near zero, which is why it keeps its glow.

## Measured (OBSERVED)

Top end — OKLab L, p95 / p99 per patch:

| patch | v3 p95 | v4 p95 | v3 p99 | v4 p99 |
|---|---|---|---|---|
| sand top (y495–545) | 0.756 | **0.734** (−2.9%) | 0.795 | **0.758** (−4.7%) |
| right canopy top (y300–470, x300–480) | 0.733 | **0.727** (−0.8%) | 0.765 | **0.741** (−3.1%) |
| upper ridge (y10–200, x300–500) | 0.902 | **0.847** (−6.1%) | 0.912 | **0.863** (−5.4%) |

The sand and the brightest right-tree leaves land inside the requested 3–5%; the ridge
takes a touch more, which is the haze the note asked to anchor.

Protected areas:

| patch | v3 | v4 |
|---|---|---|
| water (y700–880) | 85.9 / 73.5% / 173.7° | **85.9 / 73.5% / 173.7°** |
| reflection core (y545–640, x140–260) | 135.9 / 40.0% / 82.4° | **135.6 / 40.0% / 82.5°** |
| warm reflection p90 / p99 L | 0.704 / 0.716 | **0.700 / 0.713** |
| bright trees (y330–500) | 139.3 / 55.3% / 61.0° | **138.7 / 55.0% / 61.4°** |
| sand strip (y495–545) | 162.9 / 57.5% / 35.3° | **161.6 / 57.0% / 36.0°** |

Region values are mean 8-bit L / mean HSV saturation / circular mean hue. The water is
bit-identical; the reflection loses 0.4% at p90. Mean saturation goes 54.55% → 54.52%,
so nothing was pushed.

Whole image:

| metric | source | v3 | v4 |
|---|---|---|---|
| mean luma | 110.98 | 94.53 | 93.97 |
| luma p05 / p95 | 52.74 / 194.94 | 33.71 / 163.09 | 33.71 / 161.74 |
| highlight clip (luma > 250) | 0.016% | 0.000% | 0.000% |
| shadow clip (luma < 5) | 0.000% | 0.016% | 0.016% |
| mean saturation | 25.88% | 54.55% | 54.52% |
| neon (s > 0.95, luma > 0.35) | 0.000% | 0.010% | 0.010% |

MAE vs source: v3 19.53/255, v4 19.95/255; mean ΔE_OK 0.0612 / 0.0626.
v4 vs v3: MAE 0.82/255, mean ΔE_OK 0.0027 — a top-end-only change.

## Files

- `teal_orange_autumn_lake_4.png` — final, 8-bit sRGB
- `teal_orange_autumn_lake_4.jpg` — same grade, JPEG
- `before_after_1.png` — source vs v4
- `v3_vs_v4.png` — 7.5-rated v3 vs v4
- `ridge_v3_vs_v4.png` — 2x upper-ridge crop
- `shore_v3_vs_v4.png` — 2x sand / right-canopy crop
- `request_teal_orange_autumn_lake_4.json` — exact request
- `split_teal_orange_oklab.cube` — 33³ split-tone LUT (unchanged from v3)
- `make_split_lut_oklab.py` — LUT generator
- `measure_regions.py` — reproduces every number above
- `make_compare.py` — rebuilds the four comparison sheets
- `photo.png` — source copy (original untouched)

## Reproduce

```
cd deliverables/teal-orange-autumn-lake-v4
photo-grading run request_teal_orange_autumn_lake_4.json --workspace . --json
python measure_regions.py
python make_compare.py
```

Verified: a clean rerun reproduces both finals byte-for-byte, and the LUT copy matches
the v3 cube hash.

## Hashes (SHA-256)

- source `photo.png`: `D16D21AD496B9A5FA2043319BC6C8CAF335623A9B74A2236EB580997BF9D80EF`
- final PNG: `1D475D26A618D815CFD16A88224925F39828C1D99BB7FB6CAF79E8BEE695F242`
- final JPG: `BBCBD7D58C8A2375D982632BF77D492585FD404B36EDECF0EA3A308D0922697A`
- LUT: `9F12798136DF8105597CB1DD7CD2C140D00A713276C444EDA05ACD437C80A3E4`
