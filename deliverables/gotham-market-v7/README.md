# Gotham / The Batman style — street market, v7 (bold noir move)

Next pass on the 6.5/10 review, taking its explicit instructions literally. Source `photo.png`
(776×1164, untouched). Final `gotham_market.png` / `.jpg`. Same `gotham_split.cube` as v5/v6.

## Grade chain

Skill chain (`request_gotham_market.json`, typed ops):
1. `PHOTO_CORRECTION` — WB **5000K** (cooler, subtle cyan-green-ward shadows), exposure **−0.65**,
   contrast **12**, highlights −24, shadows **+14**, blacks **−20**, whites −6, vibrance −4, saturation −8,
   clarity 12, sharpness 8, tone **0 / 0.10 / 0.52 / 0.85 / 0.96** (stronger midtone S-curve).
2. `PHOTO_HSV` — `red_saturation +8`, `red_luminance −4` (moody crimson accent on Reds, e.g. 4 SEASON).
3. `PHOTO_LUT_APPLY` — `gotham_split.cube`, strength 1.0.

**Separate post-pass (NOT part of the skill):** `apply_vignette.py` adds a subtle edge vignette
(strength 0.35, inner 0.45, outer 1.45, smoothstep, center untouched). The photo-grading skill has
**no spatial/vignette op** and forbids arbitrary filters; this is an explicit, deterministic,
independently-removable Pillow step. `gotham_market_base.png` is the un-vignetted skill output.
Run `photo-grading` alone to get the base; skip `apply_vignette.py` for no vignette.

## OBSERVED (8-bit sRGB, source → v7 + vignette; v6 in parens)

| metric | source | v7 |
|---|---|---|
| mean luma | 104.3 | 59.1 (v6 83.4) |
| luma p05 / p50 / p95 | 10.2 / 88.3 / 226.2 | 0.0 / 34.7 / 164.7 (v6 6.8/68.0/183.9) |
| chiaroscuro spread (p95−p05) | 216.0 | **164.7 (v6 177.2)** |
| luma < 5 clip | 0.74% | **32.75%** (v6 1.42%) |
| luma < 1 clip | 0.05% | **28.55%** (v6 0.14%) |
| highlight clip | 0.057% | 0.000% |
| mean saturation | 36.7% | 26.5% (v6 31.4%) |
| neon | 0.016% | 0.000% |
| shadows L<0.18 R−G / B−G | −0.0218 / −0.0377 | **+0.0022 / +0.0011** (v6 −0.0264/+0.0087) |

MAE vs source 43.92/255 (v6 21.59).

## Honest reading (measured; I cannot view images, you can)

- **Noir darkness: yes** — mean luma 104→59, p50 88→35, p95 −61.5.
- **But contradicting two of your own asks on this bright source:** chiaroscuro **spread is lower** than
  v6 (164.7 vs 177.2), ~33% of pixels are **pure black**, and the **steel-teal shadow tint is lost**
  because crushed shadows carry no color. Saturation also drops. Explicit −0.65/−20 + stronger S + vignette
  all push the same direction; I did not re-tune against your explicit targets.
- No highlight clipping added; no neon added. The **vignette** costs spread (177.9→164.7) and lowers
  overall exposure further; it's removable.
- **I can't see the result**; my claim is measured, not visual. If `image_0ae57f.jpg`-style reading shows
  a flatter black field, the measurement above says why, and a gentler variant (exposure −0.35, blacks −12,
  contrast 8, no vignette, or teal pushed in non-clipped shadows) would recover detail + teal while
  keeping some noir.

## Files

`gotham_market.png` · `gotham_market.jpg` · `gotham_market_base.png` (no vignette) · `before_after.png` ·
`request_gotham_market.json` · `gotham_split.cube` · `make_gotham_lut.py` · `apply_vignette.py` · `photo.png`

## Reproduce

```
cd deliverables/gotham-market-v7
photo-grading run request_gotham_market.json --workspace . --json     # writes gotham_market_base.png
python apply_vignette.py gotham_market_base.png gotham_market.png 0.35 0.45 1.45
```

Verified: a clean rebuild reproduces `gotham_market.png` byte-for-byte. Intermediate generated LUTs are
gitignored and removable; `gotham_split.cube` needs `git add -f` if committing.

## Hashes (SHA-256)

- source `photo.png`: `8E8237A7B800162935A8077B85B34079C3C0494548E0D126FFD94CCAFEA716AA`
- final PNG `gotham_market.png`: `856E536E2F891BFA43940514AD265165810AF1C1D9775AC0B89D9D40824FB0EA`
- final JPG `gotham_market.jpg`: `D7835912EE81174E214458F9B3F22DF05A9BC151209554A53D1D3B95D0920B4D`
- skill base `gotham_market_base.png`: `2A90BD475FA2CA4B5BBF6F7D61B26D8C8CDDB99EE9B319ECE985C9C5FBDC4BEC`
- LUT `gotham_split.cube`: `9BF4B8A73C77CB3222A8C7A5CB6EF61B2561BC166FCF7FEDB2B3804837471D2D`
