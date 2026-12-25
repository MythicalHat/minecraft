"""FreakFactory icon: original devil girl, painted look.
Drawn at 512x512 with soft shading, then downsampled (Lanczos) to the target size (default 128).
SFW: hoodie zipped to the collar.
Usage: python3 make_icon_devilgirl_hd.py <out_small.png> <out_512.png> [size]"""
import math, sys
import cairocffi as cairo
from PIL import Image

out_small, out_big = sys.argv[1], sys.argv[2]
SIZE = int(sys.argv[3]) if len(sys.argv) > 3 else 128
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 512, 512)
c = cairo.Context(surf)

def H(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
OUT = H("2a0a2e")

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def ellipse(x, y, rx, ry, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

def lin(x0, y0, x1, y1, *stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for i, s in enumerate(stops): g.add_color_stop_rgb(i / (len(stops) - 1), *H(s))
    return g

def rad(x, y, r0, r1, *stops, fx=None, fy=None):
    g = cairo.RadialGradient(fx if fx is not None else x, fy if fy is not None else y, r0, x, y, r1)
    for i, s in enumerate(stops):
        if isinstance(s, tuple): g.add_color_stop_rgba(i / (len(stops) - 1), *s)
        else: g.add_color_stop_rgb(i / (len(stops) - 1), *H(s))
    return g

def paint(src, lw=6, outline=True):
    c.set_source(src) if not isinstance(src, tuple) else c.set_source_rgb(*src)
    if outline:
        c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def soft(x, y, r, rgba):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *rgba); g.add_color_stop_rgba(1, rgba[0], rgba[1], rgba[2], 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

# ---------- background ----------
rrect(6, 6, 500, 500, 90)
c.set_source(lin(0, 0, 512, 512, "ff7ac0", "c4309a", "3e0d56")); c.fill_preserve(); c.save(); c.clip()
soft(256, 220, 300, (1, 0.8, 0.93, 0.45))

# ---------- tail ----------
c.move_to(360, 520); c.curve_to(500, 470, 380, 250, 460, 150)
c.set_source_rgb(*OUT); c.set_line_width(22); c.stroke_preserve()
c.set_source(lin(380, 500, 460, 150, "9e0f3e", "e0245e", "ff6f98")); c.set_line_width(13); c.stroke()
c.save(); c.translate(458, 140); c.rotate(0.15)
c.move_to(0, -38); c.curve_to(32, -16, 30, 14, 0, 8); c.curve_to(-30, 14, -32, -16, 0, -38); c.close_path()
paint(lin(0, -38, 0, 10, "ff7aa6", "c81a52"), 6); c.restore()

# ---------- hoodie body ----------
c.move_to(60, 520); c.curve_to(70, 430, 120, 380, 190, 360); c.line_to(322, 360); c.curve_to(392, 380, 442, 430, 452, 520); c.close_path()
paint(lin(80, 360, 440, 520, "4b3878", "2e1f4a", "1a1230"), 7)
soft(150, 430, 90, (0.55, 0.45, 0.85, 0.35))  # light from the left
# hood rim around the neck
c.move_to(186, 362); c.curve_to(206, 330, 306, 330, 326, 362); c.curve_to(306, 398, 206, 398, 186, 362); c.close_path()
paint(lin(186, 340, 326, 398, "5a4690", "3a2a62"), 6)
c.move_to(204, 364); c.curve_to(222, 350, 290, 350, 308, 364); c.set_source_rgba(0.12, 0.06, 0.2, 0.8); c.set_line_width(10); c.stroke()
# zipper (fully closed) + pull
c.move_to(256, 392); c.line_to(256, 520); c.set_source(lin(250, 0, 262, 0, "8a8fa6", "e8ecf6", "8a8fa6")); c.set_line_width(6); c.stroke()
for y in range(398, 512, 10):
    c.move_to(251, y); c.line_to(261, y); c.set_source_rgba(0.3, 0.3, 0.4, 0.6); c.set_line_width(1.5); c.stroke()
rrect(249, 392, 14, 26, 5); paint(lin(249, 0, 263, 0, "b9bed0", "ffffff", "9aa0b6"), 3)
# drawstrings with aglets
for x0, sw in ((228, -1), (284, 1)):
    c.move_to(x0, 380); c.curve_to(x0 + sw * 4, 410, x0 - sw * 2, 430, x0 + sw * 3, 460)
    c.set_source_rgb(*OUT); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*H("ff5c9a")); c.set_line_width(5); c.stroke()
    rrect(x0 + sw * 3 - 5, 458, 10, 18, 4); paint(H("e8ecf6"), 3)
# heart patch
c.save(); c.translate(150, 452); c.scale(1.1, 1.1)
c.move_to(0, 18); c.curve_to(-30, -2, -16, -26, 0, -10); c.curve_to(16, -26, 30, -2, 0, 18); c.close_path()
paint(lin(0, -24, 0, 18, "ff8fb8", "e02a6e"), 4); c.restore()

# ---------- neck + choker ----------
c.move_to(228, 300); c.line_to(228, 352); c.curve_to(240, 366, 272, 366, 284, 352); c.line_to(284, 300); c.close_path()
c.set_source(lin(228, 0, 284, 0, "e7a493", "f8c6b6", "d8907f")); c.fill()
soft(256, 312, 40, (0.55, 0.25, 0.25, 0.45))   # chin shadow
c.rectangle(224, 322, 64, 14); paint(lin(0, 322, 0, 336, "3a1040", "1a0620"), 3)
c.save(); c.translate(256, 346)
c.move_to(0, 12); c.curve_to(-18, 0, -10, -14, 0, -5); c.curve_to(10, -14, 18, 0, 0, 12); c.close_path()
paint(rad(-4, -4, 1, 18, "ffd0e2", "ff4f8f", "b8155a"), 3); c.restore()

# ---------- hair, back ----------
c.move_to(132, 200); c.curve_to(128, 90, 384, 90, 380, 200)
c.curve_to(386, 250, 382, 300, 360, 330); c.curve_to(330, 340, 300, 326, 280, 334)
c.curve_to(250, 344, 220, 330, 190, 338); c.curve_to(160, 342, 140, 320, 134, 300); c.curve_to(126, 260, 128, 230, 132, 200); c.close_path()
paint(lin(256, 100, 256, 340, "c42a78", "8e1a58", "5a0d38"), 7)

# ---------- ears ----------
for sx in (-1, 1):
    c.move_to(256 + sx * 84, 206); c.curve_to(256 + sx * 110, 190, 256 + sx * 136, 168, 256 + sx * 150, 160)
    c.curve_to(256 + sx * 136, 196, 256 + sx * 118, 226, 256 + sx * 90, 246); c.close_path()
    paint(lin(256 + sx * 84, 0, 256 + sx * 150, 0, "f4b6a6", "ffd8ca"), 6)
    c.move_to(256 + sx * 96, 212); c.curve_to(256 + sx * 112, 200, 256 + sx * 126, 190, 256 + sx * 136, 182)
    c.set_source_rgba(0.85, 0.45, 0.45, 0.6); c.set_line_width(5); c.stroke()

# ---------- face ----------
FX, FY = 256, 222
def face_path():
    c.move_to(FX, FY - 104)
    c.curve_to(FX + 74, FY - 104, FX + 96, FY - 50, FX + 92, FY + 6)
    c.curve_to(FX + 88, FY + 62, FX + 46, FY + 102, FX, FY + 108)
    c.curve_to(FX - 46, FY + 102, FX - 88, FY + 62, FX - 92, FY + 6)
    c.curve_to(FX - 96, FY - 50, FX - 74, FY - 104, FX, FY - 104); c.close_path()
face_path(); paint(rad(FX, FY + 10, 10, 130, "ffe7dd", "ffd2c4", "eaa996", fx=FX - 30, fy=FY - 20), 7)
face_path(); c.save(); c.clip()
soft(FX + 80, FY + 40, 70, (0.75, 0.38, 0.38, 0.30))     # shadow side
soft(FX - 54, FY + 40, 30, (1, 0.45, 0.55, 0.55)); soft(FX + 54, FY + 40, 30, (1, 0.45, 0.55, 0.55))  # blush
for bx, by in ((FX - 64, FY + 36), (FX - 50, FY + 44), (FX + 52, FY + 36), (FX + 66, FY + 44)):  # blush strokes
    c.move_to(bx, by); c.line_to(bx + 8, by - 8); c.set_source_rgba(0.85, 0.25, 0.4, 0.55); c.set_line_width(3); c.stroke()
c.restore()

# eyes
def eye(ex, side):
    ey = FY + 6
    c.save()
    c.move_to(ex - 30, ey + 4)
    c.curve_to(ex - 26, ey - 34, ex + 26, ey - 36, ex + 30, ey - 2)
    c.curve_to(ex + 26, ey + 30, ex - 26, ey + 32, ex - 30, ey + 4); c.close_path()
    c.set_source(rad(ex, ey, 2, 36, "ffffff", "f1e8f2")); c.fill_preserve(); c.save(); c.clip()
    ellipse(ex + 2 * side, ey + 2, 20, 26); c.set_source(rad(ex, ey + 10, 2, 28, "ffd0e8", "e0459a", "7a0f4a", fx=ex, fy=ey + 14)); c.fill()
    ellipse(ex + 2 * side, ey + 4, 7, 15); c.set_source_rgb(*H("2a0620")); c.fill()            # pupil
    c.rectangle(ex - 40, ey - 40, 80, 16); c.set_source_rgba(0.35, 0.05, 0.25, 0.22); c.fill()  # lid shadow
    ellipse(ex - 7, ey - 8, 6, 8); c.set_source_rgba(1, 1, 1, 0.95); c.fill()                # highlights
    ellipse(ex + 9, ey + 14, 3, 3); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    c.restore()
    # upper lash line, thick, with a flick
    c.move_to(ex - 32, ey + 6); c.curve_to(ex - 28, ey - 36, ex + 28, ey - 38, ex + 33, ey - 3)
    c.line_to(ex + 33 + 12 * side * (1 if side > 0 else 0) + (0 if side > 0 else 0), ey - 3)
    c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    fl = ex + 31 * side
    c.move_to(fl, ey - 4 if side > 0 else ey + 4); c.line_to(fl + 16 * side, ey - 16 if side > 0 else ey - 6)
    c.set_line_width(5); c.stroke()
    # lower lash, thin
    c.move_to(ex - 22, ey + 26); c.curve_to(ex - 8, ey + 32, ex + 10, ey + 32, ex + 22, ey + 24)
    c.set_source_rgba(0.35, 0.08, 0.22, 0.7); c.set_line_width(2.5); c.stroke()
    c.restore()
eye(FX - 44, -1); eye(FX + 44, 1)
# brows
for sx in (-1, 1):
    c.move_to(FX + sx * 20, FY - 40); c.curve_to(FX + sx * 36, FY - 52, FX + sx * 58, FY - 54, FX + sx * 74, FY - 42)
    c.set_source_rgb(*H("8e1a58")); c.set_line_width(5); c.stroke()
# nose
c.move_to(FX - 2, FY + 46); c.curve_to(FX + 4, FY + 50, FX + 6, FY + 52, FX + 2, FY + 54)
c.set_source_rgba(0.6, 0.3, 0.3, 0.7); c.set_line_width(3); c.stroke()
# open grin with one fang
MY = FY + 74
c.move_to(FX - 30, MY - 4); c.curve_to(FX - 20, MY + 34, FX + 20, MY + 34, FX + 30, MY - 4)
c.curve_to(FX + 10, MY + 2, FX - 10, MY + 2, FX - 30, MY - 4); c.close_path()
paint(lin(0, MY, 0, MY + 30, "7a0f30", "4a0820"), 4)
ellipse(FX, MY + 20, 14, 8); c.set_source(rad(FX, MY + 18, 1, 16, "ff9ab4", "e2476e")); c.fill()  # tongue
c.move_to(FX - 22, MY - 1); c.line_to(FX - 14, MY + 14); c.line_to(FX - 8, MY + 1); c.close_path()
paint(H("ffffff"), 2.5)                                                                           # fang
c.move_to(FX - 30, MY - 4); c.curve_to(FX - 34, MY - 6, FX - 36, MY - 9, FX - 36, MY - 12)         # cheek dimples
c.move_to(FX + 30, MY - 4); c.curve_to(FX + 34, MY - 6, FX + 36, MY - 9, FX + 36, MY - 12)
c.set_source_rgb(*OUT); c.set_line_width(3); c.stroke()

# ---------- hair, front: choppy bangs + side locks ----------
c.move_to(140, 220); c.curve_to(126, 90, 386, 88, 372, 220)
pts = [(362, 184), (348, 204), (338, 170), (318, 200), (302, 164), (284, 186), (266, 156), (246, 196), (232, 168), (212, 190), (196, 158), (182, 204), (166, 178), (150, 226)]
for p in pts: c.line_to(*p)
c.close_path()
paint(lin(256, 90, 256, 220, "ff9ccb", "ff4fa3", "c42a78"), 7)
for sx in (-1, 1):
    c.move_to(256 + sx * 96, 180); c.curve_to(256 + sx * 118, 240, 256 + sx * 112, 290, 256 + sx * 126, 336)
    c.curve_to(256 + sx * 104, 324, 256 + sx * 90, 290, 256 + sx * 86, 230); c.close_path()
    paint(lin(0, 180, 0, 336, "ff4fa3", "b8226f"), 6)
# strand lines + shine
for x0, x1 in ((180, 200), (220, 226), (262, 268), (300, 296), (334, 326)):
    c.move_to(x0, 118); c.curve_to(x0 + 4, 140, x1, 160, x1, 178); c.set_source_rgba(0.55, 0.05, 0.3, 0.45); c.set_line_width(3); c.stroke()
c.move_to(186, 124); c.curve_to(220, 104, 292, 102, 328, 122); c.set_source_rgba(1, 0.85, 0.94, 0.75); c.set_line_width(9); c.stroke()

# ---------- ram horns ----------
for sx in (-1, 1):
    c.move_to(256 + sx * 52, 122)
    c.curve_to(256 + sx * 56, 50, 256 + sx * 136, 36, 256 + sx * 148, 92)
    c.curve_to(256 + sx * 156, 140, 256 + sx * 104, 150, 256 + sx * 104, 112)
    c.set_source_rgb(*OUT); c.set_line_width(40); c.stroke_preserve()
    c.set_source(lin(256 + sx * 52, 140, 256 + sx * 148, 40, "3e0c2a", "7a2252", "b65a8e")); c.set_line_width(28); c.stroke()
    for k in range(6):  # ridges
        t = 0.15 + k * 0.13
        a = math.pi * (1.05 + t * 1.3)
        x = 256 + sx * (100 + 44 * math.cos(a) * (1 if sx > 0 else 1)); y = 96 + 44 * math.sin(a)
    c.move_to(256 + sx * 70, 84); c.curve_to(256 + sx * 90, 54, 256 + sx * 126, 52, 256 + sx * 138, 78)
    c.set_source_rgba(1, 0.8, 0.92, 0.55); c.set_line_width(5); c.stroke()
    for (px_, py_) in ((70, 108), (82, 70), (110, 54), (136, 66), (146, 96)):
        c.move_to(256 + sx * (px_ - 10), py_ - 6); c.line_to(256 + sx * (px_ + 6), py_ + 8)
        c.set_source_rgba(0.12, 0.02, 0.1, 0.6); c.set_line_width(3); c.stroke()

# ---------- claw hands with ribbed cuffs ----------
for sx in (-1, 1):
    hx = 256 + sx * 150
    c.move_to(hx - sx * 30, 520); c.curve_to(hx - sx * 40, 440, hx - sx * 26, 360, hx - sx * 4, 330)
    c.line_to(hx + sx * 44, 340); c.curve_to(hx + sx * 46, 400, hx + sx * 56, 460, hx + sx * 64, 520); c.close_path()
    paint(lin(hx - 40, 0, hx + 60, 0, "4b3878", "2e1f4a") if sx < 0 else lin(hx - 40, 0, hx + 60, 0, "2e1f4a", "1a1230"), 7)
    rrect(hx - 34 + sx * 4, 316, 76, 26, 10); paint(lin(0, 316, 0, 342, "5a4690", "3a2a62"), 6)
    for k in range(-28, 36, 8):
        c.move_to(hx + sx * 4 + k, 320); c.line_to(hx + sx * 4 + k, 338); c.set_source_rgba(0.1, 0.05, 0.18, 0.5); c.set_line_width(2); c.stroke()
    # palm
    ellipse(hx + sx * 6, 300, 34, 26); paint(rad(hx, 296, 4, 40, "ffe2d6", "f8c3b2", "e09c8a"), 6)
    # curled fingers with dark claws
    for k, fx in enumerate((-24, -8, 8, 24)):
        x = hx + sx * 6 + fx; y = 266 - (6 if k in (1, 2) else 0)
        ellipse(x, y, 9, 15); paint(rad(x - 2, y - 4, 1, 16, "ffe6dc", "f4b6a6"), 5)
        c.move_to(x - 6, y - 12); c.curve_to(x - 4, y - 28, x + 4, y - 30, x + 6, y - 12); c.close_path()
        paint(lin(0, y - 30, 0, y - 12, "6a2a5a", "1a0620"), 3)
    # thumb
    ellipse(hx - sx * 26, 296, 9, 14, rot=sx * 0.7); paint(H("f4b6a6"), 5)

c.restore()
rrect(6, 6, 500, 500, 90); c.set_source_rgba(1, 0.86, 0.95, 0.95); c.set_line_width(8); c.stroke()
surf.write_to_png(out_big)
Image.open(out_big).convert("RGBA").resize((SIZE, SIZE), Image.LANCZOS).save(out_small)
print("wrote", out_small, out_big)
