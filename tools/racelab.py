"""Race-condition / player-like automation tests on a running test server (console via FIFO).
Usage: python3 -I racelab.py <server_dir> <phase>   phases: build, count, run, snapshot"""
import json, re, sys, time
from pathlib import Path

D = Path(sys.argv[1]); PHASE = sys.argv[2]
LOG = D / "console.log"
ITEM = "minecraft:cobblestone"
BORDER_CHUNK = (1008, 1000)            # chunk x=63 (1008..1023), z=62

LINES = [  # (z, destination block id)
    (1000, "minecraft:chest"),
    (1002, "sophisticatedstorage:chest"),
    (1004, "functionalstorage:oak_1"),
]
LINE_Y, SRC_X, DST_X = 110, 1004, 1012
GT = [(1005, 1010), (1010, 1010), (1005, 1014), (1010, 1014)]   # (x, z) columns; 1010 is past the border

def cmd(c):
    with open(D / "console.in", "w") as f:
        f.write(c + "\n")

def nlines():
    with open(LOG, encoding="utf-8", errors="replace") as f:
        return sum(1 for _ in f)

def query(c, pat, timeout=20):
    start = nlines(); cmd(c)
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(0.5)
        with open(LOG, encoding="utf-8", errors="replace") as f:
            new = f.readlines()[start:]
        for l in new:
            if re.search(pat, l):
                return l
    return None

def block_data(x, y, z):
    return query(f"data get block {x} {y} {z}", rf"{x}, {y}, {z} has the following block data|not a block entity|Could not") or ""

def count_in(data, item=None):
    """count items in vanilla / GT / sophisticated / functional storage NBT dumps (any field order)"""
    total = 0
    for body in re.findall(r'\{([^{}]*\bid: "[a-z0-9_:]+"[^{}]*)\}', data):
        iid = re.search(r'\bid: "([a-z0-9_:]+)"', body).group(1)
        if iid == "minecraft:air" or (item and iid != item) or "Count" not in body:
            continue
        rc = re.search(r'realCount: (\d+)', body)
        total += int(rc.group(1)) if rc else int(re.search(r'Count: (\d+)b', body).group(1))
    for m in re.finditer(r'Stack: \{id: "([a-z0-9_:]+)"[^}]*\}, Amount: (\d+)', data):
        if m.group(1) != "minecraft:air":
            total += int(m.group(2))
    return total

def count_fs_template(data):
    return sum(int(m.group(1)) for m in re.finditer(r'Stack: \{id: "(?!minecraft:air)[a-z0-9_:]+"[^}]*Count: (\d+)b\}', data))

def totals():
    res = {}
    for z, dst in LINES:
        parts = [count_in(block_data(SRC_X + 1, LINE_Y + 1, z))]
        for x in range(SRC_X + 1, DST_X + 1):
            d = block_data(x, LINE_Y, z)
            c = count_in(d)
            if "functionalstorage" in d: c -= count_fs_template(d)
            parts.append(c)
        res[f"line z={z} ({dst})"] = {"src": parts[0], "hoppers": sum(parts[1:-1]), "dst": parts[-1], "total": sum(parts)}
    for x, z in GT:
        src = count_in(block_data(x, 104, z)); hop = count_in(block_data(x, 103, z))
        m = block_data(x, 102, z)
        mach = sum(count_in(s) for s in re.findall(r'(?:importItems|exportItems): \{storage: \{Size: \d+, Items: \[[^\]]*\]', m))
        dst = count_in(block_data(x, 101, z))
        status = (re.search(r'status: "(\w+)"', m) or [None, "?"])[1]
        mach += 1 if re.search(r'recipeLogic: \{isActive: 1b', m) else 0
        res[f"gt x={x} z={z}"] = {"src": src, "hopper": hop, "machine": mach, "dst": dst, "total": src + hop + mach + dst, "status": status}
    return res

if PHASE == "build":
    cmd("gamerule doMobSpawning false"); cmd("gamerule doFireTick false"); cmd("kill @e[type=!minecraft:player]")
    cmd("fill 1000 99 995 1020 125 1020 minecraft:air"); time.sleep(3)
    cmd("fill 1000 98 995 1020 98 1020 minecraft:stone"); time.sleep(1)
    for z, dst in LINES:
        cmd(f"setblock {SRC_X} {LINE_Y} {z} minecraft:air")
        cmd(f"setblock {SRC_X+1} {LINE_Y+1} {z} minecraft:chest")
        for x in range(SRC_X + 1, DST_X):
            cmd(f"setblock {x} {LINE_Y} {z} minecraft:hopper[facing=east]")
        cmd(f"setblock {DST_X} {LINE_Y} {z} {dst}")
        for s in range(5):
            cmd(f"item replace block {SRC_X+1} {LINE_Y+1} {z} container.{s} with {ITEM} 64")
    for x, z in GT:
        cmd(f"setblock {x} 101 {z} minecraft:chest")
        cmd(f"setblock {x} 102 {z} gtceu:lv_electric_furnace")
        cmd(f"setblock {x} 103 {z} minecraft:hopper[facing=down]")
        cmd(f"setblock {x} 104 {z} minecraft:chest")
        cmd(f"setblock {x+1} 102 {z} gtceu:creative_energy")
        time.sleep(0.5)
        cmd(f'data merge block {x} 102 {z} {{autoOutputItems: 1b, outputFacingItems: "down"}}')
        cmd(f"data merge block {x+1} 102 {z} {{voltage: 32L, amps: 2, active: 1b, setTier: 1}}")
        cmd(f"item replace block {x} 104 {z} container.0 with {ITEM} 32")
    time.sleep(3)
    print(json.dumps(totals(), indent=1))

elif PHASE == "count":
    print(json.dumps(totals(), indent=1))

elif PHASE == "run":
    dur = int(sys.argv[3]) if len(sys.argv) > 3 else 180
    period = float(sys.argv[4]) if len(sys.argv) > 4 else 1.5
    t0 = time.time(); n = 0
    while time.time() - t0 < dur:
        cmd(f"forceload remove {BORDER_CHUNK[0]} {BORDER_CHUNK[1]}"); time.sleep(period)
        cmd(f"forceload add {BORDER_CHUNK[0]} {BORDER_CHUNK[1]}"); time.sleep(period)
        n += 1
    print(f"toggled chunk {n} times over {dur}s")
