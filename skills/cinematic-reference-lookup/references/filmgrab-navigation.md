# Reference sites: navigation and look cheat sheet

## Contents
1. Where things are on film-grab.com
2. Where things are on moviesincolor.com
3. Using the two sites together
4. Searching tips
5. Hue and saturation cheat sheet
6. Look vocabulary to starting values
7. Example

## 1. Where things are on film-grab.com

Index pages (all linked from the site's top menu):

| Want | Page |
| --- | --- |
| Films by cinematographer | https://film-grab.com/browse-by-artist/dops-a-z/ |
| Films by director | https://film-grab.com/browse-by-artist/directors-a-z/ |
| Production designers | https://film-grab.com/browse-by-artist/production-designers-a-z/ |
| Costume designers | https://film-grab.com/browse-by-artist/costume-designers-a-z/ |
| By genre | https://film-grab.com/browse-by-category/genre/ |
| By year | https://film-grab.com/browse-by-category/movies-by-year/ |
| By aspect ratio | https://film-grab.com/browse-by-category/aspect-ratio/ |
| By country | https://film-grab.com/browse-by-category/country-a-z/ |
| All films | https://film-grab.com/movies-a-z/ |
| Random film | https://film-grab.com/?redirect_to=random |

Film posts look like `https://film-grab.com/2026/11/28/force-of-evil/`. The date in the URL is the posting date, not the film's year.

Some posts list technical details (director, DP, camera, lenses, film stock, aspect ratio). Not all do. Use them as tags for the look, for example "Arri Alexa + anamorphic" or "16mm Kodak".

## 2. Where things are on moviesincolor.com

Movies In Color is a Tumblr-hosted blog that turns film and TV stills into color palettes and adds short notes on how color is used. Its posts date mostly from about 2014 to 2017, so it is thin on recent films.

| Want | Page |
| --- | --- |
| Films | https://moviesincolor.com/films |
| Directors | https://moviesincolor.com/directors |
| Cinematographers | https://moviesincolor.com/cinematographers |
| About the project | https://moviesincolor.com/about |
| Posts with palettes | https://moviesincolor.com/tagged/color%20palette |
| A tag page (film, director, DP, show) | `https://moviesincolor.com/tagged/<tag>` (spaces as `%20`) |
| Older posts | `https://moviesincolor.com/page/2`, `/page/3`, ... |

Post URLs look like `https://moviesincolor.com/post/<id>/<slug>`. Posts often name the cinematographer (for example "Cinematography: Adam Arkapaw"), which makes them a good bridge to the cinematographer's other work on Film-Grab.

What a post contains: one still or several, the palette swatches built from them, and sometimes notes such as "purple and blue night scene, contrast with warm faces." Occasionally there are insights from filmmakers or colorists.

How to read a palette:
- Dominant swatches show which hues carry the image. Estimate their hue angles using the cheat sheet in section 5.
- The relationship between swatches tells you the scheme: complementary (orange/teal), analogous (blues and greens together), or monochrome.
- Swatch saturation shows how muted or rich the palette is.
- A palette says nothing about contrast, black level or grain. Get those from Film-Grab frames.

## 3. Using the two sites together

| Step | Source | Output |
| --- | --- | --- |
| Find the dominant hues and scheme | Movies In Color palette | e.g. "teal 190 and orange 35, complementary, muted" |
| Check tonal feel | Film-Grab frames | e.g. "lifted blacks, soft highlights, medium contrast, light grain" |
| Check shooting details | Film-Grab metadata | e.g. "Arri Alexa, anamorphic, 2.39:1" |
| Combine | you | wheel values plus correction notes, labelled ESTIMATED |

If the two disagree (for example the palette looks warmer than the frames), trust the frames for tone and say that the palette is an interpretation.

## 4. Searching tips

- `web_search` with `film-grab <film title>` is usually the fastest route to a Film-Grab post. For palettes, try `moviesincolor <film title>` or `moviesincolor <cinematographer>`.
- To find a cinematographer's body of work, search `film-grab <DP name>` or use the DP A-Z index.
- For mood-only requests, browse by genre and year, then pick one or two films you know match the mood.
- Pick frames that show different conditions: day, night or interior, a skin close-up, a wide shot.
- Do not fetch constructed URLs. Only fetch URLs that appeared in search results, in a page you already fetched, or in the user's message.

## 5. Hue and saturation cheat sheet

Hue is in degrees on the color wheel (matches `*_hue` parameters in photo-grading-skill).

| Color | Hue (deg) |
| --- | --- |
| Red | 0 |
| Orange | 25-40 |
| Gold / yellow | 45-60 |
| Green | 100-130 |
| Cyan / teal | 180-195 |
| Blue | 210-230 |
| Purple | 270-290 |
| Magenta / pink | 310-330 |

Saturation (0-100) starting points:

| Strength | Range | Feels like |
| --- | --- | --- |
| Hint | 3-8 | barely there, keeps skin natural |
| Subtle | 10-18 | classic restrained grade |
| Moderate | 20-30 | clearly stylized |
| Strong | 35-50 | bold, graphic, easy to overcook |

Other controls: `blending` 0-100 (default 50, higher = stronger overall effect), `balance` -100..100 (moves the shadow/midtone/highlight boundaries; positive = wider midtones).

## 6. Look vocabulary to starting values

These are starting points only. Always treat them as ESTIMATED and adjust after viewing the reference.

| What you see | Shadows | Midtones | Highlights |
| --- | --- | --- | --- |
| Teal & orange | hue 190, sat 20-25 | neutral | hue 40, sat 10-20 |
| Cold night / noir | hue 215, sat 25-30 | sat 5 or less | hue 45, sat 5-8 |
| Warm nostalgic | soft neutral or gold, sat 5-10 | hue 40, sat 10-15 | hue 30, sat 12-18 |
| Cool clinical | hue 205, sat 12-18 | neutral gray | neutral |
| Muted vintage | hue 185, sat 8-12 | desaturated | hue 50, sat 5-8 |
| Autumn dusk | hue 25, sat 15 (deep brown) | hue 20, sat 12 (rust) | hue 28, sat 20 (burnt orange) |
| 16mm / filmic, soft | lifted blacks, slight warm or green, sat 5-10 | natural | soft warm, sat 5-10 |

For black-and-white references, note that grading wheels are not the right tool. Report it and suggest desaturation plus contrast adjustments through `PHOTO_CORRECTION` (`saturation` -100, `contrast`, `blacks`, `whites`).

## 7. Example

User: "Grade this street photo like a moody night scene from a neo-noir."

1. Target: genre plus mood. Choose one neo-noir film you know fits, then find its Film-Grab post with `web_search`. Also search `moviesincolor` for the film or its cinematographer.
2. Fetch the Film-Grab post, note DP, camera, aspect ratio, and view 3-4 night frames. If a Movies In Color palette exists, read its dominant swatches and notes.
3. Observations: blue-teal shadows (palette and frames agree), low-saturation midtones, small warm accents from street lights, medium-high contrast (from frames).
4. Proposed values (ESTIMATED): shadows hue 210 sat 25, midtones sat 5, highlights hue 45 sat 8, blending 60, balance -10.
5. Return to the task: show the Reference summary, then build the `PHOTO_GRADING` request and run `plan` before `run`.


> **Calibration honesty (#3):** the numeric `hue`/`sat` values in this table (and any cheat-sheet numbers)
> are **uncalibrated ESTIMATED starting points**, not measured facts. **Calibrate on the actual grading
> tool** (neutral gray ramp + measure on user image + own output; verify hue-angle convention: `PHOTO_GRADING`
> wheel hue is **relative rotation, not absolute**; `photo-grading` `PHOTO_ANALYZE` uses **OKLab hue**;
> `PHOTO_HSV` per-family ±40°; `PHOTO_GRADING` hue 0-360 differs from `PHOTO_HSV` and OKLab). **Can't force
> source-green→teal past tool limits; shadows already blue-violet ~263° can't reach ~200° teal in additive
> constant-lightness LUT; contrast affects color; contrast≠sharpness; no added clipping; can't verify blind;
> measured limits in SKILL.md.** Lower-end + ESTIMATED + adjust after viewing + measure→adjust ≤2 (OBSERVED).

### Additional look vocabulary (ESTIMATED; reconcile with source + calibration)

| Look | Shadows | Midtones | Highlights | Notes |
| --- | --- | --- | --- | --- |
| Bleach bypass | deep, low-sat, slight cool | reduced sat | slightly flat, not blown | cold gritty; silver retention; not pure B and W |
| Day-for-night | lifted/cool blue teal | cooled | cool, no warm sun | motivated; no added clipping; preserve readability |
| Cross-process | shifted greens/blues | unusual per-hue | shifted | E-6/C-41 cross; experimental; disciplined |
| Pastel symmetry | soft, low-contrast | pastel, low sat | soft | symmetry is composition, not a grading op |
| Sodium-vapor noir | deep teal/navy | muted | warm sodium amber/orange accents | source shadows blue; no shadow-teal guarantee |
| Neon night | teal/cyan + magenta accents | muted | warm/cool neon | no neon added beyond source; no clipping; managed |
| 70s grain | lifted blacks, warm | warm amber, slightly flat | warm | grain/halation; `PHOTO_CORRECTION grain` exists but NOT byte-reproducible; separate post |
| 90s music-video | cool blue/teal | saturated disciplined | contrast | high contrast; vignette separate; not sat blowup |
| Skip bleach / film-out | retained contrast, subtle tint | retained | retained | *The Batman* (2022) film-out not bleach bypass; no invented |
| Split complementary | teal base + adjacent accent | complementary accent | adjacent to complement | less tension; "hard to mess up" |
| Double split / quadratic | hue in blacks + pairs | paired complements | paired | disciplined; dominant + proportions |
| Accented analogous | adjacent + one opposite accent | adjacent | adjacent | warm accent on cool or vice versa |
| Monochromatic (Sin City) | one hue deep | one hue | one hue | reds→orange + desat others; disciplined |
| Hexadic | 6 balanced | 6 | 6 | complex; "less is better" usually |

## Film-stock / camera trait table (#12; NOT grading numbers; film-stock metadata often listed on Film-Grab)

*(Estimated tendencies; real result depends on light/exposure; not measured; can't see; calibration still required.)*

| Stock / system | Tendency | Grading relevance (honest) |
| --- | --- | --- |
| Kodak Vision3 500T (tungsten) | warm in daylight, balanced tungsten, grain, warm halation | warm bias; WB; grain/halation separate; not a fixed grade |
| Kodak Vision3 250D (daylight) | daylight balanced, finer grain | day exterior; WB; not guaranteed |
| Kodak Portra (stills) | natural skin, soft, muted | skin; muted; reconcile with actual |
| Cinestill 800T | 800T tungsten + **red halation around lights** | warm night; red halation separate; no added clip; can't measure blind |
| Fuji Eterna | cinema, muted, smooth | muted; reconcile |
| ARRI (Alexa LF/CLA etc.) | clean, wide latitude, natural color | highlight recovery; my *The Batman* Alexa note; not a fixed grade |
| RED | detailed, high resolution, log options | log vs Rec709 note; correction-first; calibration |
| 16mm | grain, softer, less resolution | protect low-res; grain separate; not byte-reproducible; no sharpening |
| Film-out / interpositive / skip bleach (e.g. *The Batman* 2022) | not bleach bypass; retained contrast/tint | no invented; reconcile |
| Night WB / artificial light | mixed temperatures, casts | correction-first WB; don't invent teal; measure |

## Cinematographer tendency table (#13; human-readable tendencies, NOT measured numbers)

*(Estimated, sourced tendencies; not a fixed recipe; reconcile with actual frames + source; can't see.)*

| Cinematographer | Tendency |
| --- | --- |
| Roger Deakins | motivated lighting, restraint, naturalistic, disciplined contrast, careful color |
| Emmanuel Lubezki | natural light, wide, available light, immersive |
| Darius Khondji | texture, warmth, classic cinematic, controlled |
| Vittorio Storaro | **saturated, symbolic color**, color as meaning |
| Peter Doyle | **green + magenta**, **mixed temperatures**, stylized |
| Greig Fraser | *The Batman* urban noir, steel-teal + amber, film-out, controlled; desaturated; (also Dune) |
| Claire Mathon | naturalistic, soft, subtle |
| Rachel Morrison | naturalistic, emotional, available light |
| Hoyte van Hoytema | IMAX scale, controlled, (natural + artificial) |
| Bradford Young | mood, low-light, texture, subtle color |

*(Estimated; verify against actual reference frames; no numeric recipe; can't claim reproduce.)*

## Era / genre prior (#14; starting bias, NOT a fixed recipe; reconcile with actual film + source)

- **1970s:** lifted blacks, warm, lower contrast, grain.
- **1980s:** neon, high contrast, saturated, cool/warm mixed.
- **2000s:** desaturated, **teal-and-orange**, controlled.
- **2010s+ digital:** clean, disciplined, retained; reconcile; can't invent.
- **Genres:** noir/neo-noir (cool shadows + warm accents, low sat, high contrast, deep shadows w/ texture),
  sci-fi (cool/neon, split, no added clip), western (warm + dusty + low sat + halation), horror (cold +
  desaturated + heavy shadow w/ structure, no crush), romance (warm + soft + pastel + restraint),
  documentary/naturalistic (restraint, accurate, match light). ESTIMATED; calibrate; can't verify.

## Day / night / interior recipes (#15; a film has several grades; pick what matches THIS photo's lighting)

| Lighting | Typical | Reconcile with source (Step 0) |
| --- | --- | --- |
| Day exterior | naturalistic, restrained, match WB | day source; correct first; don't invent night |
| Night | teal/cool shadows + small warm accents, motivated, no crush | source already blue ~263°; no shadow-teal guarantee; no added clip |
| Interior | motivated, mixed temperatures, warm/cool, restrained | match actual lights; WB; can't invent; source-cast |
| Single photo | **one grade matching THIS photo's lighting**, not whole-film assumption | Step 0; can't see; measure source + output |

## Bundled look library fast path (#8; derived recipe only, no frames; still verify + calibrate)

*Common looks; **ESTIMATED**; **no web trip needed for a starting point; live lookup = "go deeper"**;
reconcile with source + measure OBSERVED; can't claim reproduce; no frame/pixel copying.*

Blade Runner 2049, Blade Runner, Drive, Moonlight, Mad Max: Fury Road, Amélie, Kill Bill, Wes Anderson
(Moonrise Kingdom), *The Batman* (2022) Gotham, *The Matrix* green, Sin City, cold noir, warm 70s,
bleach-bypass grit, pastel symmetry, sodium-vapor noir, neon night, day-for-night, cross-process,
split-complementary teal-orange, accented-analogous, double-split, monochromatic, muted vintage,
autumn dusk, cool clinical, 16mm filmic, Technicolor bright, restrained Deakins-style, natural-light
Lubezki-style, symbolic Storaro-style, green+magenta Doyle-style, skip-bleach film-out, skip-bleach
Gotham. (See rows above + `photo-grading` `knowledge.md`.) **Not a measured recipe; not exhaustive.**
