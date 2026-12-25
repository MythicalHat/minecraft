"""Draw the FreakFactory pack icon (original artwork), cheeky version:
a devil-horned pink heart with a devil tail and a lipstick kiss, pierced by a sword,
with a small GregTech-style gear badge in the corner. Suggestive, nothing explicit.
Usage: python3 make_icon.py <out.png> [size]"""
import math, sys
import cairocffi as cairo

out = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 512
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
c = cairo.Context(surf)
c.scale(S / 512, S / 512)
INK = (0.16, 0.05, 0.20)
HX, HY, HS = 256, 262, 150

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def heart_path(cx, cy, s):
    # heart roughly 2*s wide, centred on (cx, cy)
    c.move_to(cx, cy + 0.95 * s)
    c.curve_to(cx - 1.35 * s, cy + 0.05 * s, cx - 1.0 * s, cy - 1.05 * s, cx, cy - 0.45 * s)
    c.curve_to(cx + 1.0 * s, cy - 1.05 * s, cx + 1.35 * s, cy + 0.05 * s, cx, cy + 0.95 * s)
    c.close_path()

def sparkle(x, y, s, a=0.95):
    c.move_to(x, y - s); c.curve_to(x + s * .15, y - s * .15, x + s * .15, y - s * .15, x + s, y)
    c.curve_to(x + s * .15, y + s * .15, x + s * .15, y + s * .15, x, y + s)
    c.curve_to(x - s * .15, y + s * .15, x - s * .15, y + s * .15, x - s, y)
    c.curve_to(x - s * .15, y - s * .15, x - s * .15, y - s * .15, x, y - s)
    c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()

# --- background: hot pink -> deep purple, with soft dots ---
rrect(8, 8, 496, 496, 92)
g = cairo.LinearGradient(0, 0, 512, 512)
g.add_color_stop_rgb(0, 1.00, 0.45, 0.75); g.add_color_stop_rgb(0.55, 0.78, 0.18, 0.62); g.add_color_stop_rgb(1, 0.30, 0.07, 0.40)
c.set_source(g); c.fill_preserve()
c.save(); c.clip()
for i in range(7):
    for j in range(7):
        if (i + j) % 2: continue
        c.new_sub_path(); c.arc(40 + i * 72, 40 + j * 72, 6, 0, 2 * math.pi)
c.set_source_rgba(1, 1, 1, 0.10); c.fill()
c.restore()
rrect(8, 8, 496, 496, 92); c.set_source_rgba(1, 0.85, 0.95, 0.9); c.set_line_width(7); c.stroke()

def sword(front):
    c.save(); c.translate(256, 250); c.rotate(-3 * math.pi / 4); c.translate(0, -95)
    if not front:
        # blade (drawn behind the heart, tip comes out top-right)
        c.move_to(-15, -40); c.line_to(15, -40); c.line_to(15, 250); c.line_to(0, 300); c.line_to(-15, 250); c.close_path()
        bg = cairo.LinearGradient(-15, 0, 15, 0)
        bg.add_color_stop_rgb(0, 0.80, 0.84, 0.92); bg.add_color_stop_rgb(0.5, 1, 1, 1); bg.add_color_stop_rgb(1, 0.62, 0.66, 0.76)
        c.set_source(bg); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(0, -36); c.line_to(0, 262); c.set_source_rgba(1, 0.45, 0.80, 0.9); c.set_line_width(4); c.stroke()
    else:
        # hilt drawn in front, so the blade looks like it goes through the heart
        cg = cairo.LinearGradient(0, -60, 0, -34); cg.add_color_stop_rgb(0, 1.0, 0.86, 0.38); cg.add_color_stop_rgb(1, 0.82, 0.56, 0.12)
        rrect(-12, -132, 24, 76, 7); c.set_source_rgb(0.98, 0.98, 1.0); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        for yy in range(-124, -60, 14):
            c.move_to(-12, yy); c.line_to(12, yy + 8); c.set_source_rgba(1, 0.38, 0.75, 0.95); c.set_line_width(4); c.stroke()
        c.set_line_width(6)
        rrect(-72, -62, 144, 26, 12); c.set_source(cg); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.arc(0, -146, 17, 0, 2 * math.pi); c.set_source(cg); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.restore()

sword(front=False)

# --- naughty extras: devil horns, devil tail, lipstick kiss ---
def horn(bx, by, side, k=0.75):
    c.save(); c.translate(bx, by); c.scale(k, k); c.translate(-bx, -by)
    c.move_to(bx - 26 * side, by + 10)
    c.curve_to(bx - 20 * side, by - 40, bx + 10 * side, by - 70, bx + 38 * side, by - 92)
    c.curve_to(bx + 22 * side, by - 52, bx + 24 * side, by - 22, bx + 28 * side, by + 8)
    c.close_path()
    g_ = cairo.LinearGradient(bx, by + 10, bx + 30 * side, by - 90)
    g_.add_color_stop_rgb(0, 0.55, 0.02, 0.18); g_.add_color_stop_rgb(1, 0.95, 0.15, 0.30)
    c.set_source(g_); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7 / k); c.stroke()
    c.restore()

