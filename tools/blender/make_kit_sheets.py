"""Lay out the rendered views into one labelled reference sheet per asset.

python tools/blender/make_kit_sheets.py RENDER_DIR      (needs Pillow; renders come from build_village_kit.py --render)
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "blender", "village_kit")
W, M, HEAD = 640, 24, 130
INK, PAPER, RED = (38, 33, 36), (243, 239, 230), (194, 54, 44)


def font(size):
    return ImageFont.load_default(size)


def main(src):
    for name in sorted(os.listdir(OUT)):
        path = os.path.join(OUT, name, "report.json")
        if not os.path.exists(path):
            continue
        rep = json.load(open(path))
        sheet = Image.new("RGB", (W * 4 + M * 5, HEAD + W + 60), PAPER)
        d = ImageDraw.Draw(sheet)
        d.rectangle((0, 0, 14, sheet.height), fill=RED)
        d.text((M + 8, 16), name.replace("_", " "), font=font(46), fill=INK)
        d.text((M + 8, 80), " ".join(rep["about"].split()), font=font(23), fill=INK)
        x, y, z = rep["size"]
        d.text((sheet.width - M, 26), f"{x:.1f} wide  {y:.1f} deep  {z:.1f} tall (studs)", font=font(25), fill=INK, anchor="ra")
        d.text((sheet.width - M, 66), f"{rep['total']:,} triangles", font=font(25), fill=RED, anchor="ra")
        for i, view in enumerate(("front", "side", "back", "threequarter")):
            im = Image.open(os.path.join(src, f"{name}_{view}.png")).convert("RGB").resize((W, W))
            px = M + i * (W + M)
            sheet.paste(im, (px, HEAD))
            d.text((px, HEAD + W + 12), {"threequarter": "Three-quarter"}.get(view, view.title()), font=font(25), fill=INK)
        sheet.save(os.path.join(OUT, name, f"{name}_sheet.jpg"), quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
