"""Run /locate structure for each structure id on a running test server.
Usage: python3 -I locate_test.py <server_dir> <structs.txt> <out.json>"""
import json, re, sys, time
from pathlib import Path
D, S, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
skip = ("minecraft:", "ad_astra:", "ae2:")
ids = [s.strip() for s in S.read_text().splitlines() if s.strip() and not s.startswith(skip)]
log = D / "console.log"
def n(): return sum(1 for _ in open(log, encoding="utf-8", errors="replace"))
res = {}
for sid in ids:
    start = n()
    open(D / "console.in", "w").write(f"locate structure {sid}\n")
    out = None
    for _ in range(60):
        time.sleep(1)
        new = open(log, encoding="utf-8", errors="replace").readlines()[start:]
        for l in new:
            if "nearest" in l or "Could not find" in l or "There is no structure" in l or "Unknown" in l:
                out = l.strip(); break
        if out: break
    m = re.search(r"at \[(-?\d+), (~|-?\d+), (-?\d+)\] \((\d+) blocks away\)", out or "")
    res[sid] = {"found": bool(m), "distance": int(m.group(4)) if m else None, "line": (out or "timeout")[-140:]}
    print(f"{sid:55} {'FOUND '+str(res[sid]['distance'])+' blocks' if m else (out or 'timeout')[-80:]}", flush=True)
OUT.write_text(json.dumps(res, indent=1))
