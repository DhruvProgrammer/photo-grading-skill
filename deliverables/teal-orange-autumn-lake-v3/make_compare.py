"""Build the v3 review sheets: v2 vs v3, source vs v3, and a 2x shoreline crop."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
V2 = ROOT.parent / "teal-orange-autumn-lake-v2" / "teal_orange_autumn_lake_2.png"
V3 = ROOT / "teal_orange_autumn_lake_3.png"
SRC = ROOT / "photo.png"

BG = (18, 18, 20)
FG = (244, 244, 246)
FONT = "C:/Windows/Fonts/arialbd.ttf"
PANEL_W, PANEL_H = 500, 889
MARGIN, GAP, HEADER = 16, 16, 81


def font(size):
    return ImageFont.truetype(FONT, size)


def sheet(left, right, left_label, right_label, out, size=(PANEL_W, PANEL_H), scale=1):
    w, h = size
    canvas = Image.new("RGB", (w * 2 * scale + GAP + MARGIN * 2, h * scale + HEADER + MARGIN), BG)
    draw = ImageDraw.Draw(canvas)
    f = font(28 * scale)
    draw.text((MARGIN, 22), left_label, font=f, fill=FG)
    draw.text((MARGIN + w * scale + GAP, 22), right_label, font=f, fill=FG)
    for i, im in enumerate((left, right)):
        x = MARGIN + i * (w * scale + GAP)
        canvas.paste(im.resize((w * scale, h * scale), Image.LANCZOS), (x, HEADER))
    canvas.save(out)
    print(out, canvas.size)


def main():
    v2 = Image.open(V2).convert("RGB")
    v3 = Image.open(V3).convert("RGB")
    src = Image.open(SRC).convert("RGB")

    sheet(v2, v3, "V2  |  7.0", "V3  |  BODY IN THE PALE SHORE", ROOT / "v2_vs_v3.png")
    sheet(src, v3, "SOURCE", "V3  |  TEAL + ORANGE", ROOT / "before_after_1.png")

    box = (20, 300, 480, 560)  # shoreline canopies + sand band
    sheet(
        v2.crop(box),
        v3.crop(box),
        "V2  |  CHALKY PALE",
        "V3  |  MORE BODY, SAME GLOW",
        ROOT / "shoreline_v2_vs_v3.png",
        size=(box[2] - box[0], box[3] - box[1]),
        scale=2,
    )


if __name__ == "__main__":
    main()
