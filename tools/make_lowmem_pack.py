"""Build a top-priority resource pack with downscaled copies of oversized textures.

Minecraft only loads the highest-priority copy of each texture, so the oversized originals are never
decoded. This keeps the giant texture atlases (blocks/items, beds, paintings) at normal sizes.

Caps (longest side, still far above vanilla's 16 px):
  block / item textures (any mod or pack)   256 px  (animated strips: 256 px per frame width)
  paintings                                 512 px
  bed entity textures                       512 px
  vanilla GUI screens (minecraft namespace) 1024 px  (the Freak inventory picture is 1024 px: unchanged)
Mod GUI and mob textures are left alone (their code can assume a fixed texture size).

Usage: python3 -I make_lowmem_pack.py <out_dir> --mods <mods_dir> --packs <rp_dir> <pack.zip>...
Packs are given lowest priority first, the same order as in options.txt.
"""
import io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image

args = sys.argv[1:]
out = Path(args[0])
mods_dir = Path(args[args.index("--mods") + 1])
rp_dir = Path(args[args.index("--packs") + 1])
packs = args[args.index("--packs") + 2:]

SKIP_NAMESPACES = ("assets/gtceu/",)  # leave Monifactory/GregTech textures alone

def cap_for(path):
    if path.startswith(SKIP_NAMESPACES): return None, False
    if re.search(r"/textures/(block|blocks|item|items)/", path): return 256, True
    if "/textures/painting/" in path: return 512, False
    if path.startswith("assets/minecraft/textures/entity/bed/"): return 512, False
    if path.startswith("assets/minecraft/textures/gui/"): return 1024, False
    return None, False

def r16(v):  # multiples of 16 keep mipmapping intact
    return max(16, int(round(v / 16.0)) * 16)

sources = [z for z in sorted(mods_dir.glob("*.jar"))] + [rp_dir / p for p in packs]
winner = {}
zips, names = {}, {}
for src in sources:
    try: z = zipfile.ZipFile(src)
    except Exception: continue
    zips[src] = z; names[src] = set(z.namelist())
    for n in names[src]:
        if n.startswith("assets/") and n.endswith(".png") and cap_for(n)[0]:
            winner[n] = src

out.mkdir(parents=True, exist_ok=True)
saved = written = 0
for path, src in sorted(winner.items()):
    z = zips[src]
    data = z.read(path)
    if data[:8] != b"\x89PNG\r\n\x1a\n": continue
    w, h = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    cap, atlas = cap_for(path)
    meta_name = path + ".mcmeta"
    meta = None
    if meta_name in names[src]:
        try: meta = json.loads(z.read(meta_name).decode("utf-8-sig"))
        except Exception: meta = None
    anim = (meta or {}).get("animation")
    if anim is not None:
        fw = anim.get("width", w); fh = anim.get("height", w if "height" not in anim and "width" not in anim else h)
        fw = min(fw, w); fh = min(fh, h)
        if max(fw, fh) <= cap: continue
        f = cap / max(fw, fh)
        nfw, nfh = r16(fw * f), r16(fh * f)
        nw, nh = (w // fw) * nfw, (h // fh) * nfh
        if "width" in anim: anim["width"] = nfw
        if "height" in anim: anim["height"] = nfh
    else:
        if max(w, h) <= cap: continue
        f = cap / max(w, h)
        nw, nh = (r16(w * f), r16(h * f)) if atlas else (max(1, round(w * f)), max(1, round(h * f)))
    try:
        img = Image.open(io.BytesIO(data)).convert("RGBA").resize((nw, nh), Image.LANCZOS)
    except Exception as e:
        print("skip", path, e); continue
    dst = out / path
    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst)
    if meta is not None:
        (out / meta_name).write_text(json.dumps(meta))
    saved += (w * h - nw * nh) * 4
    written += 1

(out / "pack.mcmeta").write_text(json.dumps({"pack": {
    "pack_format": 15,
    "description": "Moni x Freak: low-memory copies of oversized textures. Keep at the top."}}, indent=2))
print(f"{written} textures downscaled, ~{saved / 2**20:.0f} MB less image data (before mipmaps)")
