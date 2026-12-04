#!/usr/bin/env python3
"""match_reference.py — user-supplied reference -> target recipe (+ optional Reinhard Lab transfer preview).

Phase 5. **Numbers only; never store/redistribute the reference image.** No vision required. NumPy+Pillow
only. NOT copyrighted-frame pulling (user-supplied reference may be analyzed locally). 

- Analyze reference (same logic as analyze_image.py) -> recipe (source=reference_image, confidence=measured). 
- Optional direct transfer: Reinhard color transfer in Lab (match per-channel mean/std of L,a,b; strength
  0-1); protect skin by blending original back where skin mask; preview/fallback. **Main route is the
  recipe + photo-grading Phase 3; transfer is a preview.** 
- Honest: NOT a measured-claim of matching taste; can't verify blind; my measured limits; recipe path. 

CLI: python match_reference.py reference.png [--source source.png] [--out out] [--strength 1.0] [--preview preview.png]
"""
import argparse, json, math, sys
from pathlib import Path

import numpy as np
from PIL import Image

# reuse conversion from analyze_image if importable
try:
    from analyze_image import rgb_to_lab, rgb_to_hsv
except Exception:
    def srgb_to_lin(c):
        c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    def rgb_to_lab(rgb):
        lin = srgb_to_lin(rgb.astype(np.float64)); M = np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz = lin @ M.T; white = np.array([0.95047,1.0,1.08883]); t = xyz/white; f = np.where(t>0.008856, np.cbrt(t), 7.787*t+16.0/116.0); return np.stack([116*f[:,1]-16, 500*(f[:,0]-f[:,1]), 200*(f[:,1]-f[:,2])],1)
    def rgb_to_hsv(rgb):
        x=rgb.astype(np.float64)/255.0; r,g,b=x[:,0],x[:,1],x[:,2]; mx=x.max(1); mn=x.min(1); df=mx-mn; s=np.where(mx>0,df/np.maximum(mx,1e-9),0); h=np.zeros_like(mx); m=df>0; rm=m&(mx==r);gm=m&(mx==g);bm=m&(mx==b); h[rm]=((g-b)[rm]/df[rm])%6; h[gm]=((b-r)[gm]/df[gm])+2; h[bm]=((r-g)[bm]/df[bm])+4; return np.stack([(h*60)%360, s*100, mx*100],1)


def lab_to_rgb(lab):
    """CIE Lab D65 -> sRGB 0-255. inverse of rgb_to_lab."""
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]; fy = (L + 16) / 116; fx = fy + a / 500; fz = fy - b / 200
    def finv(t): return np.where(t > 0.206893, t ** 3, (t - 16.0 / 116.0) / 7.787)
    x = finv(fx) * 0.95047; y = finv(fy); z = finv(fz) * 1.08883; xyz = np.stack([x, y, z], -1)
    Minv = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    lin = xyz @ Minv.T; lin = np.clip(lin, 0, None); srgb = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055)
    return np.clip(srgb * 255.0, 0, 255)


def load_rgb(p, max_side=1600):
    im = Image.open(p).convert("RGB"); 
    if max(im.size) > max_side:
        s = max_side / max(im.size); im = im.resize((max(1,int(im.width*s)), max(1,int(im.height*s))))
    return np.asarray(im, dtype=np.float64)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reference"); ap.add_argument("--source", default=None); ap.add_argument("--out", default=None)
    ap.add_argument("--strength", type=float, default=1.0); ap.add_argument("--preview", default=None); ap.add_argument("--max-side", type=int, default=1600)
    a = ap.parse_args()

    ref = load_rgb(a.reference, a.max_side); ref_lab = rgb_to_lab(ref.reshape(-1, 3)); ref_mean = ref_lab.mean(0); ref_std = ref_lab.std(0) + 1e-6
    ref_hsv = rgb_to_hsv(ref.reshape(-1, 3)); ref_sat = ref_hsv[:, 1]
    # reference -> recipe (numbers only)
    recipe = {
        "id": "reference_image", "label": "user-supplied reference", "source": "reference_image", "confidence": "measured",
        "inspired_by": "user reference; inspired-by; not reproduce; no image stored",
        "reference_report": {
            "mid_rgb_mean": [round(float(ref.reshape(-1,3)[:, i].mean()), 1) for i in range(3)],
            "lab_mean": [round(float(ref_mean[i]), 2) for i in range(3)], "lab_std": [round(float(ref_std[i]), 2) for i in range(3)],
            "mean_sat": round(float(ref_sat.mean()), 1), "scene_note": "see analyze_image.py for full report; not stored",
        },
        "note": "numbers only; reference not stored/redistributed; can't verify blind; reconcile + calibrate + OBSERVED; recipe+photo-grading main route; Lab transfer preview",
    }

    result = {"schema": "cinematic-reference-lookup/match_reference@1", "recipe": recipe, "honesty": "not measured-taste; can't verify; no image stored; my measured limits; can't reach ~200 teal etc."}

    if a.source and a.preview:
        src = load_rgb(a.source, a.max_side); H, W = src.shape[:2]; src_flat = src.reshape(-1, 3); src_lab = rgb_to_lab(src_flat)
        src_mean = src_lab.mean(0); src_std = src_lab.std(0) + 1e-6
        out_lab = (src_lab - src_mean) * (ref_std / src_std) + ref_mean
        strength = float(np.clip(a.strength, 0, 1)); out_lab = src_lab * (1 - strength) + out_lab * strength
        out_rgb = lab_to_rgb(out_lab.reshape(H, W, 3))
        # skin protect heuristic
        x = src_flat / 255.0; R, G, B = x[:,0], x[:,1], x[:,2]; Y = 0.299*R+0.587*G+0.114*B; Cr = (R-Y)*0.713+0.5; Cb = (B-Y)*0.564+0.5
        skin = ((Cr>=133/255)&(Cr<=173/255)&(Cb>=77/255)&(Cb<=127/255)).reshape(H, W, 1)
        orig = src.reshape(H, W, 3); out_rgb = np.where(skin, orig, out_rgb)  # protect skin
        Image.fromarray(out_rgb.astype("uint8")).save(a.preview)
        result["reinhard_preview"] = {"preview": a.preview, "strength": strength, "skin_protect": True, "note": "Reinhard Lab match mean/std; preview/fallback; NOT pipeline match; can't verify; recipe main route"}
        # measured shift of highlight hue toward reference (honest check, not a claim of 50% etc.)
        result["transfer_stats"] = {"src_lab_mean": [round(float(v),2) for v in src_mean], "ref_lab_mean": [round(float(v),2) for v in ref_mean], "applied_strength": strength}

    text = json.dumps(result, indent=2)
    if a.out: Path(a.out).write_text(text + "\n", encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
