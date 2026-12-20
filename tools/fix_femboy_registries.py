"""Datapack overrides for Femboy Mod's synced registries: replace every "#tag" with an explicit id list.

Femboy Mod registers set_bonus, cosmetic_stats, drip_damage, ... as datapack registries that are
synced to clients during login, before the client has any tags. Any "#tag" in them makes every
player joining a dedicated/LAN server disconnect with "Missing tag TagKey[...]".
Explicit lists encode fine. Tag contents are taken from the running server (kubejs list_tag dumps).

Usage: python3 -I fix_femboy_registries.py <femboymod_extracted_dir> <out_kubejs_dir> <dump.txt>...
"""
import json, re, sys
from pathlib import Path

src, out, dumps = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
TAG = re.compile(r"^#[a-z0-9_.-]+:[a-z0-9_/.-]+$")
tags, cur = {}, None
for dump in dumps:
    for line in Path(dump).read_text().splitlines():
        m = re.match(r"Contents of #(\S+) \[", line)
        if m: cur = m.group(1); tags[cur] = []; continue
        m = re.match(r"- (\S+)", line)
        if m and cur: tags[cur].append(m.group(1))

def fix(node):
    if isinstance(node, str) and TAG.match(node):
        items = tags.get(node[1:])
        if not items:
            raise SystemExit(f"no contents for {node}; dump it with kubejs list_tag first")
        return list(items), True
    if isinstance(node, list):
        res, ch = [], False
        for x in node:
            y, c = fix(x); res.append(y); ch |= c
        return res, ch
    if isinstance(node, dict):
        res, ch = {}, False
        for k, v in node.items():
            y, c = fix(v); res[k] = y; ch |= c
        return res, ch
    return node, False

base = src / "data/femboymod/femboymod"
for reg in sorted(p for p in base.iterdir() if p.is_dir() and p.name != "colorway"):
    for f in sorted(reg.rglob("*.json")):
        data, changed = fix(json.loads(f.read_text()))
        if changed:
            dst = out / "data/femboymod/femboymod" / f.relative_to(base)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(json.dumps(data, indent=2) + "\n")
            print("override", f.relative_to(base))
