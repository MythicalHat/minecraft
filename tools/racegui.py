"""Real-client GUI race tests (xdotool on DISPLAY :99 + server console).
Usage: python3 -I racegui.py <server_dir> <test>"""
import json, os, re, subprocess, sys, time
sys.argv = [sys.argv[0], sys.argv[1], "none", sys.argv[2]]
exec(open("/home/claude/work/racelab.py").read().split("if PHASE ==")[0])
TEST = sys.argv[3]
os.environ["DISPLAY"] = ":99"
P = "PanicPack"
CX = [425 + 54 * i for i in range(9)]
CHEST_ROWS = [187, 241, 295]
INV_ROWS = [387, 441, 495, 561]
POS = (-395, 141, -226)

def x(*a): subprocess.run(["xdotool", *map(str, a)], check=False)
def key(k, hold=0.15): x("keydown", k); time.sleep(hold); x("keyup", k)
def click(px, py, shift=False, button=1):
    x("mousemove", px, py)
    if shift: x("keydown", "shift")
    x("mousedown", button); time.sleep(0.03); x("mouseup", button)
    if shift: x("keyup", "shift")
def shot(name): subprocess.run(["import", "-window", "root", f"/home/claude/shots/{name}.png"])

def player_items(item):
    d = query(f"data get entity {P} Inventory", r"has the following entity data|No entity") or ""
    return count_in(d, item)

def ground_items(item):
    start = nlines()
    cmd(f"execute as @e[type=minecraft:item,distance=..30,x={POS[0]},y={POS[1]},z={POS[2]}] run data get entity @s Item")
    time.sleep(4)
    tot = 0
    with open(LOG, encoding="utf-8", errors="replace") as f:
        for l in f.readlines()[start:]:
            m = re.search(r'has the following entity data: \{(.*)\}', l)
            if m and f'"{item}"' in m.group(1):
                tot += int(re.search(r'Count: (\d+)b', m.group(1)).group(1))
    return tot

def cursor_items(item):
    # vanilla doesn't save the cursor; it is returned to the inventory or dropped when a screen closes
    return 0

def reset(block="minecraft:chest[facing=south]", item="minecraft:iron_ingot", stacks=27, extra=None):
    cmd(f"setblock {POS[0]} {POS[1]-1} {POS[2]} minecraft:stone")
    cmd(f"setblock {POS[0]} {POS[1]} {POS[2]} minecraft:air"); time.sleep(1)
    # Sophisticated Storage drops its contents even when replaced by /setblock: clean up AFTER removing it
    cmd("kill @e[type=minecraft:item]"); time.sleep(0.5); cmd(f"clear {P}"); time.sleep(0.5)
    cmd(f"setblock {POS[0]} {POS[1]} {POS[2]} {block}")
    if extra: [cmd(e) for e in extra]
    time.sleep(1)
    cmd(f"tp {P} -394.5 141 -224.5 180 35"); time.sleep(2)

def fill_by_hopper_free(item, stacks):
    for s in range(stacks):
        cmd(f"item replace block {POS[0]} {POS[1]} {POS[2]} container.{s} with {item} 64")

def gui_open():
    out = subprocess.run(["import", "-window", "root", "-crop", "1x1+640+125", "txt:-"], capture_output=True, text=True).stdout
    m = re.search(r"srgb\((\d+),(\d+),(\d+)\)", out) if out else None
    return bool(m) and all(180 <= int(v) <= 215 for v in m.groups())   # light-grey container panel

def close_gui():
    if gui_open(): key("Escape")

def open_block():
    key("Insert"); time.sleep(5)
    if not gui_open():
        shot("abort"); print(json.dumps({"aborted": "container screen did not open"})); sys.exit(1)

def count_all(item, containers=()):
    c = sum(count_in(block_data(*p), item) for p in containers)
    return {"player": player_items(item), "containers": c, "ground": ground_items(item)}

R = {}
IT = "minecraft:iron_ingot"
if TEST == "shift_spam":
    reset(); fill_by_hopper_free(IT, 27); time.sleep(1); open_block(); shot("g1-open")
    for r in CHEST_ROWS:
        for cx in CX: click(cx, r, shift=True)
    for r in INV_ROWS:                     # and straight back again, as fast as possible
        for cx in CX: click(cx, r, shift=True)
    for r in CHEST_ROWS:
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); shot("g1-after"); close_gui(); time.sleep(2)
    R = count_all(IT, [POS]); R["expected"] = 1728

elif TEST == "shift_vs_hopper":
    reset(extra=[f"setblock {POS[0]} {POS[1]-1} {POS[2]} minecraft:hopper[facing=down]",
                 f"setblock {POS[0]} {POS[1]-2} {POS[2]} minecraft:chest"])
    fill_by_hopper_free(IT, 27); time.sleep(1); open_block()
    for rep in range(3):
        for r in CHEST_ROWS:
            for cx in CX: click(cx, r, shift=True)
        for r in INV_ROWS:
            for cx in CX: click(cx, r, shift=True)
    time.sleep(2); close_gui(); time.sleep(2)
    under = [(POS[0], POS[1]-1, POS[2]), (POS[0], POS[1]-2, POS[2])]
    R = count_all(IT, [POS] + under); R["expected"] = 1728

