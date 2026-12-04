# Phase 3: apply + verify (handoff — NOT inside cinematic-reference-lookup)

cinematic-reference-lookup does **phase 1 + 2**. Apply + verify belongs to **`photo-grading`** (or a
combined pipeline). This file is the handoff; it doesn't grade.

## Correction-first
- measure source (`photo-grading inspect/analyze`); neutralize cast; exposure + black/white; **then** look.
- no added clipping; no neon added; no saturation blowup; **can't see; can't verify blind.**

## Apply (photo-grading ops)
- `PHOTO_CORRECTION`, `PHOTO_GRADING`, `PHOTO_HSV`, `PHOTO_LUT_APPLY`, `WHITE_BALANCE`. 
- typed only; no commands/argv/filter injection. 
- `plan` before `run`. 

## Verify (measure→adjust ≤2; OBSERVED)
- `inspect`, `analyze`, `score` (+reference/source), `PHOTO_OPTIMIZE`, `PHOTO_SCORE`. 
- shadow/highlight hue+sat, black level, clip, spread, midtone color, global sat, **skin hue**, **overcooked**. 
- adjust; ≤2 rounds; OBSERVED. 
- honest limits (SKILL.md Step 5): `PHOTO_HSV` ±40°; `PHOTO_GRADING` relative hue; shadows blue ~263° → no ~200° teal; 
  constant-L vs contrast; contrast affects color; contrast≠sharpness; **`grain` not byte-reproducible**; 
  no spatial grain/vignette/halation (separate); can't verify blind. 

## Optional separate post (not a skill op)
grain, halation/bloom, vignette, arbitrary curves — separate deterministic post-pass; honest. 

## `.cube` LUT export
`photo-grading` `PHOTO_OPTIMIZE --out` + `PHOTO_LUT_APPLY`; numbers-only; no copyright; not this step. 

## Photo vs video
photo→`photo-grading`; **video→`color-grading`** sibling + ask **log vs Rec.709**; `.cube`. 
