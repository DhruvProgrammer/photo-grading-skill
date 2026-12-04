#!/usr/bin/env python3
"""compare_reports.py — current.json + recipe.json -> delta + suggested params + 3 intensities.

Phase 3. NumPy/Pillow-free (pure stdlib JSON). NOT a grading engine. 

HONEST LIMITS: grading params are ESTIMATED, **NOT Phase-2-inverted** unless a `tool_response.json`
calibration table exists (it does not by default; hue conventions can't be verified blind; `PHOTO_GRADING`
wheel hue is RELATIVE rotation, `photo-grading` `PHOTO_ANALYZE` uses OKLab hue, `PHOTO_HSV` per-family
±40°; can't force greens→teal past tool limits; shadows source-blue can't reach ~200° teal in additive
constant-lightness; contrast affects color; no added clipping; can't verify blind; no measured claims).
Correction-first. Skip hue when `hue` null; B&W route. Values clamped to valid tool ranges. 

CLI: python compare_reports.py current.json recipe.json [--out out.json] [--intensity 1.0]
"""
import argparse, json, sys
from pathlib import Path

SCHEMA = "cinematic-reference-lookup/compare@1"


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def circular_diff(a, b):
    """shortest signed circular diff a->b in degrees (-180..180)."""
    if a is None or b is None:
        return None
    return ((b - a + 180.0) % 360.0) - 180.0


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8-sig"))


