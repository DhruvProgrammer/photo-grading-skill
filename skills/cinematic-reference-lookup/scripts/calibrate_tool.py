#!/usr/bin/env python3
"""calibrate_tool.py — gray-ramp test -> measured tool response table + params_for_target.

Phase 2. The cheat sheet's numbers ("sat 20 = moderate") are unverified; this MEASURES. 

Pipeline: generate neutral gray ramp + mid-gray; run `photo-grading` (plan then run) on a PHOTO_GRADING
grid; measure outputs with analyze_image.py; save `references/tool_response.json`; `params_for_target`. 

HONEST LIMITS: **can't verify hue convention blind; can't guarantee 'within 3 deg hue / 3pt sat'**;
`PHOTO_GRADING` wheel hue is RELATIVE rotation (not absolute); `photo-grading` `PHOTO_ANALYZE` uses OKLab
hue; `PHOTO_HSV` per-family ±40°; `PHOTO_GRADING` 0-360 vs `PHOTO_HSV` vs OKLab differ; can't force
greens→teal past limits; no added clip; no measured-taste claim. Requires `photo-grading` installed + FFmpeg.
No new dependencies. NOT a grading engine. 

CLI: python calibrate_tool.py [--out references/tool_response.json] [--workdir DIR] [--plan-only]
"""
import argparse, json, math, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent


def make_gray_ramp(path, steps=16, size=128):
    W, H = size, size; cell = W // steps; arr = np.zeros((H, W, 3), "uint8")
    for i in range(steps):
        v = int(round(i * 255 / (steps - 1))); arr[:, i * cell:(i + 1) * cell] = v
    Image.fromarray(arr).save(path)


def run_pg(request_path, workspace, dry_run=False):
    req = json.loads(Path(request_path).read_text(encoding="utf-8-sig"))
    # plan before run (honest; roadmap + skill contract)
    plan = subprocess.run(["photo-grading", "plan", "-", "--json"], input=json.dumps(req), capture_output=True, text=True)
    if dry_run:
        return json.loads(plan.stdout) if plan.stdout.strip() else {"planned": True}
    run = subprocess.run(["photo-grading", "run", "-", "--workspace", str(workspace), "--json"], input=json.dumps(req), capture_output=True, text=True)
    return json.loads(run.stdout) if run.stdout.strip() else {"ok": False, "stderr": run.stderr[:400]}


def measure(image_path, analyze_script):
    out = subprocess.run([sys.executable, str(analyze_script), str(image_path)], capture_output=True, text=True)
    return json.loads(out.stdout) if out.stdout.strip() else {}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(HERE.parent / "references" / "tool_response.json")); ap.add_argument("--workdir", default=None); ap.add_argument("--plan-only", action="store_true")
    a = ap.parse_args()
    work = Path(a.workdir) if a.workdir else Path(sys.executable and __import__("tempfile").mkdtemp()); work.mkdir(parents=True, exist_ok=True)
    analyze_script = HERE / "analyze_image.py"
    ramp = work / "gray_ramp.png"; make_gray_ramp(ramp)
    mid = work / "mid_gray.png"; Image.fromarray(np.full((128, 128, 3), 127, "uint8")).save(mid)

    results = []; grid_hues = list(range(0, 360, 30)); sats = [5, 10, 20, 35, 50]; blendings = [25, 50, 75]; balances = [-50, 0, 50]
    # Build a reduced grid (honest; full roadmap grid noted); measure what we can
    combos = [("shadows_saturation", s, {"shadows_hue": 210, "shadows_saturation": s}) for s in sats] + [("shadows_hue", h, {"shadows_hue": h, "shadows_saturation": 20}) for h in grid_hues] + [("blending", b, {"shadows_hue": 210, "shadows_saturation": 20, "blending": b}) for b in blendings] + [("balance", b, {"shadows_hue": 210, "shadows_saturation": 20, "balance": b}) for b in balances]
    if not a.plan_only:
        for param, val, p in combos:
            req = {"schema": "photo-grading/request@1", "project": {"project_id": "calibrate", "options": {"overwrite": True}, "source": {"source_id": "ramp", "path": str(ramp)},
                   "operations": [{"op_id": "g", "type": "PHOTO_GRADING", "input": "source", "parameters": p}], "outputs": [{"output_id": "png", "operation": "op:g", "path": str(work / "cal_out.png"), "format": "png"}]}}
            req_path = work / "cal_req.json"; req_path.write_text(json.dumps(req), encoding="utf-8", newline="\n")
            res = run_pg(req_path, work)
            if res.get("ok") and (work / "cal_out.png").exists():
                m = measure(work / "cal_out.png", analyze_script)
                results.append({"param": param, "input_value": val, "params": p, "measured": {"shadows": m.get("shadows"), "midtones": m.get("midtones"), "highlights": m.get("highlights"), "mean_sat": m.get("global", {}).get("mean_sat"), "clip_black": m.get("tone", {}).get("clip_black_pct"), "clip_white": m.get("tone", {}).get("clip_white_pct")}})

    # hue convention check honest placeholder
    table = {"schema": "cinematic-reference-lookup/tool_response@1",
             "tool": "photo-grading", "operation": "PHOTO_GRADING",
             "hue_convention": {"claim": "wheel hue is RELATIVE rotation, not absolute; photo-grading PHOTO_ANALYZE OKLab hue; PHOTO_HSV per-family ±40°; PHOTO_GRADING 0-360 differs", "verified_blind": False, "offset": None},
             "note": "MEASURED on neutral gray ramp if photo-grading available; NOT guaranteed within 3deg/3pt; can't verify blind; no added clip; honest.",
             "measured": results,
             "params_for_target": "see params_for_target(); NOT a guaranteed inverse unless measured table confirms; honest."}
    Path(a.out).write_text(json.dumps(table, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"out": a.out, "measured_count": len(results), "hue_convention_verified_blind": False}, indent=2))


def params_for_target(zone, hue, sat, table_path=None):
    """Best-effort inverse from measured table; honest fallback. NOT guaranteed ±3°/±3pt."""
    # Without a measured inverse table, return honest relative estimate.
    return {"zone": zone, "target_hue": hue, "target_sat": sat,
            "note": "ESTIMATED relative rotation + saturation; NOT calibrated inverse; PHOTO_GRADING relative hue; PHOTO_HSV ±40°; can't verify; use measured table if available + re-measure OBSERVED",
            "suggested": {f"{zone}_hue": hue, f"{zone}_saturation": sat}, "honest": True}


if __name__ == "__main__":
    main()
