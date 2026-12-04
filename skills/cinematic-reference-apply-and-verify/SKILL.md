---
name: cinematic-reference-apply-and-verify
description: Apply a cinematic-reference recipe to a user's actual photo and verify it with measurement, correcting first. Separate phase-3 skill. NOT reference lookup; does NOT grade itself; hands off to photo-grading. Trigger only after a recipe exists or explicit values are given; not for reference lookup. Cannot verify visually; measured OBSERVED comes from photo-grading.
---

# Cinematic Reference — Apply + Verify (phase 3)

**This is a thin discoverable handoff, NOT a grading engine.** Phase 1/2 = `cinematic-reference-lookup`
(lookup + translate to ESTIMATED recipe). **Phase 3 here applies + verifies.** Application +
measurement is done by **`photo-grading`**; this skill does not itself render, grade, or measure, and
**cannot verify visually** (no image input in some environments; can't see; can't claim a score).

## Correction-first
Measure source (`photo-grading inspect/analyze`); neutralize cast; exposure + black/white; **then** apply
look. No added clipping; no neon added; no saturation blowup; no shadow-teal promise; can't see; can't
verify blind. **Can't fix a bad source; "make good shots look great," not "bad→good"; "it's not look
missing, it's arrangement" (7-node ordering; restraint).**

## Apply (photo-grading; typed; no command injection)
`PHOTO_CORRECTION`, `PHOTO_GRADING`, `PHOTO_HSV`, `PHOTO_LUT_APPLY`, `WHITE_BALANCE`; `plan` before `run`.
Richer recipe; correction-first; split-toning + per-hue + `.cube`; `photo-grading`. No arbitrary
filters/argv; no spatial grain/vignette/halation (separate); **`grain` not byte-reproducible.** 
Honest limits: `PHOTO_HSV` ±40°; `PHOTO_GRADING` relative hue; shadows blue ~263° → no ~200° teal; 
constant-L vs contrast; contrast affects color; contrast≠sharpness; `PHOTO_GRADING` hue vs `PHOTO_HSV` 
vs OKLab differ; can't force greens→teal past tool limits. 

## Verify (measure→adjust ≤2; OBSERVED)
`photo-grading inspect`, `analyze`, `score` (+ reference/source), `PHOTO_OPTIMIZE`, `PHOTO_SCORE`. Measure
shadow/highlight hue+sat, black level, **clip**, spread, midtone color, global sat, **skin hue**,
**overcooked**; no-neon; `PHOTO_SCORE` **skin-hue + overcooked guards**; `PHOTO_OPTIMIZE` never worse. 
**Adjust; stop ≤2 rounds; OBSERVED replaces ESTIMATED; report what changed + what still differs; can't
verify blind; no claim reproduce; before/after original + graded (not reference frames).**

## Video
Video → **`color-grading`** sibling + **ask log vs Rec.709** + `.cube`; photo→`photo-grading`. (7-node
CST/ordering is DaVinci; not this photo skill.) 

## Not this skill
Reference lookup → `cinematic-reference-lookup`. **Not separate from `photo-grading` apply; not a
measurement replacement; no measured-numeric guarantees; no added clip; no frame/pixel copying.**
