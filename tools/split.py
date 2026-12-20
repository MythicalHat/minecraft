"""Decide the server mod list and verify no kept mod hard-depends on an excluded one.
Usage: python3 -I split.py <allmods_dir> <sides.json> <out_server_mods_dir>"""
import json, sys, zipfile, re, shutil
from pathlib import Path

allm, sides, out = Path(sys.argv[1]), json.load(open(sys.argv[2])), Path(sys.argv[3])

# client-only: Monifactory's own server-pack exclusions (minus Collective, which Freak's server mods need)
# plus Freak Craft mods that are purely rendering / sound / HUD / zoom.
CLIENT_ONLY_NAMES = [
    "BadOptimizations", "Chisels & Bits", "Embeddium", "ExtraAE2RecipeTransfers", "FancyMenu", "Forge CIT",
    "GregTech Molecule Drawings", "Legendary Tooltips", "Oculus", "Project Red - Illumination", "WATERMeDIA", "Zume",
    "Cinematic Zoom", "Just Zoom", "Sound Physics Remastered", "AmbientSounds", "[EMF] Entity Model Features",
    "[ETF] Entity Texture Features", "Distant Horizons", "Hud Texts", "Enchantment Descriptions", "Pop-up Emotes",
    "Clapping Cat Meme", "Rainbows", "Enhanced Celestials 2: Shader Support",
]
def is_client(v):
    return any(v["name"].startswith(n) for n in CLIENT_ONLY_NAMES)

def toml_of(jar):
    try:
        with zipfile.ZipFile(jar) as z:
            return z.read("META-INF/mods.toml").decode("utf-8", "replace")
    except Exception:
        return ""

def deps(t):
    """mandatory deps with side BOTH/SERVER: returns set of modIds"""
    out_ = set()
    for blk in re.split(r"\[\[\s*dependencies\.", t)[1:]:
        mid = re.search(r'modId\s*=\s*"([^"]+)"', blk)
        mand = re.search(r"mandatory\s*=\s*(true|false)", blk)
        typ = re.search(r'type\s*=\s*"(\w+)"', blk)
        side = re.search(r'side\s*=\s*"(\w+)"', blk)
        required = (mand and mand.group(1) == "true") or (typ and typ.group(1).lower() == "required")
        if mid and required and (not side or side.group(1).upper() in ("BOTH", "SERVER")):
            out_.add(mid.group(1))
    return out_

provided = {}  # modId -> pid
for pid, v in sides.items():
    head = re.split(r"\[\[\s*dependencies", toml_of(allm / v["jar"]))[0]
    for m in re.findall(r'^\s*modId\s*=\s*"([^"]+)"', head, re.M):
        provided[m] = pid
client = {pid for pid, v in sides.items() if is_client(v)}
missing_names = [n for n in CLIENT_ONLY_NAMES if not any(v["name"].startswith(n) for v in sides.values())]
if missing_names: print("WARN names not matched:", missing_names)

changed = True
while changed:  # pull back any client-only mod a server mod requires
    changed = False
    for pid, v in sides.items():
        if pid in client: continue
        for d in deps(toml_of(allm / v["jar"])):
            if d in provided and provided[d] in client:
                print(f"keeping {sides[provided[d]]['name']} on server: required by {v['name']}")
                client.discard(provided[d]); changed = True

out.mkdir(parents=True, exist_ok=True)
for pid, v in sides.items():
    if pid not in client:
        shutil.copy2(allm / v["jar"], out / v["jar"])
json.dump(sorted(sides[p]["name"] for p in client), open(out.parent / "client_only.json", "w"), indent=1)
print("server mods:", len(sides) - len(client), " client-only:", len(client))
