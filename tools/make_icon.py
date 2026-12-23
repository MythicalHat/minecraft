"""Draw the FreakFactory pack icon (original artwork): a factory gear with a sword through it,
in pink/purple on a dark tile. Usage: python3 make_icon.py <out.png> [size]"""
import math, sys
import cairocffi as cairo

out = sys.argv[1]; S = int(sys.argv[2]) if len(sys.argv) > 2 else 512
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
c = cairo.Context(surf)
c.scale(S / 512, S / 512)

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

# background tile
rrect(8, 8, 496, 496, 92)
g = cairo.LinearGradient(0, 0, 512, 512)
g.add_color_stop_rgb(0, 0.20, 0.06, 0.30); g.add_color_stop_rgb(1, 0.06, 0.03, 0.12)
c.set_source(g); c.fill_preserve()
c.set_source_rgba(1, 0.42, 0.78, 0.55); c.set_line_width(6); c.stroke()

# soft pink glow behind the gear
rg = cairo.RadialGradient(256, 256, 20, 256, 256, 240)
rg.add_color_stop_rgba(0, 1.0, 0.35, 0.75, 0.55); rg.add_color_stop_rgba(1, 1.0, 0.35, 0.75, 0.0)
c.set_source(rg); c.arc(256, 256, 240, 0, 2 * math.pi); c.fill()

# gear
cx, cy, R, r_in, teeth = 256, 256, 168, 136, 10
c.new_path()
for i in range(teeth * 2):
    a0 = 2 * math.pi * i / (teeth * 2); a1 = 2 * math.pi * (i + 1) / (teeth * 2)
    rad = R if i % 2 == 0 else r_in
    w = 0.06 if i % 2 == 0 else 0.0
    pts = [(a0 + w, rad), (a1 - w, rad)]
    for a, rr in pts:
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if i == 0 and a == a0 + w: c.move_to(x, y)
        else: c.line_to(x, y)
c.close_path()
c.new_sub_path(); c.arc_negative(cx, cy, 70, 2 * math.pi, 0)  # hub hole
gg = cairo.LinearGradient(80, 80, 430, 430)
gg.add_color_stop_rgb(0, 0.86, 0.87, 0.92); gg.add_color_stop_rgb(0.5, 0.55, 0.57, 0.66); gg.add_color_stop_rgb(1, 0.30, 0.31, 0.40)
c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
c.set_source(gg); c.fill_preserve()
c.set_source_rgb(0.12, 0.10, 0.18); c.set_line_width(8); c.stroke()
c.set_fill_rule(cairo.FILL_RULE_WINDING)
# inner ring detail
c.arc(cx, cy, 112, 0, 2 * math.pi); c.set_source_rgba(0.12, 0.10, 0.18, 0.45); c.set_line_width(6); c.stroke()
# hub: glowing pink core
hg = cairo.RadialGradient(cx, cy, 5, cx, cy, 70)
hg.add_color_stop_rgb(0, 1.0, 0.80, 0.93); hg.add_color_stop_rgb(0.6, 1.0, 0.32, 0.72); hg.add_color_stop_rgb(1, 0.55, 0.10, 0.45)
c.arc(cx, cy, 70, 0, 2 * math.pi); c.set_source(hg); c.fill()
# sword, diagonal bottom-left -> top-right
c.save(); c.translate(256, 256); c.rotate(-3 * math.pi / 4); c.translate(0, -100)
L = 400  # total length
# blade
c.move_to(-16, -40); c.line_to(16, -40); c.line_to(16, 236); c.line_to(0, 288); c.line_to(-16, 236); c.close_path()
bg = cairo.LinearGradient(-16, 0, 16, 0)
bg.add_color_stop_rgb(0, 0.78, 0.82, 0.90); bg.add_color_stop_rgb(0.5, 1, 1, 1); bg.add_color_stop_rgb(1, 0.60, 0.64, 0.74)
c.set_source(bg); c.fill_preserve(); c.set_source_rgb(0.12, 0.10, 0.18); c.set_line_width(6); c.stroke()
c.move_to(0, -36); c.line_to(0, 250); c.set_source_rgba(1, 0.4, 0.78, 0.9); c.set_line_width(4); c.stroke()  # pink fuller
# crossguard
rrect(-70, -60, 140, 26, 12)
cg = cairo.LinearGradient(0, -60, 0, -34); cg.add_color_stop_rgb(0, 1.0, 0.85, 0.35); cg.add_color_stop_rgb(1, 0.80, 0.55, 0.10)
c.set_source(cg); c.fill_preserve(); c.set_source_rgb(0.12, 0.10, 0.18); c.stroke()
# grip
rrect(-11, -128, 22, 72, 6); c.set_source_rgb(0.45, 0.16, 0.42); c.fill_preserve(); c.set_source_rgb(0.12, 0.10, 0.18); c.stroke()
for yy in range(-120, -58, 14):
    c.move_to(-11, yy); c.line_to(11, yy + 8); c.set_source_rgba(1, 0.55, 0.85, 0.8); c.set_line_width(3); c.stroke()
c.set_line_width(6)
# pommel
c.arc(0, -140, 16, 0, 2 * math.pi); c.set_source(cg); c.fill_preserve(); c.set_source_rgb(0.12, 0.10, 0.18); c.stroke()
# heart gem on the crossguard
c.save(); c.translate(0, -46); c.rotate(math.pi); c.scale(1.3, 1.3)
c.move_to(0, 14); c.curve_to(-26, -4, -14, -24, 0, -10); c.curve_to(14, -24, 26, -4, 0, 14); c.close_path()
hg2 = cairo.RadialGradient(-4, -6, 2, 0, 0, 26); hg2.add_color_stop_rgb(0, 1.0, 0.85, 0.95); hg2.add_color_stop_rgb(1, 0.95, 0.20, 0.62)
c.set_source(hg2); c.fill_preserve(); c.set_source_rgb(0.12, 0.10, 0.18); c.set_line_width(5); c.stroke(); c.restore()
c.set_line_width(6)
c.restore()

# sparkles
def sparkle(x, y, s):
    c.move_to(x, y - s); c.curve_to(x + s * .15, y - s * .15, x + s * .15, y - s * .15, x + s, y)
    c.curve_to(x + s * .15, y + s * .15, x + s * .15, y + s * .15, x, y + s)
    c.curve_to(x - s * .15, y + s * .15, x - s * .15, y + s * .15, x - s, y)
    c.curve_to(x - s * .15, y - s * .15, x - s * .15, y - s * .15, x, y - s)
    c.close_path(); c.set_source_rgba(1, 0.85, 0.96, 0.95); c.fill()
sparkle(400, 112, 26); sparkle(104, 118, 20); sparkle(430, 300, 12)

surf.write_to_png(out)
print("wrote", out)
