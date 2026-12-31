"""お年玉のぽち袋（16x16）を描きます。紅白の袋に金の水引を結んだ、このパック用の絵です。"""
import os

from PIL import Image

# . 透明 / K 縁 / R 赤 / D 濃い赤 / W 白 / S 白の影 / G 金 / Y 明るい金
ART = [
    "................",
    "...KKKKKKKKKK...",
    "...KRRRRRRRRDK..",
    "...KRRRRRRRRDK..",
    "...KDRRRRRRDDK..",
    "...KWDDDDDDWSK..",
    "...KWWWWWWWWSK..",
    "...KWYGWWGYWSK..",
    "...KGGGYYGGGGK..",
    "...KWWGYYGWWSK..",
    "...KWGWGGWGWSK..",
    "...KWWWWWWWWSK..",
    "...KRRRRRRRRDK..",
    "...KRRRRRRRRDK..",
    "...KKKKKKKKKKK..",
    "................",
]
COLORS = {
    ".": (0, 0, 0, 0), "K": (74, 18, 20, 255), "R": (214, 52, 52, 255), "D": (158, 30, 36, 255),
    "W": (250, 246, 236, 255), "S": (216, 208, 194, 255), "G": (206, 156, 42, 255), "Y": (255, 214, 92, 255),
}

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
image = Image.new("RGBA", (16, 16))
for y, row in enumerate(ART):
    assert len(row) == 16, y
    for x, code in enumerate(row):
        image.putpixel((x, y), COLORS[code])
image.save(os.path.join(root, "assets/hnmt/textures/item/otoshidama.png"))
