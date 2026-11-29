# Teal + Orange — Autumn Lakeside v3

Source: `photo.png` (500 x 889, PNG rgb24). Final: `teal_orange_autumn_lake_3.png` / `.jpg`.
Built from the 7.0/10 v2 note:

> pull the Highlights or Bright/Pale Greens down by just a few points on those
> silver-green shoreline trees and sandy bank so they hold a little more body
> without losing the glowing center reflection.

## What changed from v2

The correction, the teal/orange split and the HSL trim are unchanged. The only new
term is a pale-warm rolloff inside the LUT:

- window: OKLab hue 60–95° (fades in 45–60, out 95–115), L from 0.70 to 0.84,
  gated to chroma > 0.015–0.04 so the neutral tent and sky are untouched;
- full weight lowers L by 0.075 (≈19/255), adds 0.018 chroma, and rotates hue 10°
  toward orange.

The L ramp starts at 0.70, so the water reflection (p90 L 0.71) sits at the very
bottom of the window and keeps its glow, while the silver-green canopies and sand
(L 0.77–0.82) take the full pull.

## Measured (OBSERVED)

Chalky patches the note named — p90 OKLab L over chromatic pixels (C > 0.012):

| patch | v2 | v3 | change |
|---|---|---|---|
| pale canopy, left shore | 0.768 | **0.721** | −12/255 |
| pale canopy, right shore | 0.776 | **0.725** | −13/255 |
| sand band | 0.815 | **0.741** | −19/255 |
| warm reflection (p90) | 0.710 | **0.704** | −2/255 |

Region check — mean 8-bit L / mean HSV saturation / circular mean hue:

| patch | v2 | v3 |
|---|---|---|
| water (y700–880) | 85.9 / 73.5% / 173.7° | **85.9 / 73.5% / 173.7°** |
| bright trees (y330–500) | 142.4 / 53.3% / 62.3° | **139.3 / 55.3% / 61.0°** |
| sand strip (y495–545) | 168.6 / 54.0% / 37.0° | **162.9 / 57.5% / 35.3°** |
| reflection core (y545–640, x140–260) | 136.1 / 39.8% / 82.5° | **135.9 / 40.0% / 82.4°** |

The water is bit-for-bit the same grade; the reflection core moves 0.2 L. The
canopies and sand lose 3–6 L on average and gain ~2 points of saturation, which is
the "body" the note asked for.

Whole image:

| metric | source | v2 | v3 |
|---|---|---|---|
| mean luma | 110.98 | 96.04 | 94.53 |
| luma p05 / p95 | 52.74 / 194.94 | 33.71 / 178.71 | 33.71 / 163.09 |
| highlight clip (luma > 250) | 0.016% | 0.000% | 0.000% |
| shadow clip (luma < 5) | 0.000% | 0.016% | 0.016% |
| mean saturation | 25.88% | 53.85% | 54.55% |
| neon (s > 0.95, luma > 0.35) | 0.000% | 0.010% | 0.010% |

MAE vs source: v2 18.31/255, v3 19.53/255; mean ΔE_OK 0.0570 / 0.0612.
v3 vs v2: MAE 1.39/255, mean ΔE_OK 0.0045 — small globally because only the top
warm band moved; the targeted patches change by 12–19/255.

Region numbers here use mean HSV saturation and circular mean hue; the v2 README
used mean OKLCH chroma, so its percentages differ slightly. The v2 column above
was re-measured with `measure_regions.py` for a like-for-like comparison.

## Files

- `teal_orange_autumn_lake_3.png` — final, 8-bit sRGB
- `teal_orange_autumn_lake_3.jpg` — same grade, JPEG
- `before_after_1.png` — source vs v3
- `v2_vs_v3.png` — 7.0-rated v2 vs v3
- `shoreline_v2_vs_v3.png` — 2x crop of the canopies and sand band
- `request_teal_orange_autumn_lake_3.json` — exact request
- `split_teal_orange_oklab.cube` — 33³ split-tone LUT with the pale rolloff
- `make_split_lut_oklab.py` — LUT generator
- `measure_regions.py` — reproduces every number above
- `make_compare.py` — rebuilds the three comparison sheets
- `photo.png` — source copy (original untouched)

## Reproduce

```
cd deliverables/teal-orange-autumn-lake-v3
photo-grading run request_teal_orange_autumn_lake_3.json --workspace . --json
python measure_regions.py
python make_compare.py
```

Verified: a clean rerun reproduces both finals byte-for-byte, and regenerating the
LUT reproduces the same cube.

## Hashes (SHA-256)

- source `photo.png`: `D16D21AD496B9A5FA2043319BC6C8CAF335623A9B74A2236EB580997BF9D80EF`
- final PNG: `1FC5F6983E685079A7F72B4E256CB7AEB011B1D67035D3F7897D1610ED85969B`
- final JPG: `03E7BF6A0D7D0DAD84E646E5DFE49DA1EFE6C000882C5F03DFEFECA7BE5B6CB5`
- LUT: `9F12798136DF8105597CB1DD7CD2C140D00A713276C444EDA05ACD437C80A3E4`
