# Teal + orange — pexels-rahimegul-27856790.jpg (measured; honest it isn't clean teal-orange)

**No image viewing.** Source `pexels-rahimegul-27856790.jpg` (1126×2000 RGB JPEG, Pexels/Rahimegul;
**untouched**; copied to `source.jpg`). 3 intensities. **Can't verify visually; can't claim teal-orange.**

**Big inform notice:** this model **cannot read image input**; graded purely by **measurement** (`analyze_image.py`
+ `photo-grading inspect`), which is exactly my **v2 no-vision pipeline**. 

## What was applied (correction-first + constant-L teal-orange; honest)
`PHOTO_CORRECTION` (WB6500, exposure 0, contrast 4, highlights −10, shadows +2, whites −4, sat 0, blacks 0,
no sharpening, no added clip) → `PHOTO_LUT_APPLY` `teal_orange.cube` **strength** subtle **0.5 / medium
0.75 / bold 1.0** (my OKLab constant-lightness teal-orange `.cube`). **No `PHOTO_GRADING` extra.**

## OBSERVED (measured source → output; my `analyze_image.py`; can't see; no measured-claim)

**Source** (1126×2000; scene interior; not B&W): p5/p50/p95 **2.4/64.1/98.4**; contrast 0.96; **`photo-grading`
highlight_clip 24.7%** (already blown! can't recover); shadow_clip ~1.25; my clipW 0.035 / my clipB 0.35; 
**midtones already orange ~44.5°**; shadows ~78.7° warm-green; highlights ~41.5°; **mean_sat ~22.9**; cast
**warm + mixed B-G −14.3**; **skin 28.6% (hue ~34.8)**; **noise ~5.3**; `is_bw` false. 

**Output (subtle → medium → bold strength 0.5/0.75/1.0)** (midtones ~42°, highlights ~29-35° orange; NOT
teal shadows): 

| metric | source | subtle | medium | bold |
| --- | --- | --- | --- | --- |
| p50 / p95 | 64.1 / 98.4 | 63.1 / 94.7 | 63.1 / 94.6 | 63.1 / 94.6 |
| midtones hue/sat | 44.5 / 29.1 | 42.3 / 33.7 | 42.4 / 34.1 | 42.5 / 35.1 |
| shadows hue/sat | 78.7 / 33.3 | 118.4 / 66.7 | 126.8 / 70.6 | 134.9 / 77.8 |
| highlights hue/sat | 41.5 / 2.0 | 34.6 / 6.9 | 30.8 / 9.3 | 28.7 / 11.6 |
| **mean_sat** | 22.9 | **34.3** | **36.6** | **39.3** |
| **clip_black** (mine) | 0.35 | **+7.8** | **+7.9** | **+7.7** |
| skin hue median | 34.8 | 34.3 | 31.4 | 29.9 | 
| noise | 5.32 | 5.38 | 5.38 | 5.38 |

## Guardrails (my `guardrails.py`; can't verify; honest) — **ALL FAIL**
Every intensity `pass=false`, 3 flags: **`new_clipping`** (added shadow clip ~+7.5pt), **`zone_saturation_cap`**
(shadows sat 67–78 > 45), **`grain_on_noisy`** (noise > 2; no grain suggested). **skin hue drift ~1–5° (≤8
ok); no added highlight clip.** Per pipeline **reduce intensity + re-verify**; **subtle still fails** (source
too noisy/blown + `PHOTO_LUT_APPLY` scales + adds chroma). **On this image teal-orange adds chroma + clip,
not clean teal-shadows + muted.** 

## Honest verdict + recommendation
- **Can't verify visually; can't claim teal-orange; can't reach steel-teal ~200° shadows** (source not
  gray; `PHOTO_GRADING` scales existing sat + relative hue; my constant-L can't force; `PHOTO_HSV` ±40°; 
  my repeated measured findings; no added clip; no sat blowup promise). 
- **Source already has 24.7% blown highlights + warm/orange midtones + noise + skin; can't recover.** 
- **If you want cleaner teal-orange:** **lock source / better source**, reduce further / lower `strength`,
  **reduce saturation**, protect skin (`PHOTO_SCORE` skin guard; skin_policy), address blown highlights at
  shoot, reduce noise, re-measure OBSERVED ≤2. 
- **No added clipping goal not achieved on this noisy source** (measured); can't verify taste. 

## Files
`medium.png` (0.75; **my own guardrails would reduce/not pass**) · `subtle.png` · `bold.png` · 
`before_after_3way.png` · `request_medium.json` · `teal_orange.cube` · `source.jpg` · `source_report.json` ·
`medium_report.json`. 

## Reproduce
```
cd deliverables/teal-orange-pexels-rahimegul
photo-grading run request_medium.json --workspace . --json
python <repo>/skills/cinematic-reference-lookup/scripts/analyze_image.py medium.png --out out.json
python <repo>/skills/cinematic-reference-lookup/scripts/guardrails.py out.json --source source_report.json
```
Source unmutated; no frame/pixel copying of any reference (my own `.cube`, not a film frame); `*.cube` `git add -f`. 
