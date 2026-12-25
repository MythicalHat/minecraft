"""FreakFactory icon, succubus version (original character, SFW, fully clothed adult).
Shoulders-up portrait: horns, bat wings, devil tail, high-collared dark outfit, on the pink tile.
Usage: python3 make_icon_succubus.py <out.png> [size]"""
import math, sys
import cairocffi as cairo

out = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 512
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
c = cairo.Context(surf)
c.scale(S / 512, S / 512)
INK = (0.13, 0.04, 0.16)
SKIN_HI = (1.00, 0.86, 0.80); SKIN = (0.95, 0.74, 0.68); SKIN_LO = (0.78, 0.52, 0.50)
HAIR_HI = (0.62, 0.10, 0.28); HAIR = (0.40, 0.04, 0.18); HAIR_LO = (0.20, 0.01, 0.10)

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def ink(w=5):
    c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()

def sparkle(x, y, s, a=0.95):
    c.move_to(x, y - s); c.curve_to(x + s * .15, y - s * .15, x + s * .15, y - s * .15, x + s, y)
    c.curve_to(x + s * .15, y + s * .15, x + s * .15, y + s * .15, x, y + s)
    c.curve_to(x - s * .15, y + s * .15, x - s * .15, y + s * .15, x - s, y)
    c.curve_to(x - s * .15, y - s * .15, x - s * .15, y - s * .15, x, y - s)
    c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()

def heart(x, y, s, rgba):
    c.move_to(x, y + 0.95 * s)
    c.curve_to(x - 1.35 * s, y + 0.05 * s, x - 1.0 * s, y - 1.05 * s, x, y - 0.45 * s)
    c.curve_to(x + 1.0 * s, y - 1.05 * s, x + 1.35 * s, y + 0.05 * s, x, y + 0.95 * s)
    c.close_path(); c.set_source_rgba(*rgba); c.fill()

# ---------------- background ----------------
rrect(8, 8, 496, 496, 92)
g = cairo.LinearGradient(0, 0, 512, 512)
g.add_color_stop_rgb(0, 1.00, 0.45, 0.75); g.add_color_stop_rgb(0.55, 0.70, 0.14, 0.56); g.add_color_stop_rgb(1, 0.24, 0.05, 0.34)
c.set_source(g); c.fill_preserve(); c.save(); c.clip()
rg = cairo.RadialGradient(256, 230, 20, 256, 230, 260)
rg.add_color_stop_rgba(0, 1, 0.85, 0.95, 0.55); rg.add_color_stop_rgba(1, 1, 0.85, 0.95, 0)
c.set_source(rg); c.paint()
for (hx, hy, hs) in ((70, 300, 14), (440, 330, 12), (90, 170, 9), (430, 160, 10)):
    heart(hx, hy, hs, (1, 1, 1, 0.22))

# ---------------- wings (behind everything) ----------------
def wing(side):
    sx = side
    root = (256 + 70 * sx, 330)
    tips = [(256 + 238 * sx, 120), (256 + 250 * sx, 230), (256 + 222 * sx, 330), (256 + 170 * sx, 410)]
    # membrane
    c.move_to(*root)
    c.curve_to(256 + 120 * sx, 210, 256 + 180 * sx, 130, *tips[0])
    prev = tips[0]
    for t in tips[1:]:
        mx = (prev[0] + t[0]) / 2 - 22 * sx; my = (prev[1] + t[1]) / 2
        c.curve_to(mx, my - 10, mx, my + 10, *t); prev = t
    c.curve_to(256 + 140 * sx, 400, 256 + 100 * sx, 370, *root)
    c.close_path()
    wg = cairo.LinearGradient(256, 200, 256 + 250 * sx, 300)
    wg.add_color_stop_rgb(0, 0.30, 0.05, 0.30); wg.add_color_stop_rgb(1, 0.55, 0.10, 0.42)
    c.set_source(wg); c.fill_preserve(); ink(6)
    # finger bones
    for t in tips:
        c.move_to(*root); c.curve_to(root[0] + (t[0] - root[0]) * 0.4, root[1] - 40, t[0] - 20 * sx, t[1] + 20, *t)
        c.set_source_rgba(0.12, 0.02, 0.14, 0.85); c.set_line_width(4); c.stroke()
