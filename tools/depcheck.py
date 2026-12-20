"""Forge-style dependency check over a folder of mod jars.
Checks mandatory deps (present + version range) and optional deps (version range if present).
Usage: python3 -I depcheck.py <mods_dir> [side=CLIENT|SERVER]"""
import sys, zipfile, re
from pathlib import Path

try:
    import tomllib
except ImportError:
    tomllib = None

mods_dir = Path(sys.argv[1]); SIDE = (sys.argv[2] if len(sys.argv) > 2 else "CLIENT").upper()
BUILTIN = {"forge": "47.4.28", "minecraft": "1.20.1", "javafml": "47", "lowcodefml": "47"}

def jar_version(z):
    try:
        mf = z.read("META-INF/MANIFEST.MF").decode("utf-8", "replace")
        m = re.search(r"^Implementation-Version:\s*(\S+)", mf, re.M)
        return m.group(1) if m else None
    except KeyError:
        return None

def parse_toml(s):
    if tomllib:
        try:
            return tomllib.loads(s)
        except Exception:
            pass
    return None

def vkey(v):
    parts = re.findall(r"\d+|[A-Za-z]+", v)
    return [(0, int(p)) if p.isdigit() else (-1, p.lower()) for p in parts]

def cmp(a, b):
    ka, kb = vkey(a), vkey(b)
    for x, y in zip(ka, kb):
        if x != y: return -1 if x < y else 1
    # Maven: 1.0 == 1.0.0 ; qualifiers after numbers make it older
    rest_a, rest_b = ka[len(kb):], kb[len(ka):]
    for r in rest_a:
        if r != (0, 0): return -1 if r[0] == -1 else 1
    for r in rest_b:
        if r != (0, 0): return 1 if r[0] == -1 else -1
    return 0

def in_range(v, rng):
    rng = rng.strip()
    if not rng or rng == "*": return True
    for part in re.findall(r"[\[\(][^\]\)]*[\]\)]", rng) or [rng]:
        if not part[0] in "[(":
            if cmp(v, part) >= 0: return True; continue
        lo_inc, hi_inc = part[0] == "[", part[-1] == "]"
        inner = part[1:-1]
        if "," not in inner:
            if cmp(v, inner) == 0: return True; continue
        lo, hi = [x.strip() for x in inner.split(",", 1)]
        ok = True
        if lo: ok &= cmp(v, lo) >= 0 if lo_inc else cmp(v, lo) > 0
        if hi: ok &= cmp(v, hi) <= 0 if hi_inc else cmp(v, hi) < 0
        if ok: return True
    return False

mods, deps = dict(BUILTIN), []
for jar in sorted(mods_dir.glob("*.jar")):
    try:
        z = zipfile.ZipFile(jar)
        raw = z.read("META-INF/mods.toml").decode("utf-8", "replace")
    except Exception:
        continue
    jv = jar_version(z) or "0"
    t = parse_toml(raw)
    if t is None:
        print("WARN cannot parse mods.toml:", jar.name); continue
    for m in t.get("mods", []):
        v = str(m.get("version", "0"))
        if "${" in v: v = jv
        mods[m["modId"]] = v
    # jar-in-jar (Forge JarJar): nested mods are loaded too
    for n in z.namelist():
        if n.startswith("META-INF/jarjar/") and n.endswith(".jar"):
            try:
                import io
                nz = zipfile.ZipFile(io.BytesIO(z.read(n)))
                nt = parse_toml(nz.read("META-INF/mods.toml").decode("utf-8", "replace")) or {}
                nv = jar_version(nz) or "0"
                for m in nt.get("mods", []):
                    v = str(m.get("version", "0")); v = nv if "${" in v else v
                    if m["modId"] not in mods or cmp(v, mods[m["modId"]]) > 0: mods[m["modId"]] = v
            except Exception:
                pass
    for owner, lst in (t.get("dependencies") or {}).items():
        for d in lst if isinstance(lst, list) else []:
            deps.append((jar.name, owner, d))

problems = 0
for jar, owner, d in deps:
    mid = d.get("modId"); rng = str(d.get("versionRange", "") or "")
    side = str(d.get("side", "BOTH")).upper()
    if side not in ("BOTH", SIDE): continue
    mand = d.get("mandatory")
    if mand is None: mand = str(d.get("type", "required")).lower() == "required"
    if str(d.get("type", "")).lower() in ("incompatible", "discouraged"):
        if mid in mods: print(f"INCOMPATIBLE {owner} ({jar}) vs {mid}"); problems += 1
        continue
    if mid not in mods:
        if mand: print(f"MISSING  {owner} needs {mid} {rng}  [{jar}]"); problems += 1
        continue
    if mid in BUILTIN and mid != "forge": continue
    if not in_range(mods[mid], rng):
        print(f"VERSION  {owner} needs {mid} {rng}, have {mods[mid]}  [{jar}]{'' if mand else ' (optional dep, enforced because present)'}"); problems += 1
print(f"{len(mods)} mod ids, {len(deps)} deps checked, {problems} problem(s)")
