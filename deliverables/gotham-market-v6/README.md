# Gotham / The Batman style — street market, v6 (improved)

Same source and same LUT as v5; a measured step toward true Gotham chiaroscuro. Source `photo.png`
(776×1164, original untouched). Final `gotham_market.png` / `.jpg`.

Improvement vs v5 (`deliverables/gotham-market/`), chosen by measurement, **not** eyeballing (this
environment cannot view images):

- stronger midtone contrast S-curve: `contrast` 4→8, `tone_shadows` 0.14→0.12, `tone_midtones` 0.49→0.50,
  shadows `+12`→`+14`
- slightly revived warm reds: `saturation` −12→−8, `vibrance` −6→−4 (warm chromatic share 13.5→13.9%)
- everything else identical (WB 5400K, exposure −0.05, highlights −24, blacks 0, whites −6, clarity 10,
  sharpness 8, tone_highlights 0.82, tone_whites 0.96, LUT `gotham_split.cube` @ 1.0)

**Rejected alternatives (measured):** a pure harder S-curve (`tone_shadows` 0.11 + `tone_midtones` 0.52 +
`tone_highlights` 0.84) raised chiaroscuro spread to 182.1 but pushed shadow-clipped pixels (luma<5) to
6.25% — crushing detail, so rejected. `exposure −0.10` is byte-identical to −0.05 in this pipeline
(exposure applied with ~0.1 granularity); −0.15 would darken further but lowered shadow-teal, so kept −0.05.
A **subtle vignette** (suggested by a historical reviewer) is **not possible** in this skill: typed 2-op
chain only, no spatial filter, and the OKLab LUT cannot vignette.

## OBSERVED (8-bit sRGB, source → v6; v5 in parentheses)

| metric | source | v6 |
|---|---|---|
| mean luma | 104.3 | 83.4 (v5 84.8) |
| luma p05 / p50 / p95 | 10.2 / 88.3 / 226.2 | 6.8 / 68.0 / 183.9 (v5 6.8/71.4/181.2) |
| chiaroscuro spread (p95−p05) | 216.0 | **177.2 (v5 174.4)** |
| luma < 5 clip | 0.74% | 1.42% (v5 1.10%) |
| luma < 1 clip | 0.05% | 0.14% (v5 0.20%) |
| highlight clip (luma>250) | 0.057% | 0.000% |
| mean saturation (HSV) | 36.7% | 31.4% (v5 31.7%) |
| neon | 0.016% | 0.000% |
| shadows L<0.18 R−G / B−G | −0.0218 / −0.0377 | −0.0264 / +0.0087 (v5 −0.0338/+0.0114) |

MAE vs source 21.59/255 (v5 21.66). No highlight clipping added; no neon added; no saturation added;
shadow structure retained. **Honest costs of v6:** slightly more shadow clipping than v5 (1.42 vs 1.10,
still ~source level) and slightly softer shadow tint. No vignette. This improves measured chiaroscuro;
it is **not** a claim you will see it better — I cannot view images here.

## Files

- `gotham_market.png` / `gotham_market.jpg`, `before_after.png`, `request_gotham_market.json`,
  `gotham_split.cube`, `make_gotham_lut.py`, `photo.png`

## Reproduce

```
cd deliverables/gotham-market-v6
photo-grading run request_gotham_market.json --workspace . --json
```

Verified: clean rerun reproduces `gotham_market.png` byte-for-byte.

## Hashes (SHA-256)

- source `photo.png`: `8E8237A7B800162935A8077B85B34079C3C0494548E0D126FFD94CCAFEA716AA`
- final PNG: `2EBD0FD67C646A0E801DFB547F4E006552B8423D1FFAD85BFA98A2518FA2869A`
- final JPG: `F55C1D4B7FAEA0C55AD0E9820BB93AC5BC1112D79E47F787208C411BBFDCE9A3`
- LUT `gotham_split.cube`: `9BF4B8A73C77CB3222A8C7A5CB6EF61B2561BC166FCF7FEDB2B3804837471D2D`
