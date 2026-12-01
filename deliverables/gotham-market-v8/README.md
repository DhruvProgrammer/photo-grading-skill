# Gotham / The Batman style — street market, v8 (final polish)

v7 (7.5/10) + the reviewer's two requested tweaks. Source `photo.png` (776×1164, untouched). Final
`gotham_market.png` / `.jpg`. Same `gotham_split.cube` as v5–v7.

## Changes vs v7 (exactly the requested deltas; everything else identical)

- **Recover a hair of concrete grit:** `shadows` +14 → **+18** (+4), **`blacks` kept anchored at −20**.
- **Tame lower-foreground highlights:** `highlights` −24 → **−30** (−6); `whites` −6 → **−10** (−4).
- No exposure/contrast/WB/PHOTO_HSV/LUT change; same separate **edge vignette** post-pass
  (`apply_vignette.py`, strength 0.35, inner 0.45, outer 1.45; NOT a skill op; removable;
  `gotham_market_base.png` = un-vignetted skill output). Unchanged v7 base: WB 5000K, exposure −0.65,
  contrast 12, shadows +18, blacks −20, highlights −30, whites −10, vibrance −4, saturation −8,
  clarity 12, sharpness 8, tone 0/0.10/0.52/0.85/0.96; `PHOTO_HSV` red_saturation +8, red_luminance −4.

**Graduated bottom filter:** the skill has no spatial/graduated op; my vignette is radial. The
reviewer allowed "graduated filter *or* highlight pull (−5…−10)"; I used the highlight pull. My
separate vignette already darkens bottom-right edges. (No further separate gradient layer added.)

## OBSERVED (8-bit sRGB, source → v8 + vignette; v7 in parens)

| metric | source | v8 |
|---|---|---|
| mean luma | 104.3 | 59.2 (v7 59.1) |
| p05 / p50 / p95 | 10.2 / 88.3 / 226.2 | 0.0 / **36.3 (v7 34.7, recovered)** / 163.5 (v7 164.7) |
| chiaroscuro spread | 216.0 | 163.5 (v7 164.7) |
| luma < 5 clip | 0.74% | 32.74% (v7 32.75%) |
| luma < 1 clip | 0.05% | 28.57% (v7 28.55%) |
| highlight clip | 0.057% | 0.000% |
| bottom-third mean / p95 | 99.1 / 209.7 | 52.1 / 150.2 (v7 51.7/150.6) |
| mean saturation | 36.7% | 26.3% (v7 26.5%) |
| neon | 0.016% | 0.000% |

MAE vs source 43.83/255 (v7 43.92).

## Honest reading (measured; I cannot view images, you can)

- **Concrete grit recovered:** p50 up, spread/shadow-clip essentially unchanged (pure-black share not
  reduced; `blacks` anchored). **Highlights slightly pulled** (p95 −1.2, bottom-p95 −0.4).
- **Not verified visually.** Bottom-third *mean* did **not** fall (global pull trims peaks, not
  foreground average); shadow-teal still absent in crushed blacks; ~33% pure-black persists from v7
  noir. If you still see the shirt/cooler bright or want more concrete, next nudges: `highlights`
  −32 / `whites` −12 (measured ~no further gain), or add a subtle **graduated bottom layer** (separate
  Pillow pass, not a skill op), or reduce vignette strength. v6 = best measured non-crushed baseline.

## Files

`gotham_market.png` · `gotham_market.jpg` · `gotham_market_base.png` · `before_after.png` ·
`request_gotham_market.json` · `gotham_split.cube` · `make_gotham_lut.py` · `apply_vignette.py` · `photo.png`

## Reproduce

```
cd deliverables/gotham-market-v8
photo-grading run request_gotham_market.json --workspace . --json
python apply_vignette.py gotham_market_base.png gotham_market.png 0.35 0.45 1.45
```

Clean rebuild reproduces `gotham_market.png` byte-for-byte; `*.cube` needs `git add -f` if committing;
scratch LUTs removable. Verified UTF-8 (no BOM) request.

## Hashes (SHA-256)

- source `photo.png`: `8E8237A7B800162935A8077B85B34079C3C0494548E0D126FFD94CCAFEA716AA`
- final PNG: `D0C54574297C0EB675DBA3FE9EC7F278B139E473908D7B56C7070E5AED9864BF`
- final JPG: `35332EF0E7E52029428A5059E6229F83731A058C39A7976F824875D916D92B78`
- skill base: `A4C7CB044BFBA980F3FE4263E02F4DEB1B894601D977EF9F8F3DBD125183028C`
- LUT `gotham_split.cube`: `9BF4B8A73C77CB3222A8C7A5CB6EF61B2561BC166FCF7FEDB2B3804837471D2D`