wing(-1); wing(1)

# ---------------- hair, back layer ----------------
c.move_to(170, 170)
c.curve_to(150, 260, 150, 340, 132, 420); c.curve_to(190, 440, 320, 440, 380, 420)
c.curve_to(362, 340, 362, 260, 342, 170); c.close_path()
hgb = cairo.LinearGradient(0, 150, 0, 430); hgb.add_color_stop_rgb(0, *HAIR); hgb.add_color_stop_rgb(1, *HAIR_LO)
c.set_source(hgb); c.fill_preserve(); ink(5)

# ---------------- neck & shoulders / outfit ----------------
# neck
c.move_to(232, 280); c.line_to(232, 338); c.line_to(280, 338); c.line_to(280, 280); c.close_path()
ng = cairo.LinearGradient(232, 0, 280, 0); ng.add_color_stop_rgb(0, *SKIN_LO); ng.add_color_stop_rgb(0.5, *SKIN); ng.add_color_stop_rgb(1, *SKIN_LO)
c.set_source(ng); c.fill()
# outfit: dark high-collared top with long sleeves, shoulders cropped by the tile
c.move_to(110, 512); c.curve_to(118, 420, 150, 372, 206, 352)
c.line_to(226, 318); c.curve_to(240, 330, 272, 330, 286, 318); c.line_to(306, 352)
c.curve_to(362, 372, 394, 420, 402, 512); c.close_path()
og = cairo.LinearGradient(0, 320, 0, 512); og.add_color_stop_rgb(0, 0.20, 0.06, 0.22); og.add_color_stop_rgb(1, 0.08, 0.02, 0.10)
c.set_source(og); c.fill_preserve(); ink(6)
# high collar
c.move_to(222, 300); c.curve_to(236, 322, 276, 322, 290, 300); c.line_to(296, 334); c.curve_to(276, 352, 236, 352, 216, 334); c.close_path()
c.set_source_rgb(0.14, 0.04, 0.16); c.fill_preserve(); ink(5)
# gold trim + heart brooch
c.move_to(216, 334); c.curve_to(236, 352, 276, 352, 296, 334); c.set_source_rgb(0.95, 0.76, 0.28); c.set_line_width(5); c.stroke()
c.move_to(206, 352); c.curve_to(222, 430, 236, 470, 256, 512); c.move_to(306, 352); c.curve_to(290, 430, 276, 470, 256, 512)
c.set_source_rgb(0.95, 0.76, 0.28); c.set_line_width(4); c.stroke()
heart(256, 362, 13, (0.95, 0.18, 0.45, 1)); c.arc(252, 357, 3, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

# ---------------- face ----------------
FX, FY = 256, 222
c.move_to(FX, FY - 92)
c.curve_to(FX + 58, FY - 92, FX + 68, FY - 40, FX + 64, FY + 8)
c.curve_to(FX + 60, FY + 52, FX + 30, FY + 86, FX, FY + 96)
c.curve_to(FX - 30, FY + 86, FX - 60, FY + 52, FX - 64, FY + 8)
c.curve_to(FX - 68, FY - 40, FX - 58, FY - 92, FX, FY - 92); c.close_path()
fg = cairo.RadialGradient(FX - 18, FY - 20, 10, FX, FY + 10, 110)
fg.add_color_stop_rgb(0, *SKIN_HI); fg.add_color_stop_rgb(0.6, *SKIN); fg.add_color_stop_rgb(1, *SKIN_LO)
c.set_source(fg); c.fill_preserve(); ink(5)
# blush
for bx in (FX - 38, FX + 38):
    br = cairo.RadialGradient(bx, FY + 32, 2, bx, FY + 32, 22)
    br.add_color_stop_rgba(0, 1, 0.42, 0.55, 0.45); br.add_color_stop_rgba(1, 1, 0.42, 0.55, 0)
    c.set_source(br); c.arc(bx, FY + 32, 22, 0, 2 * math.pi); c.fill()

# eyes: almond shape, slightly lidded, confident
def eye(ex, side):
    ey = FY + 4
    c.save(); c.translate(ex, ey); c.scale(1.28, 1.28); c.translate(-ex, -ey)
    c.move_to(ex - 22, ey + 2)
    c.curve_to(ex - 10, ey - 13, ex + 12, ey - 14, ex + 23, ey - 4 * side * 0 - 3)
    c.curve_to(ex + 12, ey + 9, ex - 10, ey + 10, ex - 22, ey + 2); c.close_path()
    c.set_source_rgb(1, 0.97, 0.97); c.fill_preserve(); c.save(); c.clip()
    ig = cairo.RadialGradient(ex, ey - 1, 1, ex, ey - 1, 11)
    ig.add_color_stop_rgb(0, 1.0, 0.85, 0.30); ig.add_color_stop_rgb(0.6, 0.90, 0.22, 0.42); ig.add_color_stop_rgb(1, 0.45, 0.04, 0.22)
    c.arc(ex, ey - 1, 11, 0, 2 * math.pi); c.set_source(ig); c.fill()
    c.save(); c.translate(ex, ey - 1); c.scale(0.45, 1); c.arc(0, 0, 7, 0, 2 * math.pi); c.restore()  # slit pupil
    c.set_source_rgb(0.15, 0.02, 0.08); c.fill()
    c.arc(ex - 4, ey - 5, 2.6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    # upper lid shadow
    c.rectangle(ex - 30, ey - 20, 60, 8); c.set_source_rgba(0.35, 0.08, 0.20, 0.18); c.fill()
    c.restore()
    # eyeliner with wing
    c.move_to(ex - 24, ey + 3)
    c.curve_to(ex - 10, ey - 14, ex + 12, ey - 15, ex + 24, ey - 4)
    c.line_to(ex + 24 + 10 * side if side > 0 else ex + 24, ey - 10 if side > 0 else ey - 4)
    c.set_source_rgb(*INK); c.set_line_width(3.2); c.stroke()
    for k, (lx, ly) in enumerate(((ex + 14, ey - 12), (ex + 20, ey - 8))):
        c.move_to(lx, ly); c.line_to(lx + 6, ly - 7 + k * 2); c.set_line_width(2.5); c.stroke()
    c.restore()
# mirror the left eye so both wings of the liner point outward
eye(FX + 30, 1)
c.save(); c.translate(2 * (FX - 30), 0); c.scale(-1, 1); eye(FX - 30, 1); c.restore()
# brows, slightly arched
for sx in (-1, 1):
    c.move_to(FX + sx * 16, FY - 26); c.curve_to(FX + sx * 30, FY - 36, FX + sx * 46, FY - 38, FX + sx * 60, FY - 30)
    c.set_source_rgb(*HAIR_LO); c.set_line_width(4); c.stroke()
# nose
c.move_to(FX - 2, FY + 18); c.curve_to(FX - 6, FY + 34, FX - 4, FY + 40, FX + 4, FY + 41)
c.set_source_rgba(0.55, 0.30, 0.30, 0.7); c.set_line_width(2.5); c.stroke()
# lips: closed, confident smirk
LY = FY + 62
c.move_to(FX - 24, LY + 1)
c.curve_to(FX - 14, LY - 8, FX - 6, LY - 9, FX, LY - 5); c.curve_to(FX + 6, LY - 9, FX + 16, LY - 10, FX + 27, LY - 5)
c.curve_to(FX + 14, LY + 1, FX - 10, LY + 4, FX - 24, LY + 1); c.close_path()
c.set_source_rgb(0.72, 0.04, 0.20); c.fill()
c.move_to(FX - 24, LY + 1); c.curve_to(FX - 10, LY + 4, FX + 14, LY + 1, FX + 27, LY - 5)
c.curve_to(FX + 18, LY + 13, FX - 14, LY + 16, FX - 24, LY + 1); c.close_path()
c.set_source_rgb(0.86, 0.12, 0.30); c.fill()
c.move_to(FX - 24, LY + 1); c.curve_to(FX - 10, LY + 4, FX + 14, LY + 1, FX + 27, LY - 5)
c.set_source_rgb(0.40, 0.02, 0.12); c.set_line_width(2.2); c.stroke()
c.save(); c.translate(FX - 6, LY + 8); c.scale(1, 0.4); c.arc(0, 0, 6, 0, 2 * math.pi); c.restore()
c.set_source_rgba(1, 1, 1, 0.6); c.fill()

# ---------------- hair, front layer (bangs + side locks) ----------------
c.move_to(FX - 70, FY - 20)
c.curve_to(FX - 82, FY - 110, FX - 20, FY - 132, FX + 30, FY - 122)
c.curve_to(FX + 86, FY - 110, FX + 92, FY - 50, FX + 72, FY + 10)
c.curve_to(FX + 64, FY - 30, FX + 50, FY - 56, FX + 24, FY - 66)   # right bang edge
c.curve_to(FX + 10, FY - 40, FX - 4, FY - 34, FX - 20, FY - 40)    # parted fringe
c.curve_to(FX - 36, FY - 58, FX - 54, FY - 50, FX - 70, FY - 20); c.close_path()
hgf = cairo.LinearGradient(FX - 60, FY - 130, FX + 60, FY); hgf.add_color_stop_rgb(0, *HAIR_HI); hgf.add_color_stop_rgb(1, *HAIR)
c.set_source(hgf); c.fill_preserve(); ink(5)
# side locks
for sx in (-1, 1):
    c.move_to(FX + sx * 66, FY - 40)
    c.curve_to(FX + sx * 96, FY + 20, FX + sx * 70, FY + 80, FX + sx * 96, FY + 130)
    c.curve_to(FX + sx * 110, FY + 160, FX + sx * 96, FY + 190, FX + sx * 112, FY + 206)
    c.curve_to(FX + sx * 76, FY + 186, FX + sx * 84, FY + 150, FX + sx * 66, FY + 110)
    c.curve_to(FX + sx * 50, FY + 70, FX + sx * 70, FY + 20, FX + sx * 58, FY - 6); c.close_path()
    c.set_source(hgf); c.fill_preserve(); ink(4)
# hair shine
c.move_to(FX - 44, FY - 92); c.curve_to(FX - 20, FY - 112, FX + 20, FY - 114, FX + 44, FY - 98)
c.set_source_rgba(1, 0.70, 0.85, 0.55); c.set_line_width(6); c.stroke()

# ---------------- horns ----------------
def horn(side):
    bx, by = FX + side * 46, FY - 100
    c.move_to(bx - 16 * side, by + 6)
    c.curve_to(bx - 10 * side, by - 40, bx + 40 * side, by - 70, bx + 70 * side, by - 72)
    c.curve_to(bx + 44 * side, by - 52, bx + 22 * side, by - 26, bx + 18 * side, by + 4)
    c.close_path()
    hg = cairo.LinearGradient(bx, by, bx + 70 * side, by - 72)
    hg.add_color_stop_rgb(0, 0.18, 0.04, 0.12); hg.add_color_stop_rgb(1, 0.62, 0.10, 0.28)
    c.set_source(hg); c.fill_preserve(); ink(5)
    for k in (0.3, 0.5, 0.7):  # ridges
        x0 = bx - 16 * side + (bx + 70 * side - (bx - 16 * side)) * k * 0.8; y0 = by + 6 - 70 * k
        c.move_to(x0 - 6 * side, y0 + 2); c.line_to(x0 + 8 * side, y0 - 6)
        c.set_source_rgba(0.08, 0.01, 0.06, 0.55); c.set_line_width(2.5); c.stroke()
horn(-1); horn(1)

# ---------------- tail curling in front, bottom-right ----------------
c.move_to(360, 512)
c.curve_to(372, 450, 470, 450, 446, 372)
c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve()
c.set_source_rgb(0.80, 0.06, 0.26); c.set_line_width(9); c.stroke()
c.save(); c.translate(446, 360); c.rotate(0.2)
c.move_to(0, -30); c.curve_to(24, -12, 22, 10, 0, 5); c.curve_to(-22, 10, -24, -12, 0, -30); c.close_path()
c.set_source_rgb(0.80, 0.06, 0.26); c.fill_preserve(); ink(5)
c.restore()

sparkle(96, 96, 22); sparkle(420, 84, 26); sparkle(70, 400, 12, 0.85)
c.restore()  # end clip
rrect(8, 8, 496, 496, 92); c.set_source_rgba(1, 0.86, 0.95, 0.95); c.set_line_width(7); c.stroke()

surf.write_to_png(out)
print("wrote", out)
