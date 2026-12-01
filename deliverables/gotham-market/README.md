# Gotham / The Batman style — street market

Source: `photo.png` (776 x 1164, PNG rgb24; original untouched). Final: `gotham_market.png` / `.jpg`.
Style target: The Batman (2022), dir. Matt Reeves, DP Greig Fraser (ARRI Alexa LF + ALFA anamorphic,
film-out / interpositive, skip bleach bypass) — "urban noir"; steel-teal shadows, deep but not clipped
blacks, tamed highlights, heavy desaturation, muted sodium-amber practicals and red accents on a cool
neutral field, high contrast, gritty texture. Reference gathered with `cinematic-reference-lookup`
(Film-Grab `film-grab.com/2022/07/11/the-batman`, Movies In Color, Greig Fraser interviews); values below
are what was actually measured on this image, labelled OBSERVED. No reference frames were downloaded,
saved or redistributed; "inspired by", not a reproduction of a film grade.

## Grade chain (2 ops)

1. `PHOTO_CORRECTION` — WB 5400 K / tint 0 (cool; the source tilts warm), exposure -0.05, contrast 4,
   highlights -24, shadows +12, blacks 0, whites -6, vibrance -6, saturation -12, clarity 10, sharpness 8,
   tone curve 0 / 0.14 / 0.49 / 0.82 / 0.96. Keep contrast low: at 16-20 the dark awning clips to black.
2. `PHOTO_LUT_APPLY` — `gotham_split.cube`, strength 1.0.

The LUT (`make_gotham_lut.py`, 33³, OKLab, constant lightness, no hue rotation) keeps 0.20 chroma outside a
warm band (hue 8-118, 0.66 inside) so nothing can cross through magenta; adds steel blue-teal (a -0.006,
b -0.011, plus a -0.006 / b -0.008 deep-shadow term) weighted to low L and muted amber (a +0.009, b +0.012)
weighted to high L and warm hues; caps chroma at 0.09.

## Measured (OBSERVED)

| metric | source | v5 |
|---|---|---|
| mean luma (8-bit) | 104.3 | 84.8 |
| luma p01 / p05 / p50 / p95 / p99 | 5.4 / 10.2 / 88.3 / 226.2 / 242.1 | 4.8 / 6.8 / 71.4 / 181.2 / 191.0 |
| luma < 5 clip | 0.74% | 1.10% |
| luma < 1 clip | 0.05% | 0.20% |
| highlight clip (luma > 250) | 0.057% | 0.000% |
| mean saturation (HSV) | 36.7% | 31.7% |
| neon (s>0.95, luma>0.35) | 0.016% | 0.000% |
| overall R-G / B-G | +0.0566 / -0.0452 | -0.0075 / +0.0015 |
| shadows L<0.18: R-G / B-G | -0.0218 / -0.0377 | **-0.0338 / +0.0114** (teal) |
| warm chromatic share (sat>0.25) | 35.85% | 13.50% |
| shadow area (L<0.18) | 276,950 px | 333,835 px |

MAE vs source 21.66/255. No highlight clipping added; no saturation added; no neon added; shadow clipping
within ~0.4pt of source; shadow structure retained.

## Files

- `gotham_market.png` / `gotham_market.jpg` — final
- `before_after.png` — source vs graded
- `request_gotham_market.json` — exact request (relative paths, run in this folder)
- `gotham_split.cube` — LUT; `make_gotham_lut.py` — regenerator (rebuilds the identical cube)
- `photo.png` — source copy

## Reproduce

```
cd deliverables/gotham-market
photo-grading run request_gotham_market.json --workspace . --json
python make_gotham_lut.py .      # rebuilds the identical cube content as gotham_split_<hash>.cube
```

Verified: a clean rerun reproduces `gotham_market.png` byte-for-byte.

## Hashes (SHA-256)

- source `photo.png`: `8E8237A7B800162935A8077B85B34079C3C0494548E0D126FFD94CCAFEA716AA`
- final PNG: `35B68FF1F49CDD6DA80CAF44440452C2B15DCB6CB950623ED5658697F23845D1`
- final JPG: `5E4429FBA75D073EE2D5ABF80BE387F7BFFB33020A534507D0D6613D53FF1D88`
- LUT `gotham_split.cube`: `9BF4B8A73C77CB3222A8C7A5CB6EF61B2561BC166FCF7FEDB2B3804837471D2D`

Note: I could not view images in this environment; every number above is measured from the outputs.
