"""Build the v4 review sheets: v3 vs v4, source vs v4, and 2x top-end crops."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
V3 = ROOT.parent / "teal-orange-autumn-lake-v3" / "teal_orange_autumn_lake_3.png"
V4 = ROOT / "teal_orange_autumn_lake_4.png"
SRC = ROOT / "photo.png"

BG = (18, 18, 20)
FG = (244, 244, 246)
FONT = "C:/Windows/Fonts/arialbd.ttf"
PANEL_W, PANEL_H = 500, 889
MARGIN, GAP, HEADER = 16, 16, 81


def font(size):
    return ImageFont.truetype(FONT, size)


def sheet(left, right, left_label, right_label, out, size=(PANEL_W, PANEL_H), scale=1, label_size=None):
    w, h = size
    canvas = Image.new("RGB", (w * 2 * scale + GAP + MARGIN * 2, h * scale + HEADER + MARGIN), BG)
    draw = ImageDraw.Draw(canvas)
    f = font(label_size or 28 * scale)
    draw.text((MARGIN, 22), left_label, font=f, fill=FG)
    draw.text((MARGIN + w * scale + GAP, 22), right_label, font=f, fill=FG)
    for i, im in enumerate((left, right)):
        x = MARGIN + i * (w * scale + GAP)
        canvas.paste(im.resize((w * scale, h * scale), Image.LANCZOS), (x, HEADER))
    canvas.save(out)
    print(out, canvas.size)


def main():
    v3 = Image.open(V3).convert("RGB")
    v4 = Image.open(V4).convert("RGB")
    src = Image.open(SRC).convert("RGB")

    sheet(v3, v4, "V3  |  7.5", "V4  |  SMOOTHER TOP END", ROOT / "v3_vs_v4.png")
    sheet(src, v4, "SOURCE", "V4  |  TEAL + ORANGE", ROOT / "before_after_1.png")

    ridge = (250, 0, 500, 230)
    sheet(
        v3.crop(ridge),
        v4.crop(ridge),
        "V3  |  HAZE",
        "V4  |  ANCHORED",
        ROOT / "ridge_v3_vs_v4.png",
        size=(ridge[2] - ridge[0], ridge[3] - ridge[1]),
        scale=2,
        label_size=40,
    )

    shore = (250, 420, 500, 560)
    sheet(
        v3.crop(shore),
        v4.crop(shore),
        "V3  |  TOP END",
        "V4  |  SHOULDER",
        ROOT / "shore_v3_vs_v4.png",
        size=(shore[2] - shore[0], shore[3] - shore[1]),
        scale=2,
        label_size=40,
    )


if __name__ == "__main__":
    main()
