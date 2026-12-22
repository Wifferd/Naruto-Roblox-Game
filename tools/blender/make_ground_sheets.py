"""Reference sheets for the main gate and the exam arena: python tools/blender/make_ground_sheets.py RENDER_DIR"""
import json
import os
import sys

from PIL import Image, ImageDraw

from make_building_sheets import H, HEAD, ROW, W
from make_kit_sheets import INK, M, PAPER, RED, font

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "blender", "landmarks")
INFO = {"Main_Gate": ("Two-storey village gate: bell gables with the emblem on both faces, a lookout gallery and two guard rooms.",
                      ("Outside, from the south", "Side", "Inside, from the spawn"), "143.3 wide  82.1 deep  99.0 tall (studs)"),
        "Exam_Arena": ("Round stadium from three repeating modules: 2 gatehouses, 20 seating bays and 4 banner masts.",
                       ("Main entrance", "Side", "Far entrance"), "327 across the eaves  359 over the porches  94 to the mast tips (studs)")}


def main(src):
    for name, (about, labels, size) in INFO.items():
        rep = json.load(open(os.path.join(OUT, name, "report.json")))
        sheet = Image.new("RGB", (W * 3 + M * 4, HEAD + ROW * 2), PAPER)
        d = ImageDraw.Draw(sheet)
        d.rectangle((0, 0, 14, sheet.height), fill=RED)
        d.text((M + 8, 16), name.replace("_", " "), font=font(46), fill=INK)
        d.text((M + 8, 80), about, font=font(23), fill=INK)
        d.text((sheet.width - M, 18), size, font=font(25), fill=INK, anchor="ra")
        d.text((sheet.width - M, 50), f"{rep['triangles_placed']:,} triangles placed", font=font(25), fill=RED, anchor="ra")
        views = list(zip(("front", "side", "back"), labels)) + [("threequarter", "Three-quarter"), ("player", "Player's view"), ("dusk", "Dusk")]
        for i, (view, label) in enumerate(views):
            im = Image.open(os.path.join(src, f"{name}_{view}.png")).convert("RGB").resize((W, H))
            px, py = M + i % 3 * (W + M), HEAD + i // 3 * ROW
            sheet.paste(im, (px, py))
            d.text((px, py + H + 10), label, font=font(25), fill=INK)
        sheet.save(os.path.join(OUT, name, f"{name}_sheet.jpg"), quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
