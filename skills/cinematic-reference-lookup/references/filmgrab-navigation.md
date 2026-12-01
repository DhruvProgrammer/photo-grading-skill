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
