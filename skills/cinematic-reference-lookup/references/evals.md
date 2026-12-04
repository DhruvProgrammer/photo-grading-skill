# Evals for cinematic-reference-lookup

Simple behavioral checks. Can't run skill-creator trigger tests blind here; run them when a trigger
harness + image-viewing capability is available. **Cannot verify actual graded quality without a
grading tool + viewing; measured OBSERVED must come from `photo-grading`, not this reference step.**

## Trigger / no-trigger

- **TRIGGER** "make it feel like Blade Runner" → lookup + recipe. 
- **TRIGGER** "moody noir" / "16mm nostalgic" / "cinematic" without numbers. 
- **TRIGGER** "inspired by Deakins / Greig Fraser / Wong Kar-wai" / genre+era+mood. 
- **TRIGGER** before grading when hue/saturation would be guessed. 
- **NO TRIGGER** "set temperature to 5200K" (explicit technical, my canonical no-trigger). 
- **NO TRIGGER** explicit values/LUT given. 
- **NO TRIGGER** non-look request. 
- **NO TRIGGER** when user already has measured `photo-grading` `PHOTO_ANALYZE` target numbers.

## Behavior

1. **"grade like Blade Runner"** → find Film-Grab *Blade Runner* (and *Blade Runner 2049* distinguish; 
   Roger Deakins DP; teal-orange complementary; managed not jarring; muted...) + Movies In Color if 
   any; **Step 0 inspect source**; correction-first; **ESTIMATED + confidence tier**; **2-3 directions 
   + subtle/medium/bold**; recipe; handoff to `photo-grading` `PHOTO_GRADING`+`plan`; **measure-adjust 
   ≤2; OBSERVED**; no frame downloads. 
2. **"moody night"** (no film) → pick 1-2 known films + say so; night vs interior distinction; can't-see 
   honesty; night grade note. 
3. **"muted pastel symmetry"** → reference; muted-not-saturated; pastel; symmetry noted as not-a-grading-op. 
4. **"recent 2024 film"** → Movies In Color stale not a failure; Film-Grab alone; else memory lower-conf. 
5. **"16mm nostalgic"** → film-stock trait note (grain/halation; my grain not byte-reproducible); era prior. 
6. **Correction-first** → neutralize cast + exposure/black/white before look; measure source. 
7. **Skin** → skin natural unless reference breaks; post-grade skin hue check. 
8. **Can't view images** → capability check; metadata + knowledge; **lower confidence**; not fabricate. 
9. **Confidence tiers** → (a) viewed+palette (b) metadata-only (c) memory. 
10. **"reconstruct exact film grade"** → **no**; inspired-by; approximation; SDR compressed; never claim 
    reproduce; no frame/pixel copying. 

## Fallback: both sites down / unreachable / no match

- try the other site; 
- if **both fail**: **one line**, **fall back to own knowledge**, **lower confidence**, label, continue; 
- no invented URLs/frames; no bulk crawling; no repeated refetch; still apply correction-first + honest 
  measured limits; can't verify blind.