def tail():
    c.move_to(HX + 8, HY + 0.93 * HS)
    c.curve_to(HX + 60, HY + 190, HX + 210, HY + 120, HX + 182, HY + 20)
    c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve()
    c.set_source_rgb(0.85, 0.08, 0.28); c.set_line_width(10); c.stroke()
    c.save(); c.translate(HX + 180, HY + 12); c.rotate(-0.1)
    c.move_to(0, -34); c.curve_to(26, -14, 24, 10, 0, 6); c.curve_to(-24, 10, -26, -14, 0, -34); c.close_path()
    c.set_source_rgb(0.85, 0.08, 0.28); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()

def kiss(x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s / 50.0, s / 50.0)
    c.move_to(-50, 0); c.curve_to(-35, -22, -18, -26, 0, -12); c.curve_to(18, -26, 35, -22, 50, 0)
    c.curve_to(25, -4, -25, -4, -50, 0); c.close_path()
    c.move_to(-50, 4); c.curve_to(-25, 6, 25, 6, 50, 4); c.curve_to(32, 32, -32, 32, -50, 4); c.close_path()
    c.set_source_rgba(0.62, 0.0, 0.16, 0.92); c.fill()
    c.move_to(-30, 14); c.curve_to(-10, 20, 10, 20, 30, 14); c.set_source_rgba(1, 0.7, 0.8, 0.5); c.set_line_width(3); c.stroke()
    c.restore()

tail()

# --- big heart ---
c.save(); c.translate(6, 10); heart_path(HX, HY, HS); c.set_source_rgba(0.20, 0.02, 0.25, 0.35); c.fill(); c.restore()
heart_path(HX, HY, HS); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(20); c.stroke()
heart_path(HX, HY, HS)
hg = cairo.RadialGradient(HX - 60, HY - 80, 10, HX, HY, 210)
hg.add_color_stop_rgb(0, 1.0, 0.78, 0.90); hg.add_color_stop_rgb(0.45, 1.0, 0.33, 0.66); hg.add_color_stop_rgb(1, 0.72, 0.05, 0.40)
c.set_source(hg); c.fill_preserve()
c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
# glossy highlight
c.save(); c.translate(HX - 72, HY - 70); c.rotate(-0.6); c.scale(1.0, 0.55)
c.arc(0, 0, 34, 0, 2 * math.pi); c.restore()
c.set_source_rgba(1, 1, 1, 0.75); c.fill()
c.arc(HX - 30, HY - 98, 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.fill()

horn(HX - 78, HY - 86, -1); horn(HX + 78, HY - 86, 1)
kiss(HX + 40, HY + 36, 64, -0.25)
sword(front=True)

# --- gear badge (Monifactory / GregTech nod), bottom-right ---
GX, GY, GR, GRI, T = 410, 410, 66, 52, 9
c.arc(GX, GY, GR + 12, 0, 2 * math.pi); c.set_source_rgba(0.20, 0.03, 0.26, 0.55); c.fill()
c.new_path()
for i in range(T * 2):
    a0 = 2 * math.pi * i / (T * 2); a1 = 2 * math.pi * (i + 1) / (T * 2)
    rad = GR if i % 2 == 0 else GRI; w = 0.07 if i % 2 == 0 else 0.0
    for k, (a, rr) in enumerate([(a0 + w, rad), (a1 - w, rad)]):
        x, y = GX + rr * math.cos(a), GY + rr * math.sin(a)
        (c.move_to if (i == 0 and k == 0) else c.line_to)(x, y)
c.close_path()
c.new_sub_path(); c.arc_negative(GX, GY, 22, 2 * math.pi, 0)
c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
gg = cairo.LinearGradient(GX - 60, GY - 60, GX + 60, GY + 60)
gg.add_color_stop_rgb(0, 0.92, 0.93, 0.97); gg.add_color_stop_rgb(1, 0.50, 0.52, 0.62)
c.set_source(gg); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
c.set_fill_rule(cairo.FILL_RULE_WINDING)
c.arc(GX, GY, 22, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.40, 0.75); c.fill()

# --- sparkles ---
sparkle(96, 104, 24); sparkle(418, 92, 30); sparkle(128, 420, 14, 0.85); sparkle(60, 260, 10, 0.8)

surf.write_to_png(out)
print("wrote", out)