elif TEST == "break_while_open":
    reset(); fill_by_hopper_free(IT, 27); time.sleep(1); open_block(); shot("g3-open")
    # take half by shift-click, pick one stack onto the cursor, then the block gets destroyed
    for cx in CX: click(cx, CHEST_ROWS[0], shift=True)
    click(CX[4], CHEST_ROWS[1])          # stack now held on the cursor
    cmd(f"setblock {POS[0]} {POS[1]} {POS[2]} minecraft:air destroy")
    for r in CHEST_ROWS[1:]:              # keep clicking the stale screen
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); shot("g3-after"); close_gui(); time.sleep(3)
    R = count_all(IT, []); R["expected"] = 1728

elif TEST == "sophisticated":
    reset("sophisticatedstorage:chest[facing=south]")
    # fill through a hopper from a vanilla chest above (no direct command access)
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:hopper[facing=down]")
    cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:chest")
    for s in range(5): cmd(f"item replace block {POS[0]} {POS[1]+2} {POS[2]} container.{s} with {IT} 64")
    time.sleep(140)
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:air"); cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:air")
    time.sleep(2); before = count_in(block_data(*POS), IT)
    open_block(); shot("g4-open")
    for rep in range(2):
        for r in CHEST_ROWS:
            for cx in CX: click(cx, r, shift=True)
        for r in INV_ROWS:
            for cx in CX: click(cx, r, shift=True)
    click(CX[0], CHEST_ROWS[0])
    cmd(f"setblock {POS[0]} {POS[1]} {POS[2]} minecraft:air destroy")
    for r in CHEST_ROWS:
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); shot("g4-after"); close_gui(); time.sleep(3)
    R = count_all(IT, []); R["expected"] = before
    R["note"] = "a Sophisticated chest broken with items drops as one item that keeps its contents"
    R["chest items on ground (should be 1 with contents inside)"] = ground_items("sophisticatedstorage:chest")

print(json.dumps(R, indent=1))

if TEST == "soph_steps":
    def snap(label):
        p = player_items(IT)
        c = count_in(block_data(*POS), IT)
        g = ground_items(IT)
        d = query(f"data get entity {P} Inventory", r"has the following entity data") or ""
        nested = 0
        for m in re.finditer(r'id: "sophisticatedstorage:chest"', d): nested += 1
        print(f"{label:55} player={p:4} chest={c:4} ground={g:4} total={p+c+g:4} (soph chest items in inv: {nested})", flush=True)
    reset("sophisticatedstorage:chest[facing=south]")
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:hopper[facing=down]")
    cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:chest")
    for s in range(2): cmd(f"item replace block {POS[0]} {POS[1]+2} {POS[2]} container.{s} with {IT} 64")
    time.sleep(60)
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:air"); cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:air"); time.sleep(2)
    snap("0 filled (expect 128 in chest)")
    open_block()
    for r in CHEST_ROWS:
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); snap("1 shift-clicked chest -> inventory")
    for r in INV_ROWS:
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); snap("2 shift-clicked inventory -> chest")
    click(CX[0], CHEST_ROWS[0]); time.sleep(2); snap("3 one stack picked up on cursor (screen open)")
    close_gui(); time.sleep(3); snap("4 screen closed while holding the stack")
    open_block(); click(CX[0], CHEST_ROWS[0]); time.sleep(2); snap("5 reopened, stack on cursor again")
    cmd(f"setblock {POS[0]} {POS[1]} {POS[2]} minecraft:air destroy"); time.sleep(3); snap("6 chest destroyed with screen open")
    for r in CHEST_ROWS:
        for cx in CX: click(cx, r, shift=True)
    time.sleep(3); snap("7 clicked stale screen"); shot("g5-after")
    close_gui(); time.sleep(3); snap("8 closed")

if TEST == "soph_repeat":
    def snap(label):
        p = player_items(IT); c = count_in(block_data(*POS), IT); g = ground_items(IT)
        print(f"{label:45} player={p:4} chest={c:4} ground={g:4} total={p+c+g:4}", flush=True)
        return p + c + g
    reset("sophisticatedstorage:chest[facing=south]")
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:hopper[facing=down]")
    cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:chest")
    for s in range(5): cmd(f"item replace block {POS[0]} {POS[1]+2} {POS[2]} container.{s} with {IT} 64")
    time.sleep(140)
    cmd(f"setblock {POS[0]} {POS[1]+1} {POS[2]} minecraft:air"); cmd(f"setblock {POS[0]} {POS[1]+2} {POS[2]} minecraft:air"); time.sleep(2)
    snap("0 filled")
    open_block()
    for rep in range(3):
        for r in CHEST_ROWS:
            for cx in CX: click(cx, r, shift=True)
        time.sleep(2); snap(f"rep{rep} chest->inv")
        for r in INV_ROWS:
            for cx in CX: click(cx, r, shift=True)
        time.sleep(2); snap(f"rep{rep} inv->chest")
    shot("g6-after"); close_gui(); time.sleep(3); snap("closed")
