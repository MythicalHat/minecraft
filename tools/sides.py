"""Collect merged mod jars and classify client-only vs server-safe.
Usage: python3 -I sides.py <jarmap.json> <mods.json> <moni_server_mods_dir> <moni_index_dir> <out_mods_dir> <out_json>"""
import json, sys, shutil, zipfile, re, urllib.parse, subprocess
from pathlib import Path

jarmap = json.load(open(sys.argv[1])); mods = json.load(open(sys.argv[2]))
srv_jars = set(p.name for p in Path(sys.argv[3]).glob("*.jar"))
idx = Path(sys.argv[4]); out = Path(sys.argv[5]); outj = Path(sys.argv[6])
cat = {r["pid"]: r for r in mods["moni"] + mods["freak"]}
moni_pids = {r["pid"] for r in mods["moni"]}
side_idx = {}
for f in idx.glob("*.pw.toml"):
    t = f.read_text(encoding="utf-8")
    m = re.search(r"project-id\s*=\s*(\d+)", t); s = re.search(r"^side\s*=\s*['\"](\w+)", t, re.M)
    if m and s: side_idx[int(m.group(1))] = s.group(1)

out.mkdir(parents=True, exist_ok=True)
info = {}
for k, v in jarmap.items():
    pid = int(k)
    if cat[pid]["cat"] != "mc-mods":
        continue
    dst = out / v["name"]
    if not dst.exists():
        if v["path"]:
            shutil.copy2(v["path"], dst)
        else:
            url = v["url"]
            subprocess.run(["curl", "-sSL", "-o", str(dst), url], check=True)
    toml = ""
    try:
        with zipfile.ZipFile(dst) as z:
            if "META-INF/mods.toml" in z.namelist():
                toml = z.read("META-INF/mods.toml").decode("utf-8", "replace")
    except zipfile.BadZipFile:
        toml = "BADZIP"
    hints = []
    if re.search(r'displayTest\s*=\s*"IGNORE_(ALL|SERVER)_VERSION"', toml): hints.append("displayTest-ignore")
    if re.search(r"clientSideOnly\s*=\s*true", toml): hints.append("clientSideOnly")
    if re.search(r'side\s*=\s*"CLIENT"', toml) and re.search(r'modId\s*=\s*"minecraft"', toml): pass
    modids = re.findall(r'^\s*modId\s*=\s*"([^"]+)"', toml, re.M)
    info[pid] = dict(name=cat[pid]["name"], jar=v["name"], origin="moni" if pid in moni_pids else "freak",
                     moni_side=side_idx.get(pid), in_moni_server=v["name"] in srv_jars, hints=hints, modids=modids[:3])
json.dump(info, open(outj, "w"), indent=1)
print(len(info), "jars in", out)
