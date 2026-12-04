# Teal + orange — v4 (stronger move, measured; honest it isn't better)

Same `source.png` (183×171 forest boardwalk, **untouched**; **this model cannot view images**;
measured + `before_after.png` for you). `image_teal_orange.png` / `.jpg`. **No score claim.**

**Not measurably better than v1/v2/v3.** Made a *stronger* move per rater ("small tweaks won't show
on muted+dark source") but honest OBSERVED shows it doesn't fix the limits. 

## Chain (typed; reproducible)

1. `PHOTO_CORRECTION` — exposure 0, contrast 6, highlights −12, shadows +3, blacks 0, whites 0,
   WB 6500/0, saturation 0, vibrance 0.
2. `PHOTO_HSV` — **`green_hue +40`, `cyan_hue +40`, `yellow_hue −30`**. **NOTE: PHOTO_HSV hue is
   capped ±40°; rater's +45…+65 cannot be reached in one op**; two families chained. (Aqua `cyan_*`.)
3. `PHOTO_LUT_APPLY` — `teal_orange.cube` @1.0 (v1; OKLab constant-L; no magenta-cross).
4. separate `apply_vignette.py` **0.18** (noticeable vignette; **not a skill op**; `_base.png` no vignette).
   `make_teal_orange_lut.py`.

## OBSERVED v4 (`analyze`/`inspect`; source ~263°/~165°/~76° shadows/mid/high; source sat ~29)

| zone | v4 hue/mag |
|---|---|
| shadows | **~263° / ~0.021 blue-violet** (not steel-teal ~200°; shadow-clip ~1.25; hue-in-shadows can't work in crushed blacks) |
| midtones | **~181° teal / ~0.004** |
| highlights | **~63° orange / ~0.024** |

- `mean_chroma` ~0.028; colorfulness ~23; **HSV sat ~43.5**; **no neon**; no added highlight clip;
  shadow-clip ~1.25. 
- **Limits reaffirmed (measured, can't see):** shadows source-blue, can't reach teal ~200° in additive
  constant-L; `green_hue` doesn't teal-ize shadows; hue cap ±40°; **saturation rises, not "muted"**;
  pushing harder ≠ measured 7.5–8; contrast affects color; contrast≠sharpness; protect low-res.
  Transcript knowledge (`knowledge.md`) says harmony + muted + proportions + hue-in-blacks + managed;
  my measurements reconcile honestly, not sycophantic.

## Reproduce

```
cd deliverables/teal-orange-image-v4
photo-grading run request.json --workspace . --json
python apply_vignette.py image_teal_orange_base.png image_teal_orange.png 0.18 0.45 1.45
```

Source unmutated; UTF-8 no-BOM; `*.cube` `git add -f`; scratch removable. 

## Hashes (SHA-256)

- PNG `image_teal_orange.png`: `BD600A11BC5248C93157AA53B38FF1CE2CCC6F7615EBFDD126388965600746CD`
- JPG `image_teal_orange.jpg`: `F6DDC8D5073183D48540FE32DC1D66EDEBE72D18811165B0B3CF3838208133D7`
- `source.png`: `FEA8FED4DBE5ABC7256E21015E841E46D1B99BA80D3EE115B92DB358912647EF`
- `teal_orange.cube`: `D6CDE05DBDE5ECA63904D6DD633638AFAB4AF807138FAE8569D568330BD2BB35`
