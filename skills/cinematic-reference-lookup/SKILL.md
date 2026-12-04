---
name: cinematic-reference-lookup
description: Find real cinematic reference (Film-Grab full-frame stills + Movies In Color palettes) for a verbal look and turn it into an ESTIMATED, sourced, reconciled color-grading recipe, then return to the task. Trigger ONLY for look-without-numbers: a named film/director/DP/genre/era/mood or film-stock target (e.g. "make it feel like Blade Runner", "moody noir", "16mm nostalgic", "cinematic"); or before grading when hue/saturation values would otherwise be guessed. Do NOT trigger for pure technical corrections with explicit values (e.g. "set temperature to 5200K"), explicit LUTs, or non-look requests. Reference only; does not grade or measure the user image; apply+verify is photo-grading.
---

# Cinematic Reference Lookup

Goal: when a look is described in words, **go to the reference sites, study real frames and palettes, extract a concrete look recipe, then come back and continue the user's task.** This skill only gathers and interprets reference. It never replaces the user's creative choice and it never stores or redistributes the frames.

## Scope: which job (and which skill)

This skill is **`lookup` + `translate to a recipe`. It is NOT `apply` or `verify`.** Three jobs, kept separate:

1. **`lookup`** (this skill): find real reference frames/palettes and record what they show. 
2. **`translate to recipe`** (this skill): turn observations into **ESTIMATED** starting values (or a saved recipe JSON); never numeric precision it can't substantiate; caller decides. 
3. **`apply` + `verify`** (**not this skill**): grade the user's actual image and **measure OBSERVED** output, reconcile against the recipe, adjust, and apply guards. That belongs to the grading skill **`photo-grading`** (`PHOTO_CORRECTION`, `PHOTO_GRADING`, `PHOTO_HSV`, `PHOTO_LUT_APPLY`, `inspect`, `analyze`, `score`, `PHOTO_OPTIMIZE`; and its `knowledge.md`). This skill **hands off**; it does not grade the user's image, does no compositing, no vignette/grain spatial pass, and no `.cube` itself unless explicitly combined with `photo-grading`. (Sub-steps inside this skill are still short.)

Historical note: the user's "apply + verify" requests are honored by chaining this skill into `photo-grading`, not by overloading this skill.

