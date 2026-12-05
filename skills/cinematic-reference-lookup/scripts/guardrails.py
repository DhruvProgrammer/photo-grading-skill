#!/usr/bin/env python3
"""guardrails.py — run on graded output; flag skin drift, new clipping, saturation caps, grain-on-noisy.

Phase 7. Compares output image_report (analyze_image.py) vs source + recipe. **No grading.** Pure stdlib.
On a flag, caller reduces intensity (bold->medium->subtle) and re-verifies (Phase 4, max 2 rounds).
Honest heuristics; can't verify blind; `photo-grading` `PHOTO_SCORE` has its own skin/overcooked guards.
CLI: python guardrails.py output.json [--source source.json] [--recipe recipe.json]
     [--skin-max-drift 8] [--clip-max 1.0] [--sat-cap 45] [--zone-sat-cap 45] [--noise-max 2]
"""
import argparse, json, sys
from pathlib import Path


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8-sig")) if p else {}


def circular_diff(a, b):
    if a is None or b is None:
        return None
    return abs(((b - a + 180.0) % 360.0) - 180.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("output"); ap.add_argument("--source", default=None); ap.add_argument("--recipe", default=None)
    ap.add_argument("--skin-max-drift", type=float, default=8.0); ap.add_argument("--clip-max", type=float, default=1.0)
    ap.add_argument("--sat-cap", type=float, default=45.0); ap.add_argument("--zone-sat-cap", type=float, default=45.0)
    ap.add_argument("--noise-max", type=float, default=2.0)
    a = ap.parse_args()
    out = load(a.output); src = load(a.source); rec = load(a.recipe)
    flags = []

    # skin hue drift vs original (unless recipe skin_policy break)
    break_skin = rec.get("skin_policy") == "break"
    src_skin = src.get("content", {}).get("skin_hue_median"); out_skin = out.get("content", {}).get("skin_hue_median")
    drift = circular_diff(src_skin, out_skin)
    if not break_skin and drift is not None and drift > a.skin_max_drift:
        flags.append({"check": "skin_hue_drift", "drift_deg": round(drift, 1), "max": a.skin_max_drift, "src": src_skin, "out": out_skin})

    # new clipping vs source, either direction > clip_max
    ot = out.get("tone", {}); st = src.get("tone", {})
    for k in ("clip_black_pct", "clip_white_pct"):
        o = ot.get(k, 0.0); s = st.get(k, 0.0); added = o - s
        if added > a.clip_max:
            flags.append({"check": "new_clipping", "kind": k, "added_pct": round(added, 2), "max": a.clip_max, "out": o, "src": s})

    # global saturation cap + any zone cap
    og = out.get("global", {}).get("mean_sat", 0.0)
    if og > a.sat_cap:
        flags.append({"check": "global_saturation_cap", "mean_sat": og, "cap": a.sat_cap})
    for z in ("shadows", "midtones", "highlights"):
        zs = out.get(z, {}).get("sat")
        if zs is not None and zs > a.zone_sat_cap:
            flags.append({"check": "zone_saturation_cap", "zone": z, "sat": zs, "cap": a.zone_sat_cap})

    # grain suggested on already noisy image
    noise = out.get("texture", {}).get("noise_est", src.get("texture", {}).get("noise_est", 0.0)) or 0.0
    # roadmap: flag "grain SUGGESTED on an already noisy image" — only if grain is suggested in the recipe,
    # NOT merely because the image itself is noisy (grain_ok=false). Honest.
    grain = rec.get("texture", {}).get("grain") not in (None, "none", False)
    if grain and noise > a.noise_max:
        flags.append({"check": "grain_on_noisy", "noise_est": noise, "max": a.noise_max, "note": "grain suggested on noisy image; reduce grain; noise_est>2"})

    result = {"schema": "cinematic-reference-lookup/guardrails@1", "pass": len(flags) == 0, "flags": flags,
              "action": "reduce intensity (bold->medium->subtle) + re-verify (Phase 4, max 2 rounds)" if flags else "ok",
              "honesty": "heuristics; can't verify blind; photo-grading PHOTO_SCORE has skin/overcooked guards; not a measured-taste claim",
              "thresholds": {"skin_max_drift": a.skin_max_drift, "clip_max": a.clip_max, "sat_cap": a.sat_cap, "zone_sat_cap": a.zone_sat_cap, "noise_max": a.noise_max}}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
