"""FreakFactory icon: original playful devil girl ("rawr" claw pose), 96x96 pixel art.
Drawn directly at 96x96 with antialiasing off, then a few pixels are placed by hand.
SFW: hoodie zipped to the collar.
Usage: python3 make_icon_imp.py <out96.png> <outbig.png> [scale]"""
import math, sys
import cairocffi as cairo
from PIL import Image

out96, outbig = sys.argv[1], sys.argv[2]
scale = int(sys.argv[3]) if len(sys.argv) > 3 else 5
W = 96
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, W)
c = cairo.Context(surf)
c.set_antialias(cairo.ANTIALIAS_NONE)

def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
OUT = rgb("2a0a2e")
BG1, BG2, BG3 = rgb("ff7ac0"), rgb("c4309a"), rgb("4a1060")
SKIN, SKIN_LO, SKIN_HI = rgb("ffd2c4"), rgb("e8a596"), rgb("ffe6dc")
HAIR, HAIR_LO, HAIR_HI = rgb("ff4fa3"), rgb("b8226f"), rgb("ff9ccb")
HORN, HORN_LO, HORN_HI = rgb("6b1a4a"), rgb("3e0c2a"), rgb("a8467e")
HOOD, HOOD_LO, HOOD_HI = rgb("2e1f4a"), rgb("1b1230"), rgb("4b3878")
CLAW = rgb("2a0a2e"); TAIL = rgb("e0245e"); PINK = rgb("ff5c9a")

def fill(col, outline=True, lw=1):
    c.set_source_rgb(*col)
    if outline:
        c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def ellipse(x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

# ---- background tile ----
rrect(1, 1, 94, 94, 16)
g = cairo.LinearGradient(0, 0, 96, 96); g.add_color_stop_rgb(0, *BG1); g.add_color_stop_rgb(0.55, *BG2); g.add_color_stop_rgb(1, *BG3)
c.set_source(g); c.fill_preserve(); c.save(); c.clip()

# ---- tail (behind body), curling up the right side ----
c.move_to(66, 96); c.curve_to(92, 84, 70, 50, 86, 30)
c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke_preserve(); c.set_source_rgb(*TAIL); c.set_line_width(2); c.stroke()
c.move_to(86, 20); c.curve_to(92, 24, 92, 30, 86, 30); c.curve_to(80, 30, 80, 24, 86, 20); c.close_path()
fill(TAIL)

# ---- hoodie body ----
c.move_to(12, 96); c.curve_to(14, 80, 22, 70, 36, 66); c.line_to(60, 66); c.curve_to(74, 70, 82, 80, 84, 96); c.close_path()
fill(HOOD)
# hood collar around the neck
c.move_to(36, 66); c.curve_to(40, 62, 56, 62, 60, 66); c.curve_to(56, 72, 40, 72, 36, 66); c.close_path(); fill(HOOD_HI)
# zipper all the way up + drawstrings
c.move_to(48, 70); c.line_to(48, 96); c.set_source_rgb(*HOOD_LO); c.set_line_width(1); c.stroke()
for x in (44, 52):
    c.move_to(x, 70); c.line_to(x, 80); c.set_source_rgb(*PINK); c.set_line_width(1); c.stroke()

# ---- neck + choker ----
c.rectangle(44, 58, 8, 8); c.set_source_rgb(*SKIN_LO); c.fill()
c.rectangle(43, 60, 10, 2); c.set_source_rgb(*OUT); c.fill()

# ---- hair back layer (bob) ----
c.move_to(26, 36); c.curve_to(24, 18, 72, 18, 70, 36); c.curve_to(72, 48, 70, 56, 66, 60)
c.line_to(30, 60); c.curve_to(26, 56, 24, 48, 26, 36); c.close_path(); fill(HAIR_LO)

# ---- pointy ears ----
for sx in (-1, 1):
    c.move_to(48 + sx * 15, 38); c.line_to(48 + sx * 26, 32); c.line_to(48 + sx * 16, 46); c.close_path(); fill(SKIN)

# ---- face ----
c.move_to(48, 22); c.curve_to(62, 22, 66, 32, 64, 42); c.curve_to(62, 52, 54, 58, 48, 58)
c.curve_to(42, 58, 34, 52, 32, 42); c.curve_to(30, 32, 34, 22, 48, 22); c.close_path(); fill(SKIN)

# ---- hair front: choppy bangs + side locks ----
c.move_to(30, 38); c.curve_to(28, 20, 68, 18, 66, 38)
c.line_to(62, 31); c.line_to(58, 36); c.line_to(54, 29); c.line_to(49, 35); c.line_to(45, 29); c.line_to(40, 36); c.line_to(37, 30); c.line_to(33, 40)
c.close_path(); fill(HAIR)
for sx in (-1, 1):
    c.move_to(48 + sx * 17, 34); c.curve_to(48 + sx * 21, 44, 48 + sx * 20, 52, 48 + sx * 22, 58)
    c.line_to(48 + sx * 16, 56); c.curve_to(48 + sx * 16, 48, 48 + sx * 15, 42, 48 + sx * 15, 36); c.close_path(); fill(HAIR)

# ---- curled ram horns ----
for sx in (-1, 1):
    c.move_to(48 + sx * 9, 25)
    c.curve_to(48 + sx * 10, 11, 48 + sx * 24, 9, 48 + sx * 26, 19)
    c.curve_to(48 + sx * 27, 28, 48 + sx * 18, 29, 48 + sx * 18, 22)
    c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*HORN); c.set_line_width(5); c.stroke()
    c.move_to(48 + sx * 12, 16); c.curve_to(48 + sx * 16, 12, 48 + sx * 21, 12, 48 + sx * 23, 15)
    c.set_source_rgb(*HORN_HI); c.set_line_width(1); c.stroke()