**Three explicit phases (restructured #23), run in order; tag output with `phase`:** **`phase: "lookup"`** (steps below 1-3 + Step 0) → **`phase: "translate"`** (step 4-5; recipe + ESTIMATED/OBSERVED + provenance) → **`phase: "apply_verify"`** (handoff; see `references/apply-and-verify.md`; **not this skill's grading**; `photo-grading`; `video→color-grading`). **Not three separate discoverable skills** — phases inside one `cinematic-reference-lookup`, with apply+verify delegated; honest (a separate `apply+verify` skill would need `photo-grading` and break this skill's trigger + scope).

### v2 measurement-driven pipeline (works even with NO vision; `photo-grading` v2 roadmap, implemented honestly)

**"Measure, don't eyeball." Correct first, grade second. Close the loop (max 2). Free/local. User decides. No vision required.** Bundled `scripts/` (NumPy+Pillow only; **no new deps**; no OpenCV/scikit-learn; `photo-grading` for apply/verify + `.cube`; no paid services). Honest: can't verify blind; no measured-numeric guarantees; my measured limits above. 

**Flow (Phase 8):**
- **Step 0** inspect source: `scripts/analyze_image.py IMAGE [--out report.json] [--max-side 1600]` → `schemas/image_report.schema.json` (cast, exposure, scene, skin, B&W, texture, dominant, OKLab/hue; note EXIF; **never download frames; source unmutated**). 
- **Step 1** choose look (**2-3 tappable** if vague). 
- **Step 2** recipe by tier **tier0** library `references/look_library.json` + `references/look-library.md`; **tier1** Film-Grab metadata (+Movies palette if any); **tier2** user reference `scripts/match_reference.py` (measured + Reinhard Lab transfer + skin protect; numbers only). `references/stock_and_camera_traits.md`, `references/cinematographer_tendencies.md`, `references/era_genre_priors.md`, `references/filmgrab-navigation.md`. Schema `schemas/look_recipe.schema.json`; **confidence** measured/viewed/metadata_only/memory; inspired-by. 
- **Step 3** correction-first (cast, exposure, blacks/whites; measured; no added clip; can't fix bad source). 
- **Step 4** grade: `scripts/compare_reports.py current.json recipe.json` → delta + correction + **3 intensities subtle/medium/bold** (cap sat; `PHOTO_GRADING`; B&W route; skip null-hue). **Calibration** `scripts/calibrate_tool.py` (honest; `references/tool_response.json`; `params_for_target`; can't verify; **on pure gray `PHOTO_GRADING` outputs sat 0/null!**). 
- **Step 5** verify: `scripts/guardrails.py` + `photo-grading inspect/analyze/score/PHOTO_OPTIMIZE/PHOTO_SCORE`; `PHOTO_CORRECTION`→`PHOTO_GRADING` plan→run; re-measure; **adjust residual; max 2 rounds; OBSERVED; honest remaining; skin ≤8 unless break; no new clip >1%; sat caps; grain-on-noisy; on flag reduce intensity.** 
- **Step 6** present before/after (original + graded, not reference frames); values OBSERVED/ESTIMATED + confidence + links. 
- **Step 7** exports: `scripts/make_lut.py` **`.cube` 33³ (LUT_3D_SIZE 33, 35937, 0-1; honest not 3°/3pt; `photo-grading PHOTO_OPTIMIZE` measured path)**; Resolve lift/gamma/gain; Lightroom; ffmpeg/CSS (**informational; `photo-grading` rejects filter injection**); saved recipe JSON. 

**Capability check** (no vision): measurement-only; never claim viewed. **No-trigger** explicit values etc. **`evals/evals.json`** (12 cases + honesty + copyright lint). 


## When to trigger

Trigger if any of these is true:

- The user names a film, director, cinematographer, genre, decade, camera or film stock as the target look.
- The user says "cinematic", "movie look", "film look", "like in <film>" without giving numbers.
- You are about to call a grading tool (for example `photo-grading`) and would otherwise be guessing hue/saturation values.

Skip it if the user already gave explicit values or a LUT, or only wants a technical fix.

## Workflow

Follow these steps in order. Keep the whole detour short: **at most 2 films, 5 frames and 2 palette posts total.**

### 0. Inspect the source first (the user's actual image)

**The reference is not a blank canvas.** Before matching a look, inspect the user's real photo and note it; the same teal-and-orange recipe lands differently on a warm sunset, a blue-cast night, or an underexposed indoor shot. Note:

- **White-balance cast** (warm/cool/green/magenta), **exposure**, **black point / white point**, **clipping**; 
- **Skin** present? **Day / night / interior**; **dominant hues already present**; **scene lighting** ("match light, not only color"); 
- **Low resolution / noise / compression** (protect texture; no added sharpening/clipping); 
- **What can't be seen** (can't-see honesty; don't assume).

**Correction before grading.** Neutralize the cast, set exposure + black/white point first (e.g. `photo-grading` `PHOTO_CORRECTION`/`WHITE_BALANCE`, measured `inspect`/`analyze`), **then** apply the look. (Currently this skill only mentions correction for black-and-white; this applies always.) **Reconcile** reference vs. source: adjust recipe to *this* image's cast/exposure/lighting/skin. If a measuring tool (`photo-grading inspect/analyze/score`) is available, **measure the source**; this skill itself does not grade or measure the user's image (see *Scope*). If images can't actually be viewed, say so + lower confidence (see *Reliability*).

### 1. Turn the request into a search target

Pick the most specific handle available, in this order: named film, then cinematographer, then director, then genre plus era plus mood. If the user's words are only a mood ("cold, lonely, night"), choose 1-2 films you know fit and say so in the final summary.

### 2. Choose the source and find the film

The two sites answer different questions. Use both when you can; use one if the other has nothing.

| Site | What it gives you | Best for |
| --- | --- | --- |
| Film-Grab (film-grab.com) | Many full frames per film, plus camera, lens and film stock when listed | Tonal feel: contrast, black level, tint in shadows and highlights, grain, skin tones |
| Movies In Color (moviesincolor.com) | Hand-built color palettes from a still, plus short notes on how color is used | Dominant hues and the palette relationship (complementary, analogous, muted, saturated) |

Rule of thumb: **palette from Movies In Color, tone and texture from Film-Grab.**

Finding a film:
- Use `web_search` first, for example `film-grab <film title>` or `moviesincolor <film title> color palette`. Search for the cinematographer's name too if the user named one.
- To browse, fetch an index page (see `references/filmgrab-navigation.md`): Film-Grab has cinematographer, director, genre, year and aspect-ratio indexes. Movies In Color has Films, Directors and Cinematographers pages and tag pages such as `/tagged/color%20palette`.
- Film-Grab film posts live at `https://film-grab.com/YYYY/MM/DD/<slug>/`. Movies In Color posts live at `https://moviesincolor.com/post/<id>/<slug>`.
- Movies In Color is an older Tumblr archive, with most posts from roughly 2014-2017. Newer films may only be on Film-Grab.

Only fetch URLs that came from the user, a search result, or a page you already fetched. Never invent URLs.

### 3. Read the posts

**Film-Grab post.** Collect title, year, director, cinematographer (DP), and camera, lenses, film stock and aspect ratio if listed. Then look at the gallery. If you can view images, look at 3-5 frames that show different conditions (a day exterior, a night or interior scene, a close-up with skin, a wide shot). If you cannot view images, say so and rely on the metadata and your knowledge of the film's look, labelled as lower confidence.

**Movies In Color post.** Read the palette image if you can view it, and read the author's notes on how color is used (for example "purple and blue night scene, warm faces"). Treat the palette as the author's interpretation of one still, not as a measurement. A palette shows which colors dominate, not how the image was graded.

### 4. Extract the look (what to observe)

For each frame you view, note in plain words:

| Aspect | What to note |
| --- | --- |
| Shadows | tint direction (teal, green, blue, warm brown, neutral), how deep and how lifted the blacks are, **black lift** |
| Midtones | skin tone treatment, overall saturation (muted / natural / rich), **midtone color/tint**, where mids sit |
| Highlights | tint (warm, cool, neutral), how bright and how soft the rolloff is, **highlight rolloff**, no clipping |
| Contrast | flat, medium, punchy, **contrast shape + any curve notes** (S-curve, lifted/dropped black point, white rolloff) |
| Saturation | **global saturation** + per-hue discipline (muted vs rich), harmony; proportions; dominant |
| Texture | grain level, softness, **halation or bloom** |
| Palette | 2-3 dominant colors and whether they are complementary (cross-check against a Movies In Color palette if you have one) |

### 5. Translate into grading values

Convert the notes into starting values using `references/filmgrab-navigation.md` (hue and saturation cheat sheet). Rules:

- Label every number **ESTIMATED**. These come from eyeballing compressed web stills, not from measurement.
- Prefer the lower end of a range. Overcooked grades date fast and a gentle grade is easy to push further.
- Keep skin tones natural unless the reference clearly breaks that rule.
- If a grading tool with an `analyze` or measurement command is available, run it on your own graded output and compare to what you observed. Measured values replace estimates and are then labelled OBSERVED.

**Richer recipe (don't drop what Step 4 saw).** Not just split-toning. Output *all* of these when observable, still **ESTIMATED** + sourced + reconciled with the *source* (Step 0):

- `PHOTO_CORRECTION` (correction-first + grade): WB temp/tint, exposure, **contrast + `tone_*` curve notes**, highlights/shadows, **blacks**, **whites**, **black lift**, **highlight rolloff**, **global `saturation` + `vibrance`**, **midtone color**, per-hue (`PHOTO_HSV`), `clarity`/`sharpness`, `grain`.
- `PHOTO_GRADING` split-toning: `shadows_hue/shadows_saturation`, `midtones_*`, `highlights_hue/highlights_saturation`, `global_*`, `blending`, `balance`. (Harmony + proportions + disciplined saturation + `PHOTO_HSV`/LUT…)
- **Texture notes:** `grain`, `halation`/`bloom`, softness. 

**Optional step: apply what the grading tool can't do.** `PHOTO_GRADING`/`PHOTO_CORRECTION`/`PHOTO_HSV`/`PHOTO_LUT_APPLY` don't do **grain, halation/bloom, spatial vignette, arbitrary curves** as first-class ops; if those are wanted, note a **separate deterministic post-processing step** (not this skill; `photo-grading` no spatial/filter injection). **Honest measured limits:** `PHOTO_HSV` hue capped ±40°; wheels rotate relatively (can't force greens→teal); constant-lightness LUTs preserve L but contrast ops aren't color-preserving; contrast affects color; **contrast≠sharpness**; **grain `PHOTO_CORRECTION grain` exists but is NOT byte-reproducible in `photo-grading` (unseeded ffmpeg noise)**; no added clipping goal; can't verify blind. **`.cube` LUT export** is `photo-grading` `PHOTO_OPTIMIZE`/`PHOTO_LUT_APPLY`, not this reference step.

**Saved recipe.** Offer a **saveable recipe JSON of derived numbers + provenance only** (no frames/pixels/filenames; copyright); mark ESTIMATED vs OBSERVED; reusable/tweakable.

#### Calibration — numbers aren't guesses (#3)

The cheat sheet can't assume `sat 20` means anything in *your* tool. **Calibrate on the actual grading tool + image**, don't trust invented precision (and the sandbox can't reach film-grab.com; never download frames):

- **Calibration step:** run the tool on a **neutral gray ramp/gradient** and measure what each setting actually does; **verify the tool's hue-angle convention** (e.g. `PHOTO_GRADING` wheel hue is **relative rotation, not absolute**; `photo-grading` `PHOTO_ANALYZE` uses **OKLab hue**; my `PHOTO_HSV` is per-family ±40°; `PHOTO_HSV` vs `PHOTO_GRADING` hue differ — don't copy one into the other). 
- **Measure on the user's own image + our own output**, not on reference frames. Use `photo-grading inspect/analyze/score` + `PHOTO_OPTIMIZE` (or equivalent); **OBSERVED replaces ESTIMATED**. 
- Carry my **measured limits** (Step 5); e.g. don't promise `green +65`, shadow-teal ~200°, or muted when measured sat rises; account for contrast-affects-color + no-added-clip.

#### Feedback loop — lookup→estimate→apply→compare→adjust (#4)

Stop guessing. After applying, **measure and reconcile; loop at most twice**. (Done by the grading skill/`photo-grading` or a combined pipeline; this skill's job is to supply a good recipe + honest labels.)

1. Apply (correction-first, then split-toning/per-hue/LUT + optional post). 
2. **Measure result** on our output: **shadow hue + saturation, highlight hue + saturation, black level + highlight clip + shadow clip, contrast/spread, midtone color, global saturation, skin hue** (and no-neon), via `inspect`/`analyze`/`score`. 
3. **Compare to recipe + to source**; adjust (but respect honest limits, no added clipping, no sat blowup, can't see). 
4. **Stop after at most two rounds.** Final values labeled **OBSERVED**; report what changed + what still differs. **ESTIMATED→OBSERVED is explicit.** (My own v1→v4 measured sessions: "stronger" isn't measured-better; can't verify blind.)

### 6. Come back to the task

Return to what the user originally asked for and continue it. Present a short **Reference summary** first, then proceed:

```
Reference used
- <Film> (<year>), dir. <director>, DP <name>, <camera / stock / aspect if known>
- Links: <Film-Grab post URL>, <Movies In Color post URL if used>

What I took from it (ESTIMATED)
- Shadows: <tint>, sat ~<n>
- Midtones: <note>
- Highlights: <tint>, sat ~<n>
- Contrast / texture: <note>

Proposed values
- shadows_hue <n>, shadows_saturation <n>, highlights_hue <n>, highlights_saturation <n>, blending <n>, balance <n>

Next: <the action you are now taking, e.g. running photo-grading plan/run>
```

If the user is working with `photo-grading-skill`, put the proposed values into a `PHOTO_GRADING` operation and run `plan` before `run`.

## Look choices + intensity; reliability

### Look direction + intensity options (#5)

"Cinematic" means different things. **Don't silently pick.** 

- **Offer 2-3 look directions as choices** (e.g. cold neo-noir, warm 70s, bleach-bypass grit, pastel symmetry, sodium-vapor noir…) tied to references. 
- **Output 3 intensity versions — subtle / medium / bold** — so the user compares instead of trusting one guess. (In `photo-grading`, can output `PHOTO_LUT_APPLY strength` / `PHOTO_OPTIMIZE` + `PHOTO_GRADING blending`.) 
- **Can't verify blind + can't claim measured better without measuring** (Step 5 loop); these are **ESTIMATED** starting points; user's taste + #6/#7 decide.

### Guardrails

- **Skin-tone check (#16):** after grading, **measure skin hue + keep in a sane band** unless the reference deliberately breaks it (`photo-grading` `PHOTO_SCORE` has **skin-hue guard**; `PHOTO_ANALYZE` skin-band; match light; can't see). 
- **Overcooking check (#17):** if **saturation spread / shadow tint / contrast** exceed limits, **auto-reduce**; **no added clipping + no neon + no saturation blowup + no shadow-teal promise**; `PHOTO_SCORE` **overcooked guard**; `PHOTO_OPTIMIZE` never returns worse; restraint; "less is better." 
- **Before/after (#18):** **side-by-side** output **original + our graded result** (not reference frames); `photo-grading`; can't hide.

### Reliability + fallbacks

- **Capability check (#6):** don't assume image viewing. If you **can't actually see** page images/frames (or palettes), say so, use **metadata + film knowledge**, label **lower confidence**; never fabricate what you saw. (Already partly in Step 3; explicit.) 
- **Confidence tiers, not just ESTIMATED (#7):** label each number one of **(a) viewed frames + palette**, **(b) metadata only**, **(c) from memory / film knowledge**; note site coverage. 
- **Movies In Color stale:** mostly 2014–2017; expect missing for recent films; **not a failure**; **Film-Grab alone valid**. 
- **Site down / no match:** try the other; if both fail, **one line**, fall back to own knowledge, **lower confidence**, continue. (existing) 
- **Tiered detour (#10):** not every "cinematic" request needs research. **tier 0** answer from knowledge + offer lookup; **tier 1** one film, one site; **tier 2** full workflow (2 films/5 frames/2 palettes). 
- **Free offline `.cube` LUT (#19):** numbers-only reusable LUT via `photo-grading`; not this step; no frame/pixel copying. 

### Output adapters (#19) + saved recipe (#20) + photo/video (#21)

- **Native `PHOTO_GRADING`.** 
- **Free offline `.cube` LUT:** numbers-only, reusable Resolve/Premiere/Lightroom/phone; **no copyright**; via `photo-grading` `PHOTO_OPTIMIZE --out`/`PHOTO_LUT_APPLY` + custom constant-L generators; **not this reference step**; no frame/pixel. **`.cube` can't do spatial grain/vignette/halation.** 
- **Resolve:** lift/gamma/gain or printer lights; (recipe note; not applied here). 
- **Lightroom:** color-grading panel values (not applied here). 
- **ffmpeg filter string / CSS filter:** for video/web use; **informational only — `photo-grading` rejects commands/argv/filter-strings; this skill applies nothing.** 
- **Saved recipe (#20):** JSON of **derived numbers + provenance only**; ESTIMATED vs OBSERVED; reuse/tweak; **no frames/pixels/filenames**. 
- **Photo vs video (#21):** this skill + `photo-grading` are **photo**. A **video** request → **ask log vs Rec.709** (and camera profile) + produce a **`.cube` LUT**; **handoff to `color-grading`** (the video sibling skill), not `photo-grading`. 

## Rules and etiquette

- **Copyright.** Film-Grab stills and the stills behind Movies In Color palettes are copyrighted film frames, shown there under fair dealing or similar educational use. Use them to study a look only. The Movies In Color palettes are also the site author's creative work, so do not copy palette images.
  - Never download, save, bundle, re-host or embed frames in outputs, repos or packages.
  - Never write the frames' pixels or filenames into deliverables. Link to the Film-Grab post instead.
  - Numbers you derive (hue, saturation, contrast notes) are fine to keep and share.
- **Be gentle with the sites.** Both are small, independent projects. No bulk crawling, no more than the handful of pages needed, no repeated re-fetching.
- **Quote sparingly.** Paraphrase the post's metadata. Quote at most one short phrase and never reproduce captions or article text.
- **Be honest about limits.** Web stills are compressed, usually SDR grabs from home-video encodes. They approximate a film's look and are not its exact grade. Say "inspired by" and never claim to reproduce a film's grade.
- **The user decides.** Offer the proposed values as a starting point and invite adjustment. Do not present the reference's look as objectively correct.
- **If a site is unreachable** (blocked, down, or no matching film), try the other one. If both fail, say so in one line, fall back to your own knowledge of the look, label the values lower-confidence, and continue.
