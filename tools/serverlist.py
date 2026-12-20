"""Build server-mods list (url, sha1, filename) for the jars in a tested server mods dir.
Usage: python3 -I serverlist.py <jarmap.json> <tested_mods_dir> <out_tsv>"""
import json, sys, hashlib, urllib.parse
from pathlib import Path

jm = json.load(open(sys.argv[1])); mods = Path(sys.argv[2]); out = Path(sys.argv[3])
by_name = {v["name"]: v for v in jm.values()}
rows = []
for jar in sorted(mods.glob("*.jar")):
    v = by_name[jar.name]
    fid = v["fid"]
    url = v.get("url") or f"https://edge.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{urllib.parse.quote(jar.name)}"
    rows.append((url, hashlib.sha1(jar.read_bytes()).hexdigest(), jar.name))
out.write_text("".join(f"{u}\t{h}\t{n}\n" for u, h, n in rows), encoding="utf-8")
print(len(rows), "rows")