# ---- raised claw hands with sleeve cuffs ----
for sx in (-1, 1):
    hx = 48 + sx * 26
    # sleeve
    c.move_to(hx - sx * 2, 96); c.curve_to(hx - sx * 6, 82, hx - sx * 4, 70, hx, 64); c.line_to(hx + sx * 8, 66)
    c.curve_to(hx + sx * 8, 76, hx + sx * 10, 86, hx + sx * 12, 96); c.close_path(); fill(HOOD)
    c.rectangle(hx - 5 + sx * 2, 60, 11, 4); fill(HOOD_HI)
    # hand
    ellipse(hx + sx * 2, 57, 6, 4); fill(SKIN)
    for k in (-4, 0, 4):
        ellipse(hx + sx * 2 + k, 52, 1.6, 2.6); fill(SKIN)

# ---- hand-placed pixel details ----
surf.flush()
c.restore()
rrect(1, 1, 94, 94, 16); c.set_source_rgb(1, 0.85, 0.94); c.set_line_width(2); c.stroke()
surf.write_to_png("/tmp/_imp_tmp.png")
im = Image.open("/tmp/_imp_tmp.png").convert("RGBA"); px = im.load()
def P(x, y, col): px[x, y] = tuple(int(v * 255) for v in col) + (255,)
def H(s): return rgb(s)
WHITE, IRIS, IRIS_HI, PUPIL, LASH = H("fff6f8"), H("d63c8f"), H("ffb6dc"), H("3a0a2a"), H("2a0a2e")
BLUSH = H("ff9fb2"); MOUTH = H("6a0f2c"); TONGUE = H("ff6b8e"); FANG = H("ffffff")

# eyes: big, 4 wide x 5 tall, lashes flicked outward; face centre x = 47.5
def eye(x0, flip):
    for y in range(36, 42):
        for x in range(x0, x0 + 5):
            P(x, y, WHITE)
    for y in range(37, 42):
        for x in range(x0 + 1, x0 + 4): P(x, y, IRIS)
    for y in range(38, 41): P(x0 + 2, y, PUPIL)
    P(x0 + 1, 37, IRIS_HI); P(x0 + 1, 38, IRIS_HI)
    for x in range(x0 - 1, x0 + 6): P(x, 35, LASH)
    P(x0 + (6 if flip else -2), 34, LASH)
    P(x0 + (6 if flip else -2), 35, LASH)
eye(38, False); eye(53, True)
# brows
for x in (38, 39, 40, 41): P(x, 32, H("b8226f"))
for x in (54, 55, 56, 57): P(x, 32, H("b8226f"))
# blush
for x, y in ((37, 44), (38, 44), (39, 45), (56, 44), (57, 44), (56, 45)): P(x, y, BLUSH)
# nose
P(48, 44, H("e8a596"))
# open grin with one fang
for x in range(45, 51): P(x, 48, MOUTH)
for x in range(46, 50): P(x, 49, MOUTH)
P(47, 50, TONGUE); P(48, 50, TONGUE); P(47, 49, TONGUE); P(48, 49, TONGUE)
P(46, 48, FANG)
P(44, 47, MOUTH); P(51, 47, MOUTH)    # smile corners
# choker heart
P(47, 62, H("ff5c9a")); P(48, 62, H("ff5c9a")); P(47, 63, H("ff5c9a"))
# claws: three dark tips on each hand
for x, y in ((20, 48), (24, 48), (28, 48), (67, 48), (71, 48), (75, 48)): P(x, y, H("2a0a2e")); P(x, y - 1, H("2a0a2e"))
# hoodie heart patch
for x, y in ((30, 82), (32, 82), (29, 83), (30, 83), (31, 83), (32, 83), (33, 83), (30, 84), (31, 84), (32, 84), (31, 85)): P(x, y, H("ff5c9a"))
# sparkles
for (x, y) in ((12, 14), (80, 54)):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)): P(x + dx, y + dy, H("ffffff"))

im.save(out96)
im.resize((W * scale, W * scale), Image.NEAREST).save(outbig)
print("wrote", out96, outbig)
