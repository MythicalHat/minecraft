"""More player-like tests: pistons vs tile entities, break-while-processing, place/break spam, explosions.
Usage: python3 -I racelab2.py <server_dir> <test>"""
import json, re, sys, time
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "none"] + sys.argv[2:]
exec(open("/home/claude/work/racelab.py").read().split("if PHASE ==")[0])
TEST = sys.argv[3]

def item_entities(x1, y1, z1, x2, y2, z2):
    """sum of item entity stack sizes (by id) in a box"""
    start = nlines()
    sel = f"@e[type=minecraft:item,x={x1},y={y1},z={z1},dx={x2-x1},dy={y2-y1},dz={z2-z1}]"
    cmd(f"execute as {sel} run data get entity @s Item")
    time.sleep(4)
    with open(LOG, encoding="utf-8", errors="replace") as f:
        new = f.readlines()[start:]
    out = {}
    for l in new:
        m = re.search(r'has the following entity data: \{(.*)\}', l)
        if not m: continue
        body = m.group(1)
        iid = re.search(r'id: "([^"]+)"', body).group(1)
        rc = re.search(r'Count: (\d+)b', body)
        out[iid] = out.get(iid, 0) + int(rc.group(1))
    return out

def tps():
    l = query("forge tps overworld", r"Mean TPS")
    return l.strip()[-60:] if l else None

R = {}
if TEST == "pistons":
    z = 1030; cmd(f"fill 1000 99 {z-2} 1020 115 {z+10} minecraft:air"); time.sleep(2)
    targets = ["gtceu:lv_electric_furnace", "ae2:controller", "sophisticatedstorage:chest", "functionalstorage:oak_1", "minecraft:chest", "gtceu:lv_super_chest"]
    for i, b in enumerate(targets):
        zz = z + i * 2
        cmd(f"setblock 1003 100 {zz} minecraft:piston[facing=east]")
        cmd(f"setblock 1004 100 {zz} {b}")
        if b == "minecraft:chest":
            cmd(f"item replace block 1004 100 {zz} container.0 with minecraft:diamond 64")
    time.sleep(2)
    before = {b: block_data(1004, 100, z + i * 2)[:0] or "set" for i, b in enumerate(targets)}
    for i, b in enumerate(targets):
        cmd(f"setblock 1002 100 {z + i*2} minecraft:redstone_block")
    time.sleep(4)
    for i, b in enumerate(targets):
        zz = z + i * 2
        at4 = query(f"execute if block 1004 100 {zz} {b} run say STAY {b}", r"STAY|Test failed", 6)
        at5 = query(f"execute if block 1005 100 {zz} {b} run say MOVED {b}", r"MOVED|Test failed", 6)
        R[b] = "stayed (immovable)" if at4 and "STAY" in at4 else ("pushed" if at5 and "MOVED" in at5 else "gone?")
    R["diamonds after push"] = count_in(block_data(1004 if R["minecraft:chest"].startswith("stayed") else 1005, 100, z + 8))
    R["tps"] = tps()

elif TEST == "break_busy":
    # refill one GT column, let it start, then break the machine (with drops) mid-recipe
    x, z = 1005, 1010
    cmd("kill @e[type=minecraft:item]")
    cmd(f"item replace block {x} 104 {z} container.0 with minecraft:cobblestone 20"); time.sleep(12)
    m = block_data(x, 102, z)
    inside = sum(count_in(s) for s in re.findall(r'(?:importItems|exportItems): \{storage: \{Size: \d+, Items: \[[^\]]*\]', m))
    active = bool(re.search(r'recipeLogic: \{isActive: 1b', m))
    cmd(f"setblock {x} 102 {z} minecraft:air destroy"); time.sleep(3)
    drops = item_entities(x - 3, 98, z - 3, x + 3, 106, z + 3)
    R = {"machine contents before break": inside, "recipe in progress": active, "drops": drops,
         "note": "GT consumes the input when a recipe starts, so the one in-progress item is expected to be lost; more cobblestone than 'contents' would be a dupe"}
    cmd(f"setblock {x} 102 {z} gtceu:lv_electric_furnace"); time.sleep(1)
    cmd(f'data merge block {x} 102 {z} {{autoOutputItems: 1b, outputFacingItems: "down"}}')
    cmd("kill @e[type=minecraft:item]")

elif TEST == "spam":
    t0 = time.time()
    ids = ["gtceu:lv_electric_furnace", "ae2:controller", "sophisticatedstorage:chest", "functionalstorage:oak_1", "minecraft:hopper"]
    for i in range(300):
        b = ids[i % len(ids)]
        cmd(f"setblock 1015 100 1040 {b}")
        cmd("setblock 1015 100 1040 minecraft:air")
        if i % 20 == 0: time.sleep(0.2)
    time.sleep(5)
    leftover = block_data(1015, 100, 1040)
    R = {"placed+removed": 300 * 1, "seconds": round(time.time() - t0, 1),
         "block entity left behind": "not a block entity" not in leftover and "has the following" in leftover, "tps": tps()}

elif TEST == "explode":
    z = 1046; cmd("kill @e[type=minecraft:item]")
    cmd(f"fill 1000 99 {z-3} 1012 110 {z+5} minecraft:air"); cmd(f"fill 995 95 {z-8} 1015 98 {z+8} minecraft:obsidian"); time.sleep(2)
    cmd(f"setblock 1004 100 {z} minecraft:chest"); cmd(f"setblock 1006 100 {z} minecraft:chest")
    for s in range(27):
        cmd(f"item replace block 1004 100 {z} container.{s} with minecraft:diamond 64")
        cmd(f"item replace block 1006 100 {z} container.{s} with minecraft:emerald 64")
    cmd(f"setblock 1005 100 {z+1} gtceu:lv_electric_furnace"); cmd(f"setblock 1005 100 {z-1} sophisticatedstorage:chest")
    time.sleep(2)
    cmd(f"summon minecraft:tnt 1005 100 {z} {{Fuse:1}}"); time.sleep(6)
    drops = item_entities(985, -64, z - 16, 1025, 320, z + 16)
    R = {"expected max": {"minecraft:diamond": 1728, "minecraft:emerald": 1728}, "dropped": drops,
         "note": "more than 1728 of either = duplication; fewer can happen (explosions destroy some drops)", "tps": tps()}
    cmd("kill @e[type=minecraft:item]")

print(json.dumps(R, indent=1))
