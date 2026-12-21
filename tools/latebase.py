"""Print console commands that build a mid/late-game style test base at X0,Z0 (y 150-160).

- 4,608 GregTech single-block machines (LV-EV, 193 kinds) on two floors
- GregTech multiblock controllers, AE2 controller/drives/cables
- 1,152 chests full of mixed items (block entities with contents)
- 150 assorted mobs in a pen (farm-like)
- the base chunks force-loaded so it keeps ticking
Usage: python3 latebase.py /tmp/gt_machines.txt > cmds.txt
"""
import sys

X0, Z0, Y = 2000, 2000, 150
N = 48
mach = [l.strip() for l in open(sys.argv[1]) if l.strip() and "drilling_rig" not in l]
cmds = []
c = cmds.append
c(f"forceload add {X0 - 8} {Z0 - 8} {X0 + N + 24} {Z0 + N + 8}")
c(f"fill {X0 - 2} {Y} {Z0 - 2} {X0 + N + 20} {Y} {Z0 + N + 2} minecraft:smooth_stone")
k = 0
for floor in (Y + 1, Y + 4):
    for row in range(N):
        c(f"fill {X0} {floor} {Z0 + row} {X0 + N - 1} {floor} {Z0 + row} gtceu:{mach[k % len(mach)]}")
        k += 1
    c(f"fill {X0 - 2} {floor + 2} {Z0 - 2} {X0 + N + 1} {floor + 2} {Z0 + N + 1} minecraft:glass")

items = ["minecraft:iron_ingot", "minecraft:redstone", "minecraft:diamond", "gtceu:steel_ingot",
         "gtceu:copper_plate", "gtceu:tin_ingot", "ae2:certus_quartz_crystal", "minecraft:oak_log",
         "minecraft:cobblestone", "gtceu:basic_electronic_circuit", "minecraft:glass", "minecraft:coal"]
inv = ",".join(f'{{Slot:{s}b,id:"{items[s % len(items)]}",Count:64b}}' for s in range(27))
for row in range(0, N, 2):
    c(f"fill {X0} {Y + 7} {Z0 + row} {X0 + N - 1} {Y + 7} {Z0 + row} minecraft:chest{{Items:[{inv}]}}")
    c(f"fill {X0} {Y + 8} {Z0 + row} {X0 + N - 1} {Y + 8} {Z0 + row} minecraft:chest{{Items:[{inv}]}}")

# multiblock controllers and AE2 along the east side
multis = ["electric_blast_furnace", "large_chemical_reactor", "vacuum_freezer", "assembly_line",
          "implosion_compressor", "pyrolyse_oven", "cracker", "distillation_tower", "multi_smelter",
          "large_assembler"]
for i, m in enumerate(multis * 4):
    c(f"setblock {X0 + N + 4 + (i % 8) * 2} {Y + 1} {Z0 + (i // 8) * 3} gtceu:{m}")
c(f"fill {X0 + N + 4} {Y + 1} {Z0 + 20} {X0 + N + 16} {Y + 3} {Z0 + 30} ae2:drive")
c(f"fill {X0 + N + 4} {Y + 4} {Z0 + 20} {X0 + N + 16} {Y + 4} {Z0 + 30} ae2:fluix_glass_cable")
c(f"setblock {X0 + N + 10} {Y + 5} {Z0 + 25} ae2:controller")

# mob pen
c(f"fill {X0 + N + 4} {Y + 1} {Z0 + 34} {X0 + N + 18} {Y + 3} {Z0 + 46} minecraft:glass hollow")
for i, mob in enumerate(["cow", "sheep", "pig", "chicken", "villager", "zombie", "skeleton", "creeper",
                         "spider", "iron_golem"] * 15):
    c(f"summon minecraft:{mob} {X0 + N + 6 + (i % 10)} {Y + 1} {Z0 + 36 + (i // 10) % 9} {{PersistenceRequired:1b,NoAI:{1 if mob in ('creeper','zombie','skeleton','spider') else 0}b}}")
print("\n".join(cmds))
