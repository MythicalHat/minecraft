"""Summon every modded entity in batches on a running test server and record errors + TPS.
Usage: python3 -I entity_test.py <server_dir> <entities.txt> <report.json>"""
import json, re, subprocess, sys, time
from pathlib import Path

D, ENT, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
log = D / "console.log"
NOISE = re.compile(r"SpawnBalanceUtility|LazyItems|Can't keep up|PsuedoMob|lootr|Couldn't parse element loot_tables|"
                   r"No key|Unknown or incomplete command|Incorrect argument|<--\[HERE\]|Unable to summon entity|"
                   r"Unknown entity|summon_entity|Summoned new|Killed|commands\.", re.I)
ERR = re.compile(r"Exception|/ERROR\]|Error|ticking entity|Crash", re.I)

def cmd(c):
    with open(D / "console.in", "w") as f:
        f.write(c + "\n")

def alive():
    return subprocess.run(["pgrep", "-f", "unix_args.txt"], capture_output=True).returncode == 0

def lines_from(n):
    with open(log, encoding="utf-8", errors="replace") as f:
        return f.readlines()[n:]

def nlines():
    with open(log, encoding="utf-8", errors="replace") as f:
        return sum(1 for _ in f)

ents = [e.strip() for e in ENT.read_text().splitlines() if e.strip() and not e.startswith("minecraft:")]
cmd("forceload add -64 -64 63 63"); cmd("gamerule doMobSpawning false"); cmd("time set day"); time.sleep(8)
report = {"batches": [], "errors": {}, "unsummonable": [], "crashed": False}
B = 60
for bi in range(0, len(ents), B):
    batch = ents[bi:bi + B]
    start = nlines()
    for i, e in enumerate(batch):
        x, z = -56 + (i % 8) * 16, -56 + (i // 8) * 16
        cmd(f"summon {e} {x} 120 {z}")
        time.sleep(0.05)
    time.sleep(20)                      # let them tick, fall, fight
    cmd("forge tps overworld"); time.sleep(3)
    new = lines_from(start)
    tps = [l for l in new if "Mean TPS" in l or "mean tick time" in l.lower()]
    errs = [l.rstrip() for l in new if ERR.search(l) and not NOISE.search(l)]
    for l in new:
        m = re.search(r"(Unable to summon entity|Can't find element|Unknown entity).*", l)
        if m: report["unsummonable"].append(l.strip()[-160:])
    for l in errs:
        key = re.sub(r"^\[[^\]]*\] ", "", l)[:220]
        report["errors"][key] = report["errors"].get(key, 0) + 1
    report["batches"].append({"from": batch[0], "to": batch[-1], "tps": tps[-1].strip()[-120:] if tps else None, "errors": len(errs)})
    print(f"batch {bi//B+1}: {batch[0]} .. {batch[-1]}  errs={len(errs)}  {tps[-1].strip()[-70:] if tps else ''}", flush=True)
    if not alive():
        report["crashed"] = True; report["crashed_in"] = batch; break
    cmd("kill @e[type=!minecraft:player]"); time.sleep(4)
    OUT.write_text(json.dumps(report, indent=1))
OUT.write_text(json.dumps(report, indent=1))
print("done; crashed =", report["crashed"])
