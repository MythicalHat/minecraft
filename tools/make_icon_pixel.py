"""FreakFactory succubus icon as 96x96 pixel art.
Base: the vector succubus rendered at 96x96 with antialiasing off; the face is then repainted pixel by pixel.
Usage: python3 make_icon_pixel.py <base96.png> <out96.png> <out_big.png> [scale]"""
import sys
from PIL import Image

base, out96, outbig = sys.argv[1], sys.argv[2], sys.argv[3]
scale = int(sys.argv[4]) if len(sys.argv) > 4 else 5
im = Image.open(base).convert("RGBA")
px = im.load()

SKIN = (242, 189, 173, 255); SKIN_HI = (250, 212, 198, 255); SKIN_LO = (214, 150, 140, 255)
BLUSH = (246, 150, 162, 255)
BROW = (70, 6, 34, 255); INK = (33, 10, 41, 255)
WHITE = (255, 246, 246, 255); IRIS = (232, 58, 108, 255); IRIS_HI = (255, 196, 214, 255); PUPIL = (40, 5, 20, 255)
LIP_UP = (176, 12, 50, 255); LIP_LO = (222, 34, 78, 255); LIP_LINE = (110, 6, 32, 255); GLOSS = (255, 170, 190, 255)

# 1) clean skin over the feature area, only between the face outline on each row (keeps the jawline)
def is_skin(c): return c[0] > 170 and c[1] > 100 and c[2] > 90
bounds = {}
for y in range(37, 57):
    xs = [x for x in range(36, 60) if is_skin(px[x, y])]
    if xs: bounds[y] = (min(xs), max(xs))
for y, (x0, x1) in bounds.items():
    for x in range(x0, x1 + 1):
        if y >= 38:
            px[x, y] = SKIN_HI if (x < 44 and y < 46) else SKIN
    if y >= 38: px[x1, y] = SKIN_LO           # soft shade on the right edge
for x in range(39, 57):
    if is_skin(px[x, 38]): px[x, 38] = SKIN_LO  # shadow under the fringe

def P(x, y, col): px[x, y] = col
def mirror(x): return 95 - x     # face centre is x = 47.5

# 2) brows: rise toward the outside
for x, y in ((44, 38), (43, 37), (42, 37), (41, 37), (40, 38)):
    P(x, y, BROW); P(mirror(x), y, BROW)

# 3) eyes: liner with a flick, white / iris / slit pupil / iris / white, soft lower lash
for xs in (range(40, 46), range(50, 56)):
    for x in xs: P(x, 40, INK)
P(39, 39, INK); P(56, 39, INK)
for (w1, i1, p, i2, w2) in ((40, 41, 42, 43, 44), (51, 52, 53, 54, 55)):
    P(w1, 41, WHITE); P(i1, 41, IRIS_HI); P(p, 41, PUPIL); P(i2, 41, IRIS); P(w2, 41, WHITE)
    P(w1, 42, WHITE); P(i1, 42, IRIS); P(p, 42, PUPIL); P(i2, 42, IRIS); P(w2, 42, SKIN_LO)
    P(i1, 43, SKIN_LO); P(p, 43, SKIN_LO); P(i2, 43, SKIN_LO)

# 4) nose shadow
P(48, 46, SKIN_LO); P(48, 47, SKIN_LO); P(47, 48, SKIN_LO)

# 5) blush
for x, y in ((40, 45), (41, 45), (41, 46), (42, 46)):
    P(x, y, BLUSH); P(mirror(x), y, BLUSH)

# 6) lips: cupid's bow, fuller lower lip, small smirk on the right
for x in (45, 46, 49, 50): P(x, 51, LIP_UP)
for x in range(44, 52): P(x, 52, LIP_UP)
P(52, 51, LIP_UP)                       # smirk corner lifted
P(44, 53, LIP_LINE); P(51, 53, LIP_LINE)
for x in range(45, 51): P(x, 53, LIP_LO)
for x in range(46, 50): P(x, 54, LIP_LO)
P(46, 54, GLOSS)

im.save(out96)
im.resize((96 * scale, 96 * scale), Image.NEAREST).save(outbig)
print("wrote", out96, outbig)
