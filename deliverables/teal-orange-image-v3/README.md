# Teal + orange — v3 (split-complementary, muted, measured)

Same `source.png` (183×171 forest boardwalk, **untouched**; note: **this model cannot view images** —
everything below is measured + `before_after.png` is for you). `image_teal_orange.png` / `.jpg`.

**No image input; cannot verify visually or any quality score.** Not promising 8/10; honest OBSERVED.

## Built on `photo-grading/knowledge.md` (added context) + measured findings

- **Harmony: split-complementary** (transcript: base + two adjacent to complement; same contrast, less
  tension; "good for beginners… difficult to mess up"). Teal-orange core ("one of the most popular in
  cinematography", **managed well, not jarring**). No good/bad harmonies; **less is better**;
  proportions guides, breakable; **one dominant color**.
- **Muted, not saturated** (transcript + rater): saturation −8, vibrance 0. **Measured caveat:**
  teal-orange split + my constant-L LUT + contrast **add** chroma; output **HSV sat ~45 vs source ~29**;
  not fully muted. Harmony ≠ saturation; small tints can work, but my additive splits add.
- **Hue in shadows & blacks attempted** (Kustra: "never pure black/white", "all blacks/whites perfect
  place to add hue"). **Measured tension (honest):** source shadows already blue-violet ~263°; my
  constant-lightness additive LUT **cannot reliably reach steel-teal ~200°**; `inspect` shows ~1.3%
  shadow-clip; keep tint in **non-clipped** shadows; don't crush. (Both transcript + my measurements;
  contradictory advice recorded.)
- **HSB / per-hue:** `PHOTO_HSV green_hue +35` (→ cyan-teal; ±40° max) + `yellow_hue −20` (→ orange);
  per-hue then LUT; **split-toning** teal shadows + orange highlights; my OKLab constant-lightness
  split LUT (no magenta-cross; source green-olive + this source; match light). 
- **Contrast affects color; contrast ≠ sharpness; protect low-res:** contrast 5, no added
  clarity/sharpening, no added clipping; re-measure after contrast; my LUT constant-L but contrast ops
  aren't color-preserving.
- **Vignette** (transcript; **not a photo-grading skill op**): separate `apply_vignette.py` 0.12;
  `image_teal_orange_base.png` = un-vignetted; contrast/negative-space alternative.
- **Correction vs grading** kept; light `PHOTO_CORRECTION` (exposure 0, WB 6500, blacks/whites 0,
  highlights −8, shadows +2).

## Grade chain (typed; reproducible)

1. `PHOTO_CORRECTION` — exposure 0, contrast 5, highlights −8, shadows +2, blacks 0, whites 0,
   WB 6500K/0, saturation −8, vibrance 0.
2. `PHOTO_HSV` — `green_hue +35`, `yellow_hue −20`.
3. `PHOTO_LUT_APPLY` — `teal_orange.cube` @1.0.
4. separate `apply_vignette.py` (0.12, 0.45, 1.45). `teal_orange.cube` v1; `make_teal_orange_lut.py`.

## OBSERVED (`photo-grading analyze`/`inspect`, 8-bit sRGB; source reference)

| zone | source hue/mag | v3 hue/mag |
|---|---|---|
| shadows | ~263° / ~0.019 | **~259° / ~0.018** (blue-violet, not teal ~200°) |
| midtones | ~165° / ~0.001 | **~188° teal / ~0.004** |
| highlights | ~76° / ~0.018 | **~59° orange / ~0.022** |

- `mean_chroma` source ~0.024 → **v3 ~0.031**; colorfulness +~13%; **HSV sat ~29 → ~45** (sat −8
  reduces vs my 47.8 first render but not below source); shadow-clip **~1.3**; highlight-clip ~0.09;
  **no neon**; no added clipping; lightness structure preserved by constant-L LUT + light correction.
- v1 (6.5) vs v2 vs v3 all measured **subtle→moderate, shadows-not-teal, not confirmed better**;
  can't see; rater preferred v1 lock OR these directions.

## Reproduce

```
cd deliverables/teal-orange-image-v3
photo-grading run request.json --workspace . --json
python apply_vignette.py image_teal_orange_base.png image_teal_orange.png 0.12 0.45 1.45
```

Source unmutated; UTF-8 no-BOM request; `*.cube` needs `git add -f` if committing; scratch removable.

## Hashes (SHA-256)

- output PNG `image_teal_orange.png`: `C7C24AFE84FBECD7352AA4E68B0E8E517E2EC53EEF71568AE1C4B32FA8BFC9A6`
- output JPG `image_teal_orange.jpg`: `32FF684704CB4AD91B2995409ECC957CFDD0FE32A9E4965D499C0503C32EFAD4`
- `source.png`: `FEA8FED4DBE5ABC7256E21015E841E46D1B99BA80D3EE115B92DB358912647EF`
- `teal_orange.cube`: `D6CDE05DBDE5ECA63904D6DD633638AFAB4AF807138FAE8569D568330BD2BB35`
