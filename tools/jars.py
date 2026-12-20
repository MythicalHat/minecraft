"""Map every projectID in the merged manifest to a local jar (or download URL).
Usage: python3 -I jars.py <clients_dir> <merged_manifest> <out_json>"""
import json, re, sys, os
from pathlib import Path

C, MAN, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
src = {}  # pid -> list of candidates

# Monifactory (Prism, packwiz-style .index)
idx = C / "Monifactory/minecraft/mods/.index"
for f in idx.glob("*.pw.toml"):
    t = f.read_text(encoding="utf-8")
    fn = re.search(r'^filename\s*=\s*["\'](.*)["\']', t, re.M).group(1)
    pid = re.search(r'project-id\s*=\s*(\d+)', t); fid = re.search(r'file-id\s*=\s*(\d+)', t)
    if pid:
        p = C / "Monifactory/minecraft/mods" / fn
        src.setdefault(int(pid.group(1)), []).append(dict(fid=int(fid.group(1)), path=str(p) if p.exists() else None, name=fn, origin="moni"))

# Freak Craft (CurseForge instance)
d = json.load(open(C / "Freak Craft (SFW)/minecraftinstance.json", encoding="utf-8"))
for a in d["installedAddons"]:
    f = a["installedFile"]; pid = a["addonID"]
    p = C / "Freak Craft (SFW)/mods" / f["fileName"]
    cand = dict(fid=f["id"], path=str(p) if p.exists() else None, name=f["fileName"], url=f.get("downloadUrl"), origin="freak")
    src.setdefault(pid, []).append(cand)

man = json.load(open(MAN))
res, problems = {}, []
for e in man["files"]:
    pid, fid = e["projectID"], e["fileID"]
    cs = src.get(pid, [])
    s = next((c for c in cs if c["fid"] == fid), None) or (max(cs, key=lambda c: c["fid"]) if cs else None)
    if not s:
        problems.append((pid, fid, "no local source")); continue
    if s["fid"] != fid:
        problems.append((pid, fid, f"local has {s['fid']} ({s['origin']})"))
    res[pid] = dict(s, want=fid)
json.dump(res, open(OUT, "w"), indent=1)
print("mapped", len(res), "of", len(man["files"]))
for p in problems: print("PROBLEM", p)
