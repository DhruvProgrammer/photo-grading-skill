# Color grade — pexels-joostvanos-32050675.jpg (restrained correction-first; honest no style + can't verify)

**No image viewing.** Source `pexels-joostvanos-32050675.jpg` (1333×2000 RGB JPEG, Pexels/Joostvanos;
**untouched**; copied `source.jpg`). **Cannot read image input**; graded by measurement. 

**No style requested + can't see → NOT asserting teal-orange/noir/warm; restrained correction-first + gentle
cinematic; NOT a measured-claim.** (2–3 options would normally be offered; producing restrained.) 

## Source measured (scene=day_outdoor; sky ~49%; no skin; not B&W; `photo-grading inspect`)
**COOL BLUE** (cast `cool`; pg R−G −15.1, B−G +21.8; kelvin +2098; dominant blue ~261-276°; midtones→210°;
shadows→207° sat **70.3**; highlights→222°; **mean_sat ~37.4**; p5/p50/p95 ~4.8/51.9/91.6; **`photo-grading`
highlight_clip 2.16%**; shadow_clip ~0.002; clip ~0.19/0.16; noise ~3.9; no neon). 

## Applied (typed `PHOTO_CORRECTION`; correction-first; no LUT; no teal-orange assumption; `plan`→`run`)
WB 6500/0, exposure 0, **contrast +4, highlights −8, shadows +3, blacks +2, whites −3, saturation −4, vibrance 0,
clarity +2, sharpness 0**; no added clip; no sharpening; match light; protect. (`PHOTO_CORRECTION`.) 

## OBSERVED source→graded (my `analyze_image.py` + `photo-grading inspect`; can't see; no measured-claim)
| metric | source | graded |
| --- | --- | --- |
| p50 / p95 | 51.9 / 91.6 | 49.6 / 89.0 |
| `photo-grading` highlight-clip | 2.157% | **0.0** |
| shadow-clip (mine/pg) | 0.192 / ~0.002 | 0.213 / ~0.015 |
| **mean_sat (mine/pg)** | 37.4 / 37.97 | **37.5 / 37.4** (NOT reduced!) |
| cast | cool/blue | cool/blue |
| shadows hue/sat | 206.9 / 70.3 | 205.9 / **73.3** |

## Guardrails — **`pass=false [zone_saturation_cap]`, honest**
No added highlight/shadow clipping; no neon; no sat total blowup; but **source shadows already oversaturated
(~70) + output ~73 > 45**; **`saturation −4` + contrast +4 didn't reduce shadow-zone sat**; can't reduce
reliably on non-gray; can't verify blind; source-level issue can't be graded away. **Not claiming pass.** 

## Honest
Can't verify visually; no style requested + can't see; **not clean/no added sat guarantee; match light; source
already hi-clip 2.16% + sat shadows; no sky-teal/no-teal-orange on blue source; no masks/Dehaze/Texture in
`photo-grading`.** **Want a style?** (teal-orange [measured caveats on blue source] / moody-noir / muted /
warm?) say which + I'll measure OBSERVED + guardrails + re-verify ≤2. 

## Files
`graded.png` · `graded.jpg` · `before_after.png` · `request.json` · `source.jpg` · `source_report.json` ·
`graded_report.json`. 

## Reproduce
```
cd deliverables/graded-pexels-joostvanos-32050675
photo-grading run request.json --workspace . --json
```