def get(d, *keys, default=None):
    for k in keys:
        d = d.get(k, {}) if isinstance(d, dict) else {}
    return d if d != {} else default


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("current"); ap.add_argument("recipe"); ap.add_argument("--out", default=None); ap.add_argument("--intensity", type=float, default=1.0)
    a = ap.parse_args()
    cur = load(a.current); rec = load(a.recipe)

    is_bw = bool(get(cur, "content", "is_bw", default=False)) or bool(rec.get("is_bw")) or rec.get("midtones", {}).get("hue") is None and rec.get("shadows", {}).get("hue") is None and rec.get("highlights", {}).get("hue") is None

    # ---- correction-first (applied BEFORE grading) ----
    correction = []
    tone = cur.get("tone", {})
    # cast neutralization
    cast = cur.get("cast", {})
    if cast.get("label") not in (None, "neutral"):
        # qualitative only; exact temp/tint need calibration; flag + estimate honest
        correction.append({"param": "white_balance", "suggestion": "neutralize cast first (match neutral / true-white; verify; calibration not available)",
                           "current_label": cast.get("label"), "kelvin_shift_est": cast.get("kelvin_shift_est"), "apply_before_grading": True})
    # exposure toward recipe midtone luma / target black/white
    cur_mid_luma = cur.get("midtones", {}).get("luma_mean")
    tgt_mid = rec.get("midtones", {}).get("luma_mean")
    tgt_black = rec.get("tone", {}).get("black_level"); tgt_white = rec.get("tone", {}).get("white_level")
    cur_p5 = tone.get("p5"); cur_p95 = tone.get("p95")
    if cur_mid_luma is not None and tgt_mid is not None:
        correction.append({"param": "exposure", "delta_luma": round(tgt_mid - cur_mid_luma, 1), "apply_before_grading": True})
    if tgt_black is not None and cur_p5 is not None:
        correction.append({"param": "blacks", "delta": round(clamp(tgt_black - cur_p5, -100, 100), 1), "target_black_level": tgt_black, "apply_before_grading": True})
    if tgt_white is not None and cur_p95 is not None:
        correction.append({"param": "whites", "delta": round(clamp(tgt_white - cur_p95, -100, 100), 1), "target_white_level": tgt_white, "apply_before_grading": True})
    tgt_contrast = rec.get("tone", {}).get("contrast"); cur_contrast = tone.get("contrast_ratio")
    if tgt_contrast is not None and cur_contrast is not None:
        correction.append({"param": "contrast", "note": "adjust to reach target contrast; contrast affects color; re-measure per-hue; no added clip",
                           "target": tgt_contrast, "current_ratio": cur_contrast, "apply_before_grading": True})

    # ---- per-zone grading deltas ----
    zones_out = {}
    for z in ("shadows", "midtones", "highlights"):
        cur_z = cur.get(z, {}); tgt_z = rec.get(z, {})
        hue_diff = circular_diff(cur_z.get("hue"), tgt_z.get("hue"))
        sat_diff = (tgt_z.get("sat", 0) - cur_z.get("sat", 0)) if (tgt_z.get("sat") is not None and cur_z.get("sat") is not None) else None
        zones_out[z] = {
            "current_hue": cur_z.get("hue"), "target_hue": tgt_z.get("hue"), "hue_diff_deg": None if hue_diff is None else round(hue_diff, 1),
            "current_sat": cur_z.get("sat"), "target_sat": tgt_z.get("sat"), "sat_diff": None if sat_diff is None else round(sat_diff, 1),
            "skip_hue": hue_diff is None, "note": "hue skipped (null/<5% sat)" if hue_diff is None else None,
        }

    def grading_for_zone(z, scale):
        zo = zones_out[z]
        if is_bw:
            return None
        if zo["skip_hue"] and zo["sat_diff"] is None:
            return None
        out = {}
        # ESTIMATED relative wheel rotation (NOT calibrated inverse; honest)
        if not zo["skip_hue"] and zo["hue_diff_deg"] is not None:
            out["hue"] = round(clamp(zo["hue_diff_deg"] * scale, -100, 100), 1)   # relative rotation estimate
        if zo["sat_diff"] is not None:
            out["saturation"] = round(clamp(zo["sat_diff"] * scale, -100, 100), 1)
        return out or None

    blending = rec.get("blending"); balance = rec.get("balance")
    base_grading = {
        "shadows": grading_for_zone("shadows", a.intensity),
        "midtones": grading_for_zone("midtones", a.intensity),
        "highlights": grading_for_zone("highlights", a.intensity),
        "global_sat_delta": None if is_bw or rec.get("global_sat") is None else round(clamp(rec["global_sat"] * a.intensity, -100, 100), 1),
        "blending": clamp(int(blending) if isinstance(blending, (int, float)) else 50, 0, 100),
        "balance": clamp(int(balance) if isinstance(balance, (int, float)) else 0, -100, 100),
        "photo_grading_param_names": {"shadows": ["shadows_hue", "shadows_saturation"], "highlights": ["highlights_hue", "highlights_saturation"],
                                       "midtones": ["midtones_hue", "midtones_saturation", "midtones_luminance", "midtones_*"], "global": ["global_*"],
                                       "blending": "blending", "balance": "balance"},
        "note": "ESTIMATED; not calibrated inverse; PHOTO_GRADING hue relative; PHOTO_HSV ±40°; can't verify; no added clip; re-measure OBSERVED ≤2.",
    }

    # ---- three intensity versions (subtle/medium/bold) ----
    def scaled(scale):
        return {
            "intensity": scale,
            "correction": correction,  # correction-first unaffected by intensity scaling here; re-verify
            "grading": {
                "shadows": grading_for_zone("shadows", scale * a.intensity),
                "midtones": grading_for_zone("midtones", scale * a.intensity),
                "highlights": grading_for_zone("highlights", scale * a.intensity),
                "global_sat_delta": None if is_bw or rec.get("global_sat") is None else round(clamp(rec["global_sat"] * scale * a.intensity, -100, 100), 1),
                "blending": base_grading["blending"], "balance": base_grading["balance"],
            },
        }

    intensities = {"subtle": scaled(0.5), "medium": scaled(0.75), "bold": scaled(1.0)}

    out = {
        "schema": SCHEMA,
        "is_bw": is_bw,
        "correction_first": correction,
        "delta": zones_out,
        "grading": base_grading,
        "three_intensities": intensities,
        "skin_policy": rec.get("skin_policy", "protect"),
        "route_bw": "PHOTO_CORRECTION saturation -100 + contrast + blacks/whites; wheels not right tool for B&W" if is_bw else None,
        "honesty": "ESTIMATED; NOT Phase-2-inverted (no tool_response.json); can't verify; no added clip/neon/sat-blowup; "
                   "PHOTO_GRADING relative hue; PHOTO_HSV ±40°; shadows-blue~263 not ~200 teal; contrast affects color; "
                   "guardrails + OBSERVED re-measure ≤2 (guardrails.py / photo-grading score); can't claim reproduce.",
    }
    text = json.dumps(out, indent=2)
    if a.out:
        Path(a.out).write_text(text + "\n", encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
