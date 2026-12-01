# Gotham / The Batman style — street market, v9 (noticeable 8/10 push)

v8 (7.5/10, ≈ v7 visually) + a **noticeable** move for the reviewer's residual: concrete grit near
pure black + bright lower foreground. Source `photo.png` (776×1164, untouched). Final
`gotham_market.png` / `.jpg`. Same `gotham_split.cube` as v5–v8.

## Changes vs v8

- **Noticeable shadow + highlight pulls (not merely anchored-nudge):** `shadows` +18 → **+22**;
  `highlights` −30 → **−34**; `whites` −10 → **−12**; **`blacks` kept −20**.
  (Reducing `blacks` magnitude was **rejected**: measured it **explodes saturation to ~47** and still
  leaves ~31% pure-black. Keeping `blacks` anchored preserves noir + low saturation.)
- **New separate graduated bottom layer** (`apply_gradient.py`, strength 0.18, start 0.45, end 1.0,
  smoothstep; NOT a photo-grading skill op; deterministic; removable) applied **after** my radial
  **vignette** (`apply_vignette.py`, 0.35/0.45/1.45, also separate, also not a skill op).
  Pulls the lower foreground (white shirt + bottom-right cooler) toward the dark street — what global
  `highlights`/`whites` cannot do.
- Skill chain otherwise identical to v8: `PHOTO_CORRECTION` (WB 5000K, exposure −0.65, contrast 12,
  blacks −20, whites −12, highlights −34, shadows +22, vibrance −4, saturation −8, clarity 12,
  sharpness 8, tone 0/0.10/0.52/0.85/0.96) → `PHOTO_HSV` red_saturation +8, red_luminance −4 →
  `PHOTO_LUT_APPLY` `gotham_split.cube` @1.0. Un-vignetted `gotham_market_base.png`; after radial
  vignette `gotham_market_vignette.png`; final `gotham_market.png`.

## OBSERVED (8-bit sRGB, source → v9; v8 in parens)

| metric | source | v9 |
|---|---|---|
| mean luma | 104.3 | 56.8 (v8 59.2) |
| p50 / p95 | 88.3 / 226.2 | 35.3 (v8 36.3) / **159.1 (v8 163.5)** |
| chiaroscuro spread | 216.0 | 159.1 (v8 163.5) |
| luma < 5 clip | 0.74% | 32.71% (v8 32.74%) |
| luma < 1 clip | 0.05% | 28.57% (v8 28.57%) |
| highlight clip | 0.057% | 0.000% |
| **bottom-third mean / p95** | 99.1 / 209.7 | **45.9 / 134.3 (v8 52.1/150.2)** |
| mean saturation | 36.7% | 25.8% (v8 26.3%) |
| neon | 0.016% | 0.000% |

MAE vs source 46.22/255 (v8 43.83). Versus v8-with-gradient baseline, only `highlights/whites/shadows`
moved slightly.

## Honest reading (measured; I cannot view images, you can)

- **Noticeable bottom move achieved** with my separate graduated layer: bottom-third mean −6.2,
  bottom-p95 −15.9 vs v8; highlights pulled (p95 −4.4); p50 slightly up. Saturation/no-neon kept.
- **Concrete grain still capped:** ~33% pure-black persists from `blacks −20` + exposure + contrast
  sinking texture in the overhang; `shadows` can't lift pure-0; shadow-teal remains invisible in
  crushed blacks. Lifting `shadows` further barely helps (measured). Reducing `blacks` over-saturates.
- **No guarantee of 8/10** — measured, not eyeballed. **If v8 already reads right, lock v8/v7**; v9 is
  the stronger bottom + shadow attempt. v6 remains best measured *non-crushed* baseline.
- vignette + graduated are **separate post-passes**, not skill ops; run `photo-grading` alone for
  `gotham_market_base.png`.

## Files

`gotham_market.png` · `gotham_market.jpg` · `gotham_market_base.png` · `gotham_market_vignette.png` ·
`before_after.png` · `request_gotham_market.json` · `gotham_split.cube` · `make_gotham_lut.py` ·
`apply_vignette.py` · `apply_gradient.py` · `photo.png`

## Reproduce

```
cd deliverables/gotham-market-v9
photo-grading run request_gotham_market.json --workspace . --json                                   # -> gotham_market_base.png
python apply_vignette.py gotham_market_base.png gotham_market_vignette.png 0.35 0.45 1.45
python apply_gradient.py gotham_market_vignette.png gotham_market.png 0.18 0.45 1.0
```

Clean rebuild reproduces `gotham_market.png` byte-for-byte; `*.cube` needs `git add -f` if committing;
scratch LUTs removable; request is UTF-8 no-BOM. Skip `apply_gradient.py` for no graduated layer.

## Hashes (SHA-256)

- source `photo.png`: `8E8237A7B800162935A8077B85B34079C3C0494548E0D126FFD94CCAFEA716AA`
- final PNG `gotham_market.png`: `B563E685AEE177F469532BE3AFC5C0BC43C1FD4267A6A6C00CDB2846DF736364`
- final JPG `gotham_market.jpg`: `B6424541E581C8244FCF1F680703BE79E515AF61D98C06A635F0551F4E764186`
- skill base `gotham_market_base.png`: `E920B4AEBCB8AE74E35E3DB302B0F385FE2E7818F677EF5F4B4430FE9C2FBF2D`
- after vignette `gotham_market_vignette.png`: `49F8F05E080EFAD883CB5BDE8492D933798B467D353732EB82F6AEB41729507B`
- LUT `gotham_split.cube`: `9BF4B8A73C77CB3222A8C7A5CB6EF61B2561BC166FCF7FEDB2B3804837471D2D`
