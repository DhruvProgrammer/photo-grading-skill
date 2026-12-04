# Teal + orange

Make `source.png` (183×171 RGB PNG; original attachment untouched) **teal and orange**. Final
`image_teal_orange.png` / `.jpg`. Source copied to `source.png`; original not mutated.

**NOTE: this model cannot view images** (no image input); everything below is measured, and
`before_after.png` is for you to view. No visual verification was possible.

## Grade chain (typed `photo-grading` ops, reproducible)

1. `PHOTO_CORRECTION` — exposure 0, contrast 4, highlights −6, shadows +2, blacks 0, whites 0,
   white-balance 6500K/0, saturation 0, vibrance +2. (Kept light; not a noir grade.)
2. `PHOTO_LUT_APPLY` — `teal_orange.cube`, strength 1.0.

Custom LUT `teal_orange.cube` (33³, `make_teal_orange_lut.py`, OKLab, **constant lightness, no hue
rotation**): shadows → steel-teal, highlights → orange, chroma ~full + additive splits, cap 0.13.
`photo-grading analyze` `zone_tint`, **OBSERVED**:

| zone | source hue / mag | output hue / mag |
|---|---|---|
| shadows | 262.6° / 0.0186 | ~259° / 0.020 |
| midtones | 164.7° / 0.001 | **187° teal / 0.004** |
| highlights | 75.9° / 0.018 | **60° orange / 0.024** |

- OKLab `mean_chroma` 0.0237 → **0.0300**; `colorfulness_m3` 19.8 → **24.0**; inspect
  `mean_saturation` (HSV) 29.3 → **44.0** (HSV inflated by tinted darks; OKLab chroma up only ~27%).
- tone spread p95−p05 0.465 → 0.500; shadow-clip 0.28 → ~1.1; highlight-clip ~0.13 (unchanged);
  no neon. Shadows hue stays cool **blue-violet ~259°** (source ~263°); true steel-teal-shadows
  (~200°) needs source shadows not already blue-violet. **Teal-orange split, not pure teal shadows.**

## Reproduce

```
cd deliverables/teal-orange-image
photo-grading run request.json --workspace . --json
python make_teal_orange_lut.py .          # rebuilds identical cube content as teal_orange_<hash>.cube
```

Clean rebuild byte-identical; request UTF-8 no-BOM; `*.cube` needs `git add -f` if committing;
scratch LUTs removable; original attachment untouched.

## Files

`image_teal_orange.png` · `image_teal_orange.jpg` · `before_after.png` · `request.json` ·
`teal_orange.cube` · `make_teal_orange_lut.py` · `source.png`

## Hashes (SHA-256)

- output PNG `image_teal_orange.png`: `946C8C3D1935CFE12E9647CEB8943F91963FC6E3B9B0EEC7B47A8CC0534CB8E9`
- output JPG `image_teal_orange.jpg`: `DECA0350606D8E7782DA2A1F83ECE7314ECD1F094A57E2611676A4A62EA101A2`
- `source.png`: `FEA8FED4DBE5ABC7256E21015E841E46D1B99BA80D3EE115B92DB358912647EF`
- `teal_orange.cube`: `D6CDE05DBDE5ECA63904D6DD633638AFAB4AF807138FAE8569D568330BD2BB35`
