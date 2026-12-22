"""Lay out rendered views into one labelled reference sheet per landmark building.

python tools/blender/make_building_sheets.py RENDER_DIR   (renders come from build_landmark_buildings.py --render)
"""
import json
import os
import sys

from PIL import Image, ImageDraw

from make_kit_sheets import INK, M, PAPER, RED, font

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "blender", "buildings")
W, H, HEAD, ROW = 800, 500, 130, 560
VIEWS = (("front", "Front"), ("side", "Right side"), ("back", "Back"), ("threequarter", "Three-quarter"), ("player", "Player's view"), ("dusk", "Dusk"))


def main(src):
    for name in sorted(os.listdir(OUT)):
        path = os.path.join(OUT, name, "report.json")
        if not os.path.exists(path):
            continue
        rep = json.load(open(path))
        sheet = Image.new("RGB", (W * 3 + M * 4, HEAD + ROW * 2), PAPER)
        d = ImageDraw.Draw(sheet)
        d.rectangle((0, 0, 14, sheet.height), fill=RED)
        d.text((M + 8, 16), name.replace("_", " "), font=font(46), fill=INK)
        d.text((M + 8, 80), " ".join(rep["about"].split()), font=font(23), fill=INK)
        x, y, z = rep["size"]
        d.text((sheet.width - M, 18), f"{x:.1f} wide  {y:.1f} deep  {z:.1f} tall (studs)", font=font(25), fill=INK, anchor="ra")
        d.text((sheet.width - M, 50), f"{rep['total']:,} triangles", font=font(25), fill=RED, anchor="ra")
        for i, (view, label) in enumerate(VIEWS):
            im = Image.open(os.path.join(src, f"{name}_{view}.png")).convert("RGB").resize((W, H))
            px, py = M + i % 3 * (W + M), HEAD + i // 3 * ROW
            sheet.paste(im, (px, py))
            d.text((px, py + H + 10), label, font=font(25), fill=INK)
        sheet.save(os.path.join(OUT, name, f"{name}_sheet.jpg"), quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
